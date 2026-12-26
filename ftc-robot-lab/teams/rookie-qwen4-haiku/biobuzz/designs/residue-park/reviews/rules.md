# rules.md — rules inspection: residue-park, rev 5 (rookie / BIOBUZZ)

Stage 3 recheck of the current concept (rev 5, the newest "Changes after review" section of `concept.md`) and `layout.md` (rev 5). Legality only. Sources: the manual text in `games/biobuzz/manual/text/` (Version TU12, printed page numbers), the page images for Table 12-8 (p. 135) and the sizing figure (p. 120), `inventory/motor_specs.csv`, `concept.md`, `layout.md`, `layout.json`. Carriage sweep: `scratchpad/qh/r2a/sweep.py` (run on `layout.json`, output below).

**Held pieces:** exactly 4 POLLEN pre-loads at start (G304.G, p. 102); no more than 4 CONTROLLED at any time (G407, p. 106). **May not touch:** NECTAR (G408, G427), FLOWERS (G418), the HIVE except by launching into an upward-facing CELL (G417, p. 109).

## Tilt stop and the size limit (answer to the coordinator)

No. The missing tilt hard stop does not let the robot pass a size limit. I swept the carriage through ±180° about the pivot P (x −0.75, z 4.5 in), with every carriage part rotated (magazine, cap, gate pawl and servo, flywheels, hubs, rim rings, guard plates, launcher motors, side plates, web, pivot gear and bearings). Fixed parts are unchanged. Collisions with the chassis are ignored, so the sweep is an upper bound on any real travel:

- Robot fore-aft span: at most 19.35 in (limit 24 in). Furthest reach |x| = 11.85 in, at a carriage angle of −90° (limit 12 in if the 24 in box is centred on the robot). The margin is 0.15 in, but at that angle the carriage would already be inside the rear chassis parts.
- Height: at most 15.60 in (limit 29 in). The modelled z-max is the start pose. The 17.0 in cap crown is still under the 18 in start cube.
- Width: at most ±6.50 in (limit ±9 in for 18 in wide).

At the operating window (64.5–75.5°) the sizes are the same as the start pose. So the missing stop is not needed for the size rule. R105.B is met by geometry at every angle, not by software. What is still missing is a stop for the carriage's own motion, which is a design and safety matter, not a legality one. Assumption to confirm: the 24 in dimension is centred on the robot's start footprint (Figure 12-1, p. 120).

## Earlier findings: status now

| Earlier finding | Status |
|---|---|
| R102–R105 envelope, assumed sizes | **Fixed on paper.** Start 17.5 in sized (concept), 15.60 in modelled. Sweep above shows the sizing volume holds at every carriage angle. |
| R501 drive motors (bundle not in Table 12-1) | **Fixed: pass.** The manual allows gearmotors sold under an assembly label (R501, p. 129); the csv gives the HD Hex. |
| R502 servo specs | **Fixed on figures: pass.** Output ≈ 2.5 W (formula p. 130), 2.1 A stall at 6 V, 4.8–7.4 V range includes the 5 V rail. Vendor sheet still to print. |
| R603 switch placement | **Fixed on paper: pass.** Layout x 6.6, y 3.9, z 3.62 on the front deck, about 2 in from the nearest wheel or guard. |
| R605 wiring plan | **Partly fixed.** Motor power at 18 AWG meets Table 12-8; frame isolation and bus colours not stated. Still can't tell. |
| R401 signs | **Placement and size fixed: pass.** Plates 6.5 × 3.0 in on adjacent faces (90°). Team number artwork still missing, so content is can't tell. |
| R403 numerals vs plate height (new in rev 4 review) | **Fixed on paper.** 2.25 in numerals plus 2 × 0.25 in background is 2.75 in, which the 3.0 in plate holds. |
| G407 stuck on top | **Fixed.** Convex flip cap; guards per the manual's encouragement. |
| G404 drive state after 0:00 | **Pass at design level.** All outputs zeroed at 0:00. Code is stage 6. |
| R202.I flywheel guarding | **Partly fixed.** A removable rear plate and two side covers per wheel are placed. The nip and the front stay open by design. Still a risk. |
| R203 power-off removal | **Fixed on paper.** The rear plate comes off with two thumb screws, and the exit throat is open to the hand with the switch off. Test pending. |
| Core Hex discrepancy | **Moot.** Not used. |
| G426/G427 own-team NECTAR, parked robot | **Unchanged.** Rev 5 leaves it. |

