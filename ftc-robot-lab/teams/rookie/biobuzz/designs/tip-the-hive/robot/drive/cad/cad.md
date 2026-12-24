# tip-the-hive: drive base, power and signs

Two printed rails and two front blocks bolt to the intake's side plates. Rear wheels (printed hub, TPU tyre, 90 mm) are driven by REV-41-1600 4:1 + 5:1 motors (about 19:1); front REV omnis run free. Battery on two cross beams, hub on a tray (left), switch at left rear, one sign a side. 22 printed parts, **0.38 kg, 15 h** (plan 0.85 kg, 30 h). **25 M3 screws (plan 55), 13 new inserts (35), 6 M3x4 grubs, 4 cable ties + the lead ties, 1 strap.** Also uses the intake's 8 bench-foot inserts. `scripts/cad.py`: 313 parts with intake and launcher, 0 problems.

## Go together

| Step | Do | Screws |
|---|---|---|
| 1 | Inserts: 2 in each rail; 3 (tray), 2 (switch) and 2+2 (signs) in the side plates | |
| 2 | Each rail: rear collar into the nose hole, motor in, 2 screws from outside. Bearing in from outside, shaft through bearing and collar into the motor. Grub from below, through the slot | 2 M3x8, grub |
| 3 | Slide both beams through one rail, add the other rail. Screw each rail to its side plate: low pair from inside (foot inserts), high pair from outside. The plates trap the beams | 8 M3x12 |
| 4 | Front: bearing into block (inner side) and plate (outside). Block to foot inserts. Shaft in from outside through plate and block; push the collar on its inner end, grub it. Spacer, omni, end cap (drop of CA) | 4 M3x12, 2 grubs |
| 5 | Rear tyre onto hub, hub onto shaft, grub through the hole in the tyre | 2 grubs |
| 6 | Tie the hub to the tray (2 ties, in the tray's grooves), tray to left plate | 3 M3x12 |
| 7 | Switch bracket, tie the switch on; signs | 6 M3x8 |
| 8 | Battery in from the back against the front stop, strap; cables, ties | |

**Fits:** bearing seat 9.2; flange recess 11.5 x 1.2 (flange size assumed); shaft bores 5.15; end cap 4.95; grub thread cut straight into PETG (2.7); insert 4.0, screw 3.4; tyre 0.25 tight on a ridged rim.

**Signs:** number is a placeholder `00000` (`TEAM_NUMBER`). Print face up in red PETG and change to white at 2.0 mm height: digits are white, no glue (the leg tops above 2 mm come out white too). Blue spare set: the same two files in blue then white; not modelled or counted.

**Cables:** 5 mm tie hole in each rail at (Y -128, Z 80) on the side plates' hole; three 4 mm tie holes in the rear beam (X -130, -90, 90); two slots in the tray's rear arm. Routes as `interfaces.md` section 5. Leads are not modelled.

## Changed from the concept and interfaces.md

- No battery deck: the battery sits on the two beams, with stop and side guides on the front one. A 300 x 94 deck would not fit the bed.
- Beams have no screws. Rear beam is 16 wide (Y -146..-130), for the strap slots.
- Sign and carrier are one part: 2 screws a side, not 4.
- Hub on two ties, no screws into it (hole positions unknown).
- Added 4 shaft collars: without them a shaft can walk out of the motor or the bearings.
- Rear shafts are the 75 mm ones from the motor boxes. Front shafts are 60 mm (X 132..192), two from one 135.
- Switch sits 1.3 further out (X -194..-169) to let a tie pass behind it.
- Switch is on the left (concept: right), as interfaces.md.

## Measure before printing

Control Hub (which face has which ports; ties must miss them and the buttons). Switch outline and lever place (assumed 25 x 51 x 25). Bearing flange. Motor socket depth and face holes. Battery lead end; **battery to switch cable, about 190 mm needed**. Intake foot inserts must take an M3x12 to 6 mm past the face.

## Worries

- Each 110 mm motor hangs on 2 face screws only.
- Tyre may creep on the hub under hard braking; a drop of CA if it does.
- Grubs and the omni end caps hold in plastic only: check them before each match.
- Rails have 0.2 clearance on the beams; they may tick.
- Nothing guards the rear wheels (X to 195) or the switch.
