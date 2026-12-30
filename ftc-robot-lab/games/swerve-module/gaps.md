# Gaps in the swerve module requirements

One module, requirements mode. Sources: `games/swerve-module/requirements.md` (IDs below), `teams/outreach/brief.jsonl`, `teams/outreach/swerve-module/allowed_parts.csv`, `inventory/dimensions.csv`, `inventory/motor_specs.csv`. There is no manual, so "silent" means the requirements list and the brief do not say. Numbers are **sourced** where a file or ID is named and **assumed** otherwise. There is no match table and no `limits.json`.

Words searched in `requirements.md` for the "missing" items: load, force, torque, impact, drop, kg, mass, weigh; life, hours, wear, durab; toleran, accura, concentric, offset; calibrat, zero; encoder, odometr; time to, minutes, cost, price; connector, plug, lead, cable length; floor, carpet, surface; mount, attach, interface, bolt pattern; voltage, volt, 5 V, 6 V.

## Decided by the coach

These settle the questions below, and beat any "until then" line that disagrees.

- **Axis:** the steering axis may sit off the middle of the 100 mm square. The wheel is at the outer corner, its axis equally far from both outside edges (S9).
- **The square (S4):** it holds the whole module, motor and sensor plugs included. One corner of it is the robot's outer corner.
- **Sensor wiring (A6):** soldering the angle sensor to a cut REV cable is fine: one small job per module.
- **Shaft (B9, D10):** stainless 5 mm hex is fine in place of aluminium.
- **Servo (D3, B9):** fixed. The coach's build uses the MG995 continuous, so design and judge with that. The REV Smart Robot Servo (REV-41-3334) is the only alternative.
- **Sideways hit:** a module must survive 250 N sideways on the wheel at the floor, along the axle, from either side, with the wheel pointing any way: nothing breaks and no joint opens. Harder hits are for a bumper on the chassis. (Added after stage 2's first look, for every design.)
- **Height (S8):** about 230 mm is acceptable for a module with the motor over the wheel, but such a module should be clearly smaller than 100 mm square. (After stage 2's second look.)
- **Steering ratio (D12, D5):** anything from 1:1 to 1:2 (the wheel turning up to twice as fast as the servo) is fine. The coach's 600 deg/s isn't a measurement: use the published 62 to 77 rpm.
  - So D12's "about 0.3 s" passes at 1:1 with a typical MG995 and no drive load, about 0.35 s. (Main session's reading; the coach confirms it with the scorecard.)
  - So D5's 2 deg covers the play the design adds between servo and wheel. The servo's own play, times the ratio, is reported beside it and not gated. (Same.)
- **Knocks:** survive 2,000 N at the robot's corner and 660 N up through one wheel (the middle estimates in the team's `duty.md`).

## Could change the whole strategy

### 1. What counts inside the 100 mm square, and the module-to-frame joint (S2, S4, A2, F1, S3): two readings and missing
- **Two readings.** (a) The square holds everything belonging to the module, including its share of the frame wall, plugs and cable bend. (b) The square holds only the moving module and its own plates, and the frame may wrap outside it. S2 says nothing sticks past the frame, so the corner of the square is presumably the frame's outer corner, but this is not said.
- **Numbers.** A wheel's steering sweep is the diagonal of its plan rectangle: 65 mm for 60 x 25, 74 mm for 70 x 25 (assumed widths). That leaves 35 or 26 mm of the 100 mm, in total across the square, not per side.
- **A second two readings: the steering axis.** S4 does not say it sits in the middle of the square. (a) It may sit anywhere the sweep stays inside the square; (b) it is centred. This changes where the motor fits (gap 4). Use (a): no requirement asks for centring.
- **Missing.** The mounting pattern, which faces the frame offers, frame wall thickness, and whether the module may reach inward above or below the frame.
- **Why it matters.** Wheel size, motor position, the steering axis position and the joint a spare module uses.
- **Quickest way.** Coach decision.
- **Until then.** Use (a). Treat the joint as part of this job and state its pattern. Don't assume room outside the square.

