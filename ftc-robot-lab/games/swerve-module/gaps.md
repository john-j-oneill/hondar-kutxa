# Gaps in the swerve module requirements

One module, requirements mode. Sources: `games/swerve-module/requirements.md` (IDs below), `teams/outreach/brief.jsonl`, `teams/outreach/swerve-module/allowed_parts.csv`, `inventory/dimensions.csv`, `inventory/motor_specs.csv`. There is no manual, so "silent" means the requirements list and the brief do not say. Numbers are **sourced** where a file or ID is named and **assumed** otherwise. There is no match table and no `limits.json`.

Words searched in `requirements.md` for the "missing" items: load, force, torque, impact, drop, kg, mass, weigh; life, hours, wear, durab; toleran, accura, concentric, offset; calibrat, zero; encoder, odometr; time to, minutes, cost, price; connector, plug, lead, cable length; floor, carpet, surface; mount, attach, interface, bolt pattern; voltage, volt, 5 V, 6 V.

## Could change the whole strategy

### 1. Motor length against the 100 mm square and the 150 mm height (S4, S2, S8, D1, B9): contradiction, or only just
- **What.** Sourced (REV drawing, `dimensions.csv`): HD Hex with UltraPlanetary is 90 / 100 / 110 / 120 mm long, face to back, with 0 / 1 / 2 / 3 cartridges, plus a 6 mm output boss. The hex body is 38 mm across flats and 43.6 across corners. Plugs are not included in the length.
  - **Motor lying flat:** 96 mm with no cartridge fits a 100 mm side with 4 mm to spare and no plug room. With an assumed 15 mm for plugs it is 111 mm. On the diagonal, (96 + 38) / 1.41 = 95 mm with no cartridge, 102 mm with one and 109 mm with two, all before plugs.
  - **Motor upright over the wheel:** top = wheel diameter + gap and structure (assumed 13 mm) + 90 mm. That is 153 mm for a 50 mm wheel and 173 mm for a 70 mm wheel, with no cartridge. Each cartridge adds 10 mm.
  - **Motor turning with the wheel:** its wires would wind up, which D1 forbids.
  - With no cartridge, the speed target needs 9.4 to 14.7:1 of outside reduction (wheels 60 to 70 mm, 1.5 to 2 m/s, free speed; assumed wheel sizes).
- **Why it matters.** It decides where the motor goes, the wheel size, whether cartridges are used at all and how the whole module is stacked.
- **Quickest way to find out.** Ask the coach which limit gives. Measure a real motor with its plugs and bent cable fitted.
- **Until then.** S4 is a Must and S8 a Should, so keep S4 and allow height over 150 mm with the reason written down. Do not assume plugs take no room.

### 2. What counts inside the 100 mm square, and the module-to-frame joint (S2, S4, A2, F1, S3): two readings and missing
- **Two readings.** (a) The square holds everything belonging to the module, including its share of the frame wall, plugs and cable bend. (b) The square holds only the moving module and its own plates, and the frame may wrap outside it. S2 says nothing sticks past the frame, so the corner of the square is presumably the frame's outer corner, but this is not said.
- **Numbers.** A wheel's steering sweep is the diagonal of its plan rectangle: 65 mm for 60 x 25, 74 mm for 70 x 25 (assumed widths). Under (a), 13 to 17 mm per side is left for the frame and everything else.
- **Missing.** The mounting pattern, which faces the frame offers, frame wall thickness, and whether the module may reach inward above or below the frame.
- **Why it matters.** Wheel size, motor position and the joint a spare module uses.
- **Quickest way.** Coach decision.
- **Until then.** Use (a). Treat the joint as part of this job and state its pattern. Don't assume room outside the square.

