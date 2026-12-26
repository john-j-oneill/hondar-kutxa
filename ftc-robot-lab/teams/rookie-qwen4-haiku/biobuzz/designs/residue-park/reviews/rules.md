# rules.md — rules inspection: residue-park, rev 4 (rookie / BIOBUZZ)

Stage 3 recheck of the current concept (rev 4, after "Changes after review" in `concept.md`, and `layout.md`). Legality only. Sources: the manual text in `games/biobuzz/manual/text/` (Version TU12, page numbers as printed), the page image for Table 12-8 (p. 135), `inventory/motor_specs.csv`, `concept.md`, `layout.md`. Not read for this review: notes, other reviews, scorecard, other folders, history.

**Held pieces:** exactly 4 POLLEN pre-loads at start (G304.G, p. 102); no more than 4 CONTROLLED at any time (G407, p. 106). **May not touch:** NECTAR (G408, G427), FLOWERS (G418), the HIVE except by launching into an upward-facing CELL (G417, p. 109).

## Earlier findings: status now

| Earlier finding | Status |
|---|---|
| R102–R105 envelope, assumed sizes (Risk) | **Partly fixed.** Layout checks the start (15.00 × 12.99 × 15.60 in) and the 18 × 24 × 29 in volume. Still open: the concept says 17.5 in high, the layout 15.60 in (see R102 row). Full mechanical travel of the carriage not checked (new risk, R105.B row). |
| R501 drive motors, bundle not in Table 12-1 (Can't tell) | **Fixed: pass.** The manual allows gearmotors sold under an assembly label (R501, p. 129), and `motor_specs.csv` lists REV-41-1600 as an HD Hex with no cartridge. |
| R502 servo specs not documented (Can't tell) | **Fixed on figures: pass.** `motor_specs.csv` gives the numbers (row below). Documentation still to print for inspection. |
| R603 switch placement (Can't tell) | **Located, now a risk.** The layout puts it on the front deck near the launcher (see R603 row). |
| R605 wiring plan (Can't tell) | **Partly fixed.** Gauges are now stated and motor power at 18 AWG meets Table 12-8. Frame isolation and bus colours are still not stated. Still can't tell. |
| R401 signs, placement not designed (Can't tell) | **Placement fixed: pass.** Two plates on adjacent faces, 90°. Size and content are a new risk (R403 row). |
| G407 stuck-on-top (Risk) | **Fixed.** Captive convex flip cap (slopes ≥ 50°), per the manual's encouragement of guards. The open deck well around the launcher is a new possible catch point (see G407 row). |
| G404 drive state after 0:00 (Can't tell) | **Fixed at design level: pass.** All outputs zeroed at 0:00 (concept rev 2). Code check is stage 6. |
| R202.I flywheel guarding (Risk) | **Partly fixed.** Guard shroud is named (×2 printed) but is not in the layout. Still a risk. |
| Core Hex part-number discrepancy | **Moot.** No Core Hex in rev 3 and later. |
| G417 (pass as planned) | **Pass**, but repeated misses into the CELL exterior after a warning would be STRATEGIC (see G417 row). |
| G426/G427 own-team NECTAR, parked robot (Risk) | **Unchanged.** |
| Other earlier passes (R301, R503–R505, R601/R604, R701, R801, G304, G403, G405, G418) | **Still pass.** |

## Findings

| Rule (page) | What the rule requires | What the concept does | Verdict |
|---|---|---|---|
| R102, R105.A (pp. 119–120) | Start: all parts stationary inside an 18 in cube (pre-loaded balls may extend outside). After start: within 18 × 24 × 29 in. | Concept: 13 W × 15 L × 17.5 H in. Layout: 12.99 × 15.00 × 15.60 in, "cap at s = 11.15". Concept's cap crown is at Z 17.0. Both are under 18 in, but the two figures disagree. | **Risk** — both pass on paper. Reconcile the height before inspection. |
| R105.B, R121 (pp. 120–121) | Sizing limits must be physically enforced, not by software. Inspectors check maximum mechanical extension. | The carriage is limited to a 64.5–75.5° trim window in software. "No mechanical detents assumed." The layout checks only the window. The servo's full travel is a day-one check. | **Risk** — the envelope at full servo travel is unchecked, and no hard stop is designed. |
| R103 (p. 119) | Self-supported in start; OpMode may hold servos and motors in position. | Holds the start pose with servos and the gate pawl. | **Pass** |
| R201.A (p. 122) | Traction devices must not have features known to damage the TILE floor. | 90 mm Grip Wheels (drive); 90 mm Traction Wheels (launcher). Tread not stated. | **Can't tell** — tread pattern needed. |
| R202.I (p. 123) | Parts must not pose an unnecessary risk of entanglement. | Counter-rotating flywheel pair sits in an open well in the deck, with guard bottoms at Z 0.92. The guard shroud is listed in the parts but not placed in the layout. | **Risk** — need shroud coverage over the nip and well. |
| R203 (p. 123) | Robot removable from FIELD without power; SCORING ELEMENTS removable from the ROBOT while powered off. | A ball stranded between the wheels is cleared by the DS purge button (powered). Hand removal is not described. | **Risk** — need a power-off removal path for a ball between the wheels. |
| R204 (p. 123) | No downforce mechanism that grabs the floor or uses suction. | None. | **Pass** |
| R301, R303 (pp. 124–125) | No COTS major mechanism built to complete a game task; COTS single DoF. | Printed chassis and carriage; COTS servos and motors are single DoF. | **Pass** |
| R401, R402, R403 (pp. 126–127) | ≥ 2 signs, ≥ 6.5 × 2.5 in, on faces ≥ 90° apart. Alliance-colour rectangle. Team number: white numerals "approximately 2.25 in tall", with "approximately 0.25 in" of background around them. | Plates 6.50 × 2.50 in on the rear and left faces (90°). A 2.25 in numeral plus 0.25 in margins needs about 2.75 in of height, which the 2.50 in plate lacks. Team number not designed. | **Risk** — sign too short for R403 numerals with margin. Taller plate or smaller numerals. |
| R501 (p. 129) | Only Table 12-1 motors. A gearmotor sold under an assembly label may be used with or without its gearbox. | Four REV-41-1600 motors. `motor_specs.csv`: "UltraPlanetary kit HD Hex Motor", no cartridges fitted, 12 V. HD Hex = REV-41-1291 (Table 12-1). Core Hex no longer used. | **Pass** (the kit's motor is the Table 12-1 HD Hex, per the csv row) |
| R502 (p. 130) | Servo ≤ 8 W mechanical output at 6 V (0.25 × stall torque N·m × no-load speed rad/s) and ≤ 4 A stall at 6 V. Compatible with 5 V hub rail if the operating range allows. Documentation for non-listed servos. | REV-41-3334. csv: stall 1.324 N·m, no-load 71.4 rpm (7.48 rad/s), stall 2.1 A at 6 V, rated 4.8–7.4 V. Output ≈ 0.25 × 1.324 × 7.48 = 2.5 W. 5 V is inside 4.8–7.4 V. Not on the Table 12-2 examples. | **Pass** on the csv figures. Print the vendor sheet for inspection. |
| R503–R505 (p. 131) | ≤ 8 motors and ≤ 8 servos. Actuators unmodified except as allowed (output interface and pinion may be modified). Control via approved hub ports. | 4 motors (2 per hub motor port) and 2 servos (one hub servo port). Printed flywheel and drive hubs attach to the output interface, which R504.A allows. | **Pass** |
| R506 (p. 131) | No relays, electromagnets, solenoids. | None. | **Pass** |
| R601, R604 (pp. 132–133) | One listed 12 V battery; fuse may be the in-line 20 A ATM fuse; fuses unmodified. | REV-31-1302 (Table 12-4) with in-line 20 A ATM fuse. | **Pass** |
| R603 (p. 133) | Main switch on Table 12-5. Accessible, and away from high-speed moving parts and pinch hazards. | REV-31-1387 (listed). Layout: switch at x 6.0, y −4.0, z 3.62 on the front deck. The right flywheel (x 3.16, y −2.0, r 1.77) is about 0.5 in from its bounding box. | **Risk** — R603.B asks for distance from high-speed moving parts. Move it or shield it. |
| R605 (p. 133) | Frame is not a current path; wiring and electrical devices isolated from the frame. | Not stated. | **Can't tell** — frame-isolation and mounting plan needed. |
| R606 (p. 134) | Power devices, fuses and wiring visible for inspection; Control Hub lights visible. | Hub on standoffs over the rear caster; battery and fuse on decks. | **Can't tell** — CAD access needed. |
| R608 (p. 134) | Control Hub and battery connected via XT30 as directed. | Not stated. | **Can't tell** — connector plan. |
| R609, Table 12-8 (p. 135) | Motor power ≥ 18 AWG (19 SWG or 1 mm²) unless listed otherwise. PWM/servo 22 AWG. Signal 28 AWG. Extensions and splices count. Motor wiring supplied with the motor is exempt. | Motor power runs at 18 AWG: passes. "22 AWG for PWM/servo and launcher motor signal wiring." If the launcher motors' power leads are extended in 22 AWG, that fails. | **Pass** for the drive runs. **Can't tell** for the launcher leads. |
| R610 (p. 135) | 12 V and +5 V buses colour-coded. | Not stated. | **Can't tell** — colour plan. |
| R701 (p. 136) | Single REV Control Hub as the only controller. | REV-31-1595 alone. | **Pass** |
| R801 (p. 141) | No pneumatics, blowers or vacuums. High-speed flywheels or rollers used to manipulate SCORING ELEMENTS are not airflow devices. | Flywheel launcher (the explicit exception). | **Pass** |
| G304 A–H (p. 102) | Setup rules: own side, touching the perimeter wall, exactly 4 pre-loads, fully motionless after init. | Starts on the wall with 4 balls in the magazine; holds per R103. | **Pass** |
| G403 (p. 105) | No powered movement between AUTO and TELEOP. Gravity and de-energised movement do not count. | All-actuators-off lockout planned. | **Pass** (design level; code in stage 6) |
| G404 (p. 105) | No powered movement after TELEOP ends. | All outputs zeroed at 0:00. The carriage may droop under gravity, which the rule allows. | **Pass** (design level; code in stage 6) |
| G405 (p. 105) | No deliberate ejection of a SCORING ELEMENT from the FIELD. | Missed balls are left on the tiles and not recovered. The purge button runs the wheels with a ball on the robot; that is not an ejection from the FIELD. | **Pass** |
| G407 (p. 106) | No more than 4 CONTROLLED at a time. Guards encouraged against balls sticking on top. A launched ball no longer in contact is not controlled. | Supply is 4 pre-loads. Flip cap is convex with slopes ≥ 50° (stuck-on-top addressed). The open deck well around the launcher is a new place where a ball could lodge. | **Pass** on design; **risk** if a ball lodges in the well. |
| G415, G416 (p. 109) | No grabbing, attaching or entangling with arena elements. Expansion limits (R105) must not be exceeded and parts must not be detached deliberately. | No attachment to field elements. See R105.B for the envelope. | **Pass** on attachment; see R105.B |
| G417 (pp. 109–110) | No meddling with the HIVE except by launching into an upward-facing CELL. Strategic examples include launching at exteriors on purpose. Misses hitting exteriors are likely not strategic (H). Repeated actions after a warning (F) are strategic. | Launches only into the alliance CELL mouth. Missed shots at 236 in/s hit exteriors some of the time. No design limit on repeats after a warning. | **Pass** as planned; **risk** on repeated exterior misses after a warning (F). |
| G418 (p. 110) | Only enter POLLEN into FLOWER tops and remove only POLLEN from bottoms. | No FLOWER interaction; min distance 30.6 in from any FLOWER centre. | **Pass** (not applicable by design) |
| G426, G427 (pp. 114–115) | Own-team NECTAR entries from the drive team must touch the LOADING ZONE TILE before a robot or field element (MINOR FOUL per NECTAR). | Parks in the zone until 0:00. A parked robot contacted first by a NECTAR entry is the drive team's foul, not the robot's. Manual silent on whether a parked robot may block the zone. | **Risk** — team penalty exposure. Manual silent on occupancy. |
| PARK, LEAVE (p. 88) | LEAVE: no longer contacting the perimeter wall. PARK: at least partly in the LOADING ZONE. | Leave in AUTO; park at (−65.0, 36.0), 0.5 in off the wall. | **Pass** |
| Section 10.5 C (p. 84) | POLLEN in the CELL is assessed after all ROBOTS and SCORING ELEMENTS come to rest at match end. | The residue plan relies on this. | **Pass** |

## Verdict

**Verdict:** fixable — no known violation. Most earlier open items are now closed, and rev 4's layout gives the basis for several passes. The remaining risks are a sign too short for R403 numerals, a switch close to the launcher (R603.B), a carriage whose sizing depends on software (R105.B), flywheel guarding (R202.I) and power-off ball removal (R203).

**Most likely inspection failure or penalty:** R403 (p. 127): the 2.50 in sign plate cannot hold 2.25 in numerals with the required background margin, so the signs would fail inspection until they are taller or the numerals are smaller.

**Missing information:**
- Team number and alliance-colour sign artwork, with the plate height (R401–R403, pp. 126–127).
- Full mechanical travel of the elevation servo and whether any hard stop exists (R105.B and R121, pp. 120–121).
- Reconciled start height: 17.5 in (concept) vs 15.60 in (layout) (R102, p. 119).
- Shroud coverage over the flywheel nip and deck well (R202.I, p. 123), and a power-off path to remove a ball between the wheels (R203, p. 123).
- Wire gauge of any launcher motor power extension (R609, Table 12-8, p. 135).
- Frame-isolation and mounting plan, bus colours and XT30 connections (R605, R608, R610, pp. 133–135).
- Printed vendor sheet for REV-41-3334 (R502, p. 130), and the stall current at 6 V stated by the vendor.
- Distance from the main switch to the launcher and its shielding (R603.B, p. 133).
- Drive-wheel tread (R201.A, p. 122).
- Stage 6 code: AUTO→TELEOP lockout (G403) and the 0:00 stop (G404).