### 2. The 2 degree figures and how they add up (D4, D5, D13, D11, brief "accurate"): two readings and missing
- **What.** Three separate limits of about 2 degrees: sensor reading (D4), play (D5) and holding error (D13). No total wheel pointing error is given. "±2 degrees" (D4, D13) is a 4 degree band; "2 degrees or less of play" (D5) reads as 2 degrees in total.
- **Readings of D5.** Total free movement, stop to stop, at the wheel with the servo held (use this); or ±2 degrees.
- **Numbers.** 2 degrees is 0.52 mm of backlash at a 15 mm pitch radius and 0.87 mm at 25 mm. The servo's own output play is unpublished (assumed 1 to 3 degrees), so it alone may use the whole allowance. At 300 deg/s the wheel moves 3 to 6 degrees in one 10 to 20 ms control loop (assumed loop time), so D13 also depends on servo dead band and on slowing down near the target.
- **Why it matters.** Where the sensor reads from (play outside the sensed path is invisible to it), the number of gear stages and the step-up in gap 5.
- **Missing.** How each is measured, at what torque, and on which floor.
- **Quickest way.** A servo and printed gear test coupon: hold the servo, apply an assumed 0.1 Nm each way, and measure the wheel angle.
- **Until then.** Check all three separately. Play is total, under 0.1 Nm. Don't assume zero servo play.

### 3. Loads are missing (D2, F1, J3, D11, brief "kids drive it at full speed")
- **What.** Only the whole robot's mass is given (about 10 kg, brief). No impact, drop, side load, floor, run time or service life.
- **Numbers (assumed).** Static load 25 N per wheel. A 10 kg robot stopping from 1.75 m/s in 10 mm sees about 1.5 kN in total. A kick or a drop onto one wheel could put that on one module.
- **Why it matters.** Steering bearing spacing (the only allowed bearings have 17 and 8 mm bores), printed wall sizes, D11 and print orientation.
- **Quickest way.** Coach decision on the knock to survive; then a drop or bump test on the first print.
- **Until then.** Per wheel: 25 N vertical static; 30 N drive or side force in normal driving; a single knock of 250 N (low case for the design: 500 N). All assumed.

## Could change a mechanism

### 4. Room for the motor (S4, S8, S2, S6, D1, B9): tight spot, not a contradiction

*Out of date since S9: this table lets the steering axis sit anywhere. With the wheel at the outer corner, use the wheel sizes in the team's `duty.md`.*
- **What.** Sourced (REV drawing, `dimensions.csv`): HD Hex with UltraPlanetary is 90 / 100 / 110 / 120 mm long, face to back, with 0 / 1 / 2 / 3 cartridges, plus a 6 mm boss. It is 38 mm across flats and 43.6 across corners. Plugs are extra.
- **Check run.** The motor was a hex prism (boss included in its length), tried at every tilt and heading in 1.5 degree steps and every roll in 5 degree steps, in a 100 x 100 x 150 mm space, 10 mm off the floor and 2 mm (assumed) clear of the steering sweep, with the steering axis anywhere the sweep stays in the square. Plug room is 15 mm (assumed), straight behind the motor at full cross section. Wheel sizes are assumed.
- **Result with plug room.** Numbers are the most spare, in mm, as side / height: how much narrower than 100 or lower than 150 the space could be. The two need not come from the same position. "Flat" is within 15 degrees of level, "upright" within 15 of vertical, "tilted" between.

| Cartridges | Wheel D x width | Flat | Tilted | Upright |
|---|---|---|---|---|
| 0 | 50 x 20 | no | 22 / 45 | 21 / 29 |
| 0 | 60 x 25 | no | 13 / 30 | 9 / 29 |
| 0 | 70 x 25 | no | 7 / 15 | 0.6 / 29 |
| 0 | 80 x 30 | no | no | no |
| 1 | 50 x 20 | no | 19 / 36 | 18 / 19 |
| 1 | 60 x 25 | no | 9 / 20 | 9 / 19 |
| 1 | 70 x 25 | no | 1 / 4 | 0.5 / 19 |
| 1 | 80 x 30 | no | no | no |
| 2 | 50 x 20 | no | 17 / 19 | 18 / 9 |
| 2 | 60 x 25 | no | 7 / 9 | 9 / 9 |
| 2 | 70 x 25 | no | no | 0.5 / 9 |
| 2 | 80 x 30 | no | no | no |
| 3 | 50 x 20 | no | 8 / 7 | no |
| 3 | 60 to 80 | no | no | no |