### 3. Steering speed with this servo (D12, D3, B9, D5, D13): only just
- **What.** 90 degrees in 0.3 s is 300 deg/s, or 50 rpm at the wheel. The MG995-360 listings give 50 to 77 rpm with no load (`allowed_parts.csv`; one seller's 50 rpm at about 5 V, figures mostly quoted for the angle version). At 1:1 and 50 rpm there is no margin even unloaded, before acceleration or control delay. The coach's 600 deg/s (100 rpm) would give 0.15 s, but its method and voltage are unknown.
- **Why it matters.** Whether steering needs a step-up stage. A step-up divides torque and multiplies the servo's own play at the wheel (gap 4).
- **Two readings of "in about 0.3 s".** Wheel off the floor at full command; or robot on tiles, from the command until the angle is within D13's 2 degrees. Use the second.
- **Quickest way.** Buy the servo. Film it, or log it with the AS5600, at the voltage of the port it will use, loaded and unloaded. Check that voltage for both the Control Hub and Servo Hub.
- **Until then.** 50 rpm free (low), 62 (middle), 77 (high). Assumed under load: 70 to 90 % of free. 100 rpm only as the high case.

### 4. The 2 degree figures and how they add up (D4, D5, D13, D11, brief "accurate"): two readings and missing
- **What.** Three separate limits of about 2 degrees: sensor reading (D4), play (D5) and holding error (D13). No total wheel pointing error is given. "±2 degrees" (D4, D13) is a 4 degree band; "2 degrees or less of play" (D5) reads as 2 degrees in total.
- **Readings of D5.** Total free movement, stop to stop, at the wheel with the servo held (use this); or ±2 degrees.
- **Numbers.** 2 degrees is 0.52 mm of backlash at a 15 mm pitch radius and 0.87 mm at 25 mm. The servo's own output play is unpublished (assumed 1 to 3 degrees), so it alone may use the whole allowance. At 300 deg/s the wheel moves 3 to 6 degrees in one 10 to 20 ms control loop (assumed loop time), so D13 also depends on servo dead band and on slowing down near the target.
- **Why it matters.** Where the sensor reads from (play outside the sensed path is invisible to it), the number of gear stages and the step-up in gap 3.
- **Missing.** How each is measured, at what torque, and on which floor.
- **Quickest way.** A servo and printed gear test coupon: hold the servo, apply an assumed 0.1 Nm each way, and measure the wheel angle.
- **Until then.** Check all three separately. Play is total, under 0.1 Nm. Don't assume zero servo play.

### 5. Wiring the sensor to a stock Control Hub (D4, A6, E3, E5, B9): possible contradiction, check first
- **What.** A6 (Must) needs stock REV cables only. The listed AS5600 boards are bare breakouts (23 x 23 and 22 x 22); no listing shows a REV-compatible socket. Joining one to a stock cable seems to need soldering or an adapter.
- **What.** E3 needs each sensor powered from its own port. From general knowledge, not checked here: the hub has two analog connectors with two channels each, so four analog sensors would share two power pins. It has four I2C buses, one also used by the built-in IMU, so one AS5600 per bus may be the only way to satisfy E3. The chip also gives PWM, and whether the SDK can read it accurately is not established.
- **Why it matters.** The sensor's output mode, the cable exit, the soldering step in assembly and whether a competition build is legal (R1).
- **Two readings of A6.** Soldering a cut stock cable to the board is stock wiring; or it is a custom harness. Use: soldering the module's own sensor lead once is allowed, no crimping and no custom harness between module and hub. Flag it for the coach.
- **Quickest way.** REV's Control Hub port documentation, then the AS5600 board in hand.
- **Until then.** Don't assume analog satisfies E3, or that any board plugs in directly.

### 6. Loads are missing (D2, F1, J3, D11, brief "kids drive it at full speed")
- **What.** Only the whole robot's mass is given (about 10 kg, brief). No impact, drop, side load, floor, run time or service life.
- **Numbers (assumed).** Static load 25 N per wheel. A 10 kg robot stopping from 1.75 m/s in 10 mm sees about 1.5 kN in total. A kick or a drop onto one wheel could put that on one module.
- **Why it matters.** Steering bearing spacing (the only allowed bearings have 17 and 8 mm bores), printed wall sizes, D11 and print orientation.
- **Quickest way.** Coach decision on the knock to survive; then a drop or bump test on the first print.
- **Until then.** Per wheel: 25 N vertical static; 30 N drive or side force in normal driving; a single knock of 250 N (low case for the design: 500 N). All assumed.

## Could change a mechanism

### 7. Push and turn torque against motor current (D2): missing and only just
- "Enough torque to push and turn" has no number, so it is untestable. Sourced: 0.105 Nm and 8.5 A stall at 12 V; 20 A battery fuse.
- Assumed (friction 1.0, 25 N per wheel, 70 mm wheel): slipping a wheel needs about 0.9 Nm. At 12.6:1 and 70 % efficiency, stall gives about 0.93 Nm, so wheels slip only near stall. Four motors near stall is about 34 A, over the fuse.
- **Readings of the speed target:** free speed or speed on tiles. Use speed on tiles, taken as 80 % of free (assumed) until driven.
- **Quickest way.** Coach names a push test; measure tread friction with a spring scale.
- **Until then.** Friction 0.6 (low) / 0.9 / 1.2 (high), assumed.

### 8. The sensed part and the steering axis (D1, D4, D11): missing
- Drive must reach a wheel that turns forever from a motor that does not turn. If drive uses the steering axis, the sensor may have to read a geared part. D4 allows that only if one reading gives one wheel angle: a sensed part turning once per 1 or per whole number n of wheel turns works (error at the sensor then counts n times); a sensed part turning faster than the wheel does not.
- **D11 against the datasheet.** D11 allows the magnet about 1 mm off centre. `allowed_parts.csv` gives 0.25 mm maximum offset for a 6 mm magnet and a 0.5 to 3 mm gap (AS5600 datasheet). A design can pass D11 and fail D4. Use 0.25 mm for design, 1 mm only as the pass line for D11.
- D1 gives no tolerance on "axis through the contact patch". Use axis within 1 mm of the middle of the tread (assumed).
- Silent: whether steering rotation also turning the wheel (coupled drive) must be corrected, and by whom. D1's "without moving the robot" could be read to forbid it. Use: allowed if code cancels it.
- **Quickest way.** AS5600 on a printed test jig, offset moved on purpose, reading logged against a protractor.

### 9. Calibration and spare swap (S3, A2, D4): missing
- A spare that fits any corner still has its own magnet angle. Silent on who sets zero, how, and how long a swap may take. Cable length from each corner to the hubs is not given.
- **Why it matters.** Whether the module needs a zeroing mark or jig, and the cable exit.
- **Until then.** A spare may need one zero value entered in software; no hardware adjustment. Swap target 5 minutes with plain tools (assumed).

### 10. Is the motor's gearbox optional? (B9, D2): two readings
- "HD Hex motor with its UltraPlanetary gearbox and cartridges": (a) the UltraPlanetary output stage must be used, with any number of cartridges; (b) the bare HD Hex (REV-41-1291, 74.1 mm can, 3.2 mm shaft with pressed pinion) is also allowed.
- The files also disagree about "0 cartridges": `dimensions.csv` shows a 5 mm female hex output (90 mm long); `motor_specs.csv` says the output is the motor shaft and pinion with no gearbox.
- (b) saves about 16 mm, which matters for gap 1. **Use (a)** until the coach decides.
- **Quickest way.** Look at the kit: fit only the mounting plate and output stage and see whether it drives.

### 11. Metal shafts (D10, B9, B2): parts unknown
- B9 says 5 mm **aluminium** hex. `allowed_parts.csv` found no maker with a stated aluminium one; REV's is stainless (SUS303) and AndyMark's material is not stated. Aluminium strength is not found.
- The allowed bearings have 8 and 17 mm bores; 5 mm hex is 5.77 across corners, so a printed adapter in a 608 has about a 1.1 mm wall at the corners. The motor's female hex engages only about 8 mm.
- **Readings.** D10 (metal for drive torque) is met by stainless; B9's "aluminium" is not. Does steering torque count as "drive torque"? Use: D10 covers the drive path only, and either metal is accepted, recorded as a deviation from B9.
- **Until then.** Size for aluminium strength (assumed 6061 or weaker); don't assume a grade.

### 12. Servo and sensor parts figures (B9, D3, R1): parts unknown
- MG995-360: stall torque 0.83 to 1.47 Nm, current 1.2 to 2.5 A, body height 39 to 43 mm, ear hole pattern not confirmed, horn and spline from another listing. Mass 55 to 69 g.
- R1 limit "8 W and 4 A at 6 V": by electrical stall power 1.2 to 2.5 A at 6 V is 7 to 15 W (fail possible); by peak mechanical output (stall torque x free speed / 4) about 3 W or less (pass). The list does not say which. Use mechanical output, and confirm with the current FTC rule.
- AS5600: two board shapes, hole positions unknown for one, 3.3 V variant to be confirmed on the part. 4 x 2 magnet: no maker or price found.
- **Quickest way.** Buy and measure one of each before CAD is frozen.
- **Until then.** Use the largest listed body; make sizes parameters; use the 6 x 2.5 magnet.

### 13. Floor clearance and wheel size (S6, D7, D2): missing
- No wheel diameter or width, no tread wear allowance. Parts below the axle must still clear 10 mm after tread squash and wear, which pushes the wheel larger while S8 pushes it smaller.
- "Frame" (15 mm) against "everything else" (10 mm): does the module's mounting plate count as frame? Use yes.
- D7 names FTC tiles only; outreach floors (carpet, gym) are not mentioned. Use FTC tiles.

### 14. Untestable musts and wishes (D7, D2, F1, brief): untestable
- D7 "grip": no friction figure. Suggested check: coefficient 0.8 or more on a tile (assumed).
- F1 "stiff enough": no deflection figure. Suggested: wheel axis tilts under 1 degree under the 30 N side load (assumed).
- D11 "knocks": see gap 6.
- "A rookie team could build it", "easy to assemble", "compact", "accurate" (brief): no measure. The scorecard will need countable ones such as printed part count, screw count, soldered joints and assembly minutes.
- A1 "plain tools": whether flush cutters, a file, glue or threadlocker count is not said. Use yes.

## Minor

15. **J6, J7, B6.** A 5.7 mm insert gives at most 5.7 mm of thread; "about 3 mm" is the floor. PETG pull-out figure (about 1.17 kN) is second-hand, hole size unstated. M3 insert, washer and nylock sizes are partly unconfirmed: measure.
16. **J6 and the motor face.** Screws into the motor's own metal threads are not inserts, so the 3 mm rule does not clearly apply. Use it anyway, within the 7 or 10 mm hole depth.
17. **B4.** Belt tensioner travel and tension are not specified; listed working tension (about 26 N) is a scaled figure. A belt is optional.
18. **P2 to P4.** "Basic printer" bed size beyond 256 mm and printer accuracy are not stated. P10's coupons cover fits; measured insert hole is 4.2 mm (sourced).
19. **Drive encoder.** The list is silent on wheel speed or distance feedback. Use: the motor's encoder socket must stay reachable for a cable.
20. **Cost and count.** No module cost limit beyond B1 and the $10 servo (MG995 listed at $6.95). The motor kit is listed at $50 (another listing $45).

## Questions for the coach

1. The motor does not comfortably fit 100 mm square and 150 mm tall together (gap 1). Which gives first: height, footprint (may the module reach inward past the square above the frame?), or may we use the motor without its gearbox?
2. Does the 100 mm square include the frame wall and the motor and sensor plugs, with its corner on the robot's outer corner?
3. Can you test the servo you have: time for 90 degrees under a known load, on which port and voltage, and how much the horn wobbles when held?
4. Is soldering the AS5600 to a cut REV cable acceptable for "stock wiring", and do you have the board and motor in hand to measure?
5. What knock must a module survive (for example, driving into a wall at full speed), and is stainless hex shaft acceptable if aluminium cannot be bought?