## Findings

| Rule (page) | What the rule requires | What the concept does | Verdict |
|---|---|---|---|
| R102 (p. 119) | Start: all parts stationary inside an 18 in cube (pre-loaded balls may extend outside). | Sized envelope 13 W × 15 L × 17.5 H in. Cap crown Z 17.0 in. Layout models 15.60 in (crown not modelled). | **Pass** on the concept's figures. Layout should model the crown. |
| R105.A, R105.B, R121 (pp. 120–121) | Within 18 × 24 × 29 in when expanded. Physically constrained without software. Max mechanical extension shown. | Sweep of every carriage angle (above): inside all three limits. Tilt window is software-trimmed, but the sizes hold without it. | **Pass** on the sweep. The hard stop is a design matter, not a size one. |
| R103 (p. 119) | Self-supported in start; OpMode may hold servos and motors. | Holds the start pose with servos and the gate pawl. | **Pass** |
| R201.A (p. 122) | Traction devices must not have features known to damage the TILE floor. | 90 mm Grip Wheels (drive); 90 mm Traction Wheels (launcher). Tread not stated. | **Can't tell** — tread pattern needed. |
| R202.I (p. 123) | No unnecessary risk of entanglement. | Flywheel nip and front stay open by design; guard plates cover the rear and sides. | **Risk** — the open nip is the designed pinch point. Inspector discretion. |
| R203 (p. 123) | SCORING ELEMENTS removable from the ROBOT while powered off; robot removable without power. | Thumb-screw rear plate and an open exit throat allow removal with the switch off. | **Pass** on paper; test with a wedged ball. |
| R204 (p. 123) | No downforce mechanism that grabs the floor or uses suction. | None. | **Pass** |
| R301, R303 (pp. 124–125) | No COTS major mechanism built to complete a game task; COTS single DoF. | Printed chassis and carriage; COTS servos and motors are single DoF. | **Pass** |
| R401, R402, R403 (pp. 126–127) | ≥ 2 signs, ≥ 6.5 × 2.5 in, faces ≥ 90° apart. Alliance-colour rectangle. Team number: white numerals about 2.25 in tall with about 0.25 in background. | 6.5 × 3.0 in plates on the rear and left faces. Numerals and team number not designed. | **Pass** on size. **Can't tell** on content. |
| R501 (p. 129) | Only Table 12-1 motors; gearmotors sold under an assembly label allowed. | Four REV-41-1600 (HD Hex in an UltraPlanetary kit, csv). | **Pass** |
| R502 (p. 130) | Servo ≤ 8 W at 6 V and ≤ 4 A stall at 6 V; documentation for non-listed servos. | REV-41-3334: ≈ 2.5 W, 2.1 A, 4.8–7.4 V. | **Pass** on the csv figures. Print the vendor sheet. |
| R503–R505 (p. 131) | ≤ 8 motors and ≤ 8 servos. Modifications only as allowed. Control via approved ports. | 4 motors (2 per hub port), 2 servos (one hub servo port). Printed hubs attach to the output interface (R504.A). | **Pass** |
| R506 (p. 131) | No relays, electromagnets, solenoids. | None. | **Pass** |
| R601, R604 (pp. 132–133) | One listed 12 V battery; in-line 20 A ATM fuse; fuses unmodified. | REV-31-1302 with in-line 20 A ATM fuse. | **Pass** |
| R603 (p. 133) | Main switch on Table 12-5. Accessible, away from high-speed moving parts and pinch hazards. | REV-31-1387, front deck, about 2 in from the nearest wheel or guard. | **Pass** on paper |
| R605 (p. 133) | Frame not a current path; wiring isolated from the frame. | Not stated. | **Can't tell** — frame-isolation and mounting plan needed. |
| R606 (p. 134) | Power devices, fuses and wiring visible; Control Hub lights visible. | Hub on standoffs over the rear caster; battery and fuse on decks. | **Can't tell** — CAD access needed. |
| R608 (p. 134) | Power regulators connected and powered through approved ports. | Not stated. | **Can't tell** — connector plan. |
| R609, Table 12-8 (p. 135) | Motor power ≥ 18 AWG (19 SWG or 1 mm²) unless listed otherwise. PWM/servo 22 AWG. Signal 28 AWG. Extensions count; motor-supplied wiring is exempt. | Drive motor runs at 18 AWG: pass. "22 AWG for launcher motor signal wiring": if launcher motor power leads are extended at 22 AWG, that fails. | **Pass** for drive runs. **Can't tell** for launcher leads. |
| R610 (p. 135) | 12 V and +5 V buses colour-coded. | Not stated. | **Can't tell** — colour plan. |
| R701 (p. 136) | Single REV Control Hub as controller. | REV-31-1595 alone. | **Pass** |
| R801 (p. 141) | No pneumatics, blowers or vacuums; high-speed flywheels or rollers that manipulate SCORING ELEMENTS are not airflow devices. | Flywheel launcher (the explicit exception). | **Pass** |
| G304 A–H (p. 102) | Setup rules. | Starts on the wall with 4 balls in the magazine. | **Pass** |
| G403 (p. 105) | No powered movement between AUTO and TELEOP. | All-actuators-off lockout planned. | **Pass** (design level; code in stage 6) |
| G404 (p. 105) | No powered movement after TELEOP. | All outputs zeroed at 0:00. Carriage droop under gravity is allowed. | **Pass** (design level; code in stage 6) |
| G405 (p. 105) | No deliberate ejection of a SCORING ELEMENT from the FIELD. | Missed balls not recovered. Purge fires a ball held on the robot, not one on the FIELD. | **Pass** |
| G407 (p. 106) | No more than 4 CONTROLLED. Guards encouraged. Launched ball no longer in contact is not controlled. | Supply is 4 pre-loads. Convex cap, rim rings and guards. | **Pass** |
| G415, G416 (p. 109) | No grabbing, attaching or entangling with arena elements; R105 limits; no deliberate detachment. | No attachment. Envelope per the sweep. | **Pass** |
| G417 (pp. 109–110) | No meddling with the HIVE except by launching into an upward-facing CELL. Misses hitting exteriors likely not strategic (H); repeated actions after a warning (F) are strategic. | Launches only into the alliance CELL mouth. Hive-moved lockout (rev 5). Misses at 236 in/s hit exteriors some of the time. | **Pass** as planned; **risk** on repeated exterior misses after a warning. |
| G418 (p. 110) | FLOWER entry at top, removal from bottom (POLLEN only). | No FLOWER interaction. | **Pass** |
| G426, G427 (pp. 114–115) | Own-team NECTAR entries must touch the LOADING ZONE TILE before a robot or field element (MINOR FOUL per NECTAR). | Parks in the zone until 0:00. Manual silent on whether a parked robot may block the zone. | **Risk** — team penalty exposure. |
| LEAVE, PARK (p. 88) | LEAVE: no longer contacting the perimeter wall. PARK: at least partly in the LOADING ZONE. | Leave in AUTO; park 0.5 in off the wall. | **Pass** |
| Section 10.5 C (p. 84) | POLLEN in the CELL assessed after all ROBOTS and SCORING ELEMENTS come to rest. | Residue plan relies on this. | **Pass** |

## Verdict

**Verdict:** fixable — no known violation. The size limits hold at every carriage angle, so the missing hard stop is not a legality failure. The open items are documentation and CAD, plus two design risks: the open flywheel nip (R202.I) and repeated exterior misses after a warning (G417 F).

**Most likely inspection failure or penalty:** R202.I (p. 123): the flywheel nip and front are open by design, and the inspector judges entanglement risk at discretion.

**Missing information:**
- Team number and alliance artwork on the signs (R401–R403, pp. 126–127).
- Tread pattern of the drive and launcher wheels (R201.A, p. 122).
- Frame-isolation and mounting plan, bus colours, XT30 connections (R605, R608, R610, pp. 133–135).
- Gauge of any launcher motor power extension (R609, Table 12-8, p. 135).
- Printed vendor sheet for REV-41-3334 (R502, p. 130).
- Layout model of the 17.0 in cap crown, so the layout matches the concept (R102, p. 119).
- Confirmation that the 24 in sizing dimension is centred on the start footprint (Figure 12-1, p. 120).
- Stage 6 code for G403 and G404.