- **Without plug room** (not buildable as is, shows what a shorter or bent plug could free): flat fits with 0 cartridges on all four wheels with 5 mm side spare; 1 cartridge also fits on all four wheels, and 2 or 3 on wheels up to 70 mm, tilted or upright.
- **If the axis must be centred** (gap 1, reading b), with plug room: upright never fits; only tilted fits, with 0 cartridges up to a 70 mm wheel and 1 cartridge up to 60 mm.
- **What the check leaves out.** Steering bearings, gears, the drive path to the wheel, the motor mount, frame walls and cable bends. A fit here is room for the motor, not a working module. Side spare is the total for both walls.
- **Why it matters.** Motor position, wheel size, cartridge count and the outside reduction: with no cartridge the speed target needs 9.4 to 14.7:1 outside the motor (60 to 70 mm wheels, 1.5 to 2 m/s, free speed).
- **Quickest way to find out.** Measure a real motor with its plugs and bent cable fitted.
- **Until then.** Keep S4. Allow 15 mm for plugs. Don't assume a wheel over 70 mm.

### 5. Steering speed with this servo (D12, D3, B9, D5, D13): tight spot at 1:1
- **What.** 90 degrees in 0.3 s is 300 deg/s, or 50 rpm at the wheel. The MG995-360 listings give 50 to 77 rpm with no load (`allowed_parts.csv`; one seller's 50 rpm at about 5 V, figures mostly quoted for the angle version). At 1:1 and 50 rpm there is no margin even unloaded, before acceleration or control delay. This is not a contradiction: a step-up between servo and wheel buys speed. With the assumed loaded speed below, the ratio needed (wheel to servo) is about 1.4 (low), 1.0 (middle) and under 1 (high). At 1.4, 0.83 Nm of stall torque becomes about 0.6 Nm at the wheel, against an assumed 0.2 Nm to turn a standing wheel on a tile. The coach's 600 deg/s (100 rpm) would give 0.15 s, but its method and voltage are unknown.
- **Why it matters.** Whether steering needs a step-up stage. A step-up divides torque and multiplies the servo's own play at the wheel (gap 2).
- **Two readings of "in about 0.3 s".** Wheel off the floor at full command; or robot on tiles, from the command until the angle is within D13's 2 degrees. Use the second.
- **Quickest way.** Buy the servo. Film it, or log it with the AS5600, at the voltage of the port it will use, loaded and unloaded. Check that voltage for both the Control Hub and Servo Hub.
- **Until then.** 50 rpm free (low), 62 (middle), 77 (high). Assumed under load: 70 to 90 % of free. 100 rpm only as the high case.

### 6. Wiring the sensor to a stock Control Hub (D4, A6, E3, E5, B9): unconfirmed, check first
- **What.** A6 (Must) needs stock REV cables only. The listed AS5600 boards are bare breakouts (23 x 23 and 22 x 22); no listing shows a REV-compatible socket. Joining one to a stock cable seems to need soldering or an adapter.
- **What.** E3 needs each sensor powered from its own port. From general knowledge, not checked here: the hub has two analog connectors with two channels each, so four analog sensors would share two power pins. It has four I2C buses, one also used by the built-in IMU, so one AS5600 per bus over I2C should satisfy E3 even if analog does not. So this is not shown to be a contradiction. The chip also gives PWM, and whether the SDK can read it accurately is not established.
- **Why it matters.** The sensor's output mode, the cable exit, the soldering step in assembly and whether a competition build is legal (R1).
- **Two readings of A6.** Soldering a cut stock cable to the board is stock wiring; or it is a custom harness. Use: soldering the module's own sensor lead once is allowed, no crimping and no custom harness between module and hub. Flag it for the coach.
- **Quickest way.** REV's Control Hub port documentation, then the AS5600 board in hand.
- **Until then.** Don't assume analog satisfies E3, or that any board plugs in directly.

### 7. Push and turn torque against motor current (D2): missing; current may be tight
- "Enough torque to push and turn" has no number, so it is untestable. Sourced: 0.105 Nm and 8.5 A stall at 12 V; 20 A battery fuse.
- Assumed (25 N per wheel, 70 % gear efficiency): with the reduction chosen for a free speed v, stall push per wheel is about 46 / v newtons, whatever the wheel size: 31 N at 1.5 m/s, 23 N at 2 m/s. Slipping a wheel needs 15 to 30 N (friction 0.6 to 1.2). Four motors at slip draw about 17 A (friction 0.6, 1.5 m/s) to over 30 A (friction 0.9, 2 m/s), against the 20 A fuse. So it depends on friction and speed; some combinations cannot slip the wheels at all.
- **Readings of the speed target:** free speed or speed on tiles. Use speed on tiles, taken as 80 % of free (assumed) until driven.
- **Quickest way.** Coach names a push test; measure tread friction with a spring scale.
- **Until then.** Friction 0.6 (low) / 0.9 / 1.2 (high), assumed.

### 8. The sensed part and the steering axis (D1, D4, D11): missing
- Drive must reach a wheel that turns forever from a motor that does not turn. If drive uses the steering axis, the sensor may have to read a geared part. D4 allows that only if one reading gives one wheel angle: a sensed part turning once per 1 or per whole number n of wheel turns works (error at the sensor then counts n times); a sensed part turning faster than the wheel does not.
- **D11 against the datasheet.** D11 allows the magnet about 1 mm off centre. `allowed_parts.csv` gives 0.25 mm maximum offset for a 6 mm magnet and a 0.5 to 3 mm gap (AS5600 datasheet). A design can pass D11 and still lose accuracy that D4 needs. Use 0.25 mm for design, 1 mm only as the pass line for D11.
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
- (b) saves about 16 mm of length, which widens the room in gap 4. **Use (a)** until the coach decides.
- **Quickest way.** Look at the kit: fit only the mounting plate and output stage and see whether it drives.

### 11. Metal shafts (D10, B9, B2): parts unknown
- B9 says 5 mm **aluminium** hex. `allowed_parts.csv` found no maker with a stated aluminium one; REV's is stainless (SUS303) and AndyMark's material is not stated. Aluminium strength is not found.
- The allowed bearings have 8 and 17 mm bores; 5 mm hex is 5.77 across corners, so a printed adapter in a 608 has about a 1.1 mm wall at the corners (in a 6003, about 5.6 mm). The motor's female hex engages only about 8 mm.
- **Readings.** D10 (metal for drive torque) is met by stainless; B9's "aluminium" is not. Does steering torque count as "drive torque"? Use: D10 covers the drive path only, and either metal is accepted, recorded as a deviation from B9.
- **Until then.** Size for aluminium strength (assumed 6061 or weaker); don't assume a grade.

### 12. Servo and sensor parts figures (B9, D3, R1): parts unknown
- MG995-360: stall torque 0.83 to 1.47 Nm, current 1.2 to 2.5 A, body height 39 to 43 mm, ear hole pattern not confirmed, horn and spline from another listing. Mass 55 to 69 g.
- R1 limit "8 W and 4 A at 6 V": by electrical stall power 1.2 to 2.5 A at 6 V is 7 to 15 W (fail possible); by peak mechanical output (stall torque x free speed / 4) about 3 W or less (pass). The list does not say which. Use mechanical output, and confirm with the current FTC rule.
- AS5600: two board shapes, hole positions unknown for one, 3.3 V variant to be confirmed on the part. 4 x 2 magnet: no maker or price found.
- **Quickest way.** Buy and measure one of each before CAD is frozen.
- **Until then.** Use the largest listed body; make sizes parameters; use the 6 x 2.5 magnet.

### 13. Floor clearance and wheel size (S6, D7, D2): missing
- No wheel diameter or width, no tread wear allowance. Parts below the axle must still clear 10 mm after tread squash and wear, which pushes the wheel larger while the room for the motor (gap 4) pushes it smaller.
- "Frame" (15 mm) against "everything else" (10 mm): does the module's mounting plate count as frame? Use yes.
- D7 names FTC tiles only; outreach floors (carpet, gym) are not mentioned. Use FTC tiles.

### 14. Untestable musts and wishes (D7, D2, F1, brief): untestable
- D7 "grip": no friction figure. Suggested check: coefficient 0.8 or more on a tile (assumed).
- F1 "stiff enough": no deflection figure. Suggested: wheel axis tilts under 1 degree under the 30 N side load (assumed).
- D11 "knocks": see gap 3.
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

1. May the steering axis sit off the middle of the 100 mm square? It decides whether the motor can stand upright beside the wheel (gap 4).
2. Does the 100 mm square include the frame wall and the motor and sensor plugs, with its corner on the robot's outer corner?
3. Can you test the servo you have: time for 90 degrees under a known load, on which port and voltage, and how much the horn wobbles when held?
4. Is soldering the AS5600 to a cut REV cable acceptable for "stock wiring", and do you have the board and motor in hand to measure?
5. What knock must a module survive (for example, driving into a wall at full speed), and is stainless hex shaft acceptable if aluminium cannot be bought?
