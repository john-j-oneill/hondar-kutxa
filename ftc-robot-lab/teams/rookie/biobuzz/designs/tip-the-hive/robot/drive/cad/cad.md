# tip-the-hive: drive base, power and signs

Two printed rails and two front blocks bolt to the intake's side plates. Rear wheels (printed hub, TPU tyre, 90 mm) are driven by REV-41-1600 4:1 + 5:1 motors (about 19:1); front REV omnis run free. Battery on two cross beams, hub on a tray (left), switch snapped into the left rear side plate, one sign a side.

23 printed parts (one is the switch coupon). Fitted: **0.40 kg** (coupon left out), plus **0.065 kg for the blue signs** = 0.47 kg (plan 0.85). About 15 h. **23 M3 screws (plan 55), 11 new inserts (35), 8 M3x4 grubs, 1 strap, 12 cable ties** (2 hub, 10 leads). Also uses the intake's 8 bench-foot inserts.

**Print from `robot/cad/print/` only**: this module's folder lacks the holes it cuts in the intake's plates.

## Go together

| Step | Do | Screws |
|---|---|---|
| 0 | Print `fit coupon switch`; snap the switch into the 28.5 and 27.5 holes. If only 27.5 holds, set `SW_W`. Build the gearboxes and label the motors DL, DR | |
| 1 | Inserts: 2 in each rail; 3 (tray) and 2 + 2 (signs) in the side plates | |
| 2 | Each rail: rear collar into the nose hole, motor in, 2 screws from outside (diagonal holes). Bush in from outside, shaft through bush and collar into the motor. Grub from below, through the slot | 2 M3x8, grub |
| 3 | Slide both beams and the tail bar into one rail, add the other. Screw each rail to its side plate: low pair from inside, high pair from outside. The plates trap the beams | 8 M3x12 |
| 4 | Front: bush into block (inner side) and plate (outside). Block to foot inserts. Shaft in from outside; inner collar, grub. Spacer, omni, outer collar, grub. No glue | 4 M3x12, 4 grubs |
| 5 | Hub onto its tray's ledges, between the end stops; 2 ties. Tray to left plate, **before the launcher goes on** | 3 M3x12 |
| 6 | Snap the switch in from outside. Signs | 4 M3x8 |
| 7 | Tyre onto hub, hub onto shaft, grub through the hole in the tyre | 2 grubs |
| 8 | Battery in from the back, lead end rearward and on the left; lower it between the two lips; strap. Leads and ties | |

To take the battery out: open the strap, lift the back end 6 mm, slide out.

**Fits:** bush seat 9.2, flange recess 13.2 x 2 (drawing); shaft bores 5.15; grub thread cut into PETG (2.7); insert 4.0; screw 3.4; tyre 0.25 tight; switch hole 28.5 x 10.6 in a 3 wall, bezel recessed 7.

**Signs:** `TEAM_NUMBER` is the placeholder `00000`. Red PETG, change to white at 2.0 mm: only the digits are above that. Blue spare set: the same two files, blue then white.

**Carry the robot by the channel walls, never the flap rod.** (Build instructions; no longer on the signs.)

## Numbers

- **Printed wheel hex:** stall torque 0.105 x 19 = 2.0 Nm. Bore 18.5 long, hex side 2.89: peak pressure 2T / (a2 L) = **26 MPa**, against PETG about 50 (assumed). The tyre slips first at about 0.95 Nm (12 MPa). Printed with the hex upright.
- **Two motor screws:** 0.4 kg at 55 mm = 0.22 Nm, 2.2 Nm at 10 g. The diagonal pair (8, 13.9 off axis) puts one screw 36 mm from the face edge it tips about, up or down: 6 N standing, 61 N at 10 g, 4 MPa under the head. Stall torque is 63 N shear a screw, inside the friction of two tightened M3 (assumed 300 N clamp).
- **Rear shaft:** bush moved into the wheel; overhang 11 mm (was 18.5), 1.7 times the load before bending.
- Rearmost point is now the tyre, Y -200 (was -214). Length about 17.0 in of 18. Backward lift about 0.9 g (was 1.0; estimate).

## Measure before printing

Switch in the coupon. Battery-to-switch: about 170 mm routed, lead 150 plus the switch's own lead (length not found). Motor socket depth (4:1 + 5:1). Motor and encoder lead lengths (add extensions if short). Intake foot inserts must take an M3x12 to 6 mm past the face.

## Worries

- Grubs hold in plastic: check before each match, pack two spare hubs and spare shafts.
- Motor screws may creep: retighten after the first practice.
- Switch bridges and snap clips are untried in PETG. The rocker stands 1.5 proud of the plate, behind the wheels and omnis.
- Rails have 0.2 clearance on beams and bar; they may tick.

## Review findings

| Finding | Did | Still open |
|---|---|---|
| Real sizes: flange, shaft depth, battery lead, switch, hub | Flange 13 x 2; rear shafts \|X\| 146..195 (cut to 49); lead turned rearward; switch drawn to REV's model; hub drawn with its 4 holes | |
| Switch is the back corner; rear hit, backward tip, lever (driving 4, structures 1, rules 6) | Snapped into the left rear plate at (Y -130, Z 135), recessed. Bracket, tie, 2 screws, 2 inserts gone | Coupon |
| Battery may not reach switch (mechanism 6, joining) | Switch now about 170 routed from the lead end | Switch lead length |
| Hub: screws or ties | Ties: its flange is 9.6 thick, so M3x12 would bite only 2.4 and screws need a third size. Added end stops; front tie moved off the sensor ports (Y 72) | Ties can loosen: check |
| Printed hex bore (mechanism 3) | Kept printed, lengthened 14 to 18.5: numbers above | Wear in use; REV-41-1354 is the fallback |
| Pull in the rear | Rear axle Y -155 (wheelbase 250); rails end at -182 | |
| Sign lettering, white legs (rules 1, joining) | Lettering deleted; legs 2 thick, red; insert holes 6.4 deep | |
| Number, blue set (rules 2) | One constant; blue counted | Coach gives the number |
| Ball under the tail (driving 3) | Tail bar, underside Z 31, no screws | Test with a ball |
| Strap slots cut the rear beam (structures 4) | Beam widened to 24 at the slots (13 of section left, was 5); moved to Y -138..-114 | Break test not run |
| Strap friction only (structures 2) | Lip on a tongue behind the battery | |
| Motor screws on one line (mechanism 4, structures 6) | Diagonal pair: numbers above. Side plate edge notched for the key | |
| Wheel shafts bend (structures 3) | Rear bush moved out | Front unchanged: spares |
| Glued omni cap; wheels on one grub (assembly 4, joining) | Caps replaced by a fourth collar with a grub. Spare hubs listed | Rear hubs still on one grub |
| Open side bays can hold a ball (rules 5) | Dropped 67 and 75 spheres on the CAD (4 mm grid, approximate): small windows where one can rest, on the right over the front beam (about 30 x 12, 36 deep) and on the left near Y -100. Not covered: a lid costs parts and screws | **Open**, coach decides |
| Ties for leads; lead lengths (joining, assembly 5) | 10 ties added | Lengths unknown |
| Two print folders; three gearbox ratios (assembly 3, 6) | Note above; labelling in step 0 | |
| Tray before launcher (joining) | Step 5 | `interfaces.md` step 3 already says so |
