# tip-the-hive: bought parts measured against REV's files

mm. Sizes come from REV's STEP files and drawings (`inventory/dimensions.csv` has each part's full description). No `model.py` has been changed. "Computed" means worked out from the models, not printed on a drawing.

## Changes, most serious first

| Part | CAD has | Real (source) | Change (module) |
|---|---|---|---|
| Servo ears, REV-41-3334 | One 3.4 hole an end, on the centre line (s = SF-34 and SF+14, x = QX) | Two 4.5 open holes an end at x = QX +/-5, s = SF-34.8 and SF+14.7. No hole on the centre line (drawing) | **intake:** move to two screws and inserts an end, or at least one diagonal pair. As drawn the servo cannot be screwed on |
| Grip wheel hub, REV-41-1267 | Hub as wide as the 25 tyre | One hub face is flush; the other is 11 in, with an 8.5 boss that is 9 in (STEP) | **launcher:** 9 of end play as drawn. Turn the boss to the left and make the left spacer 9 longer (it ends at X -3.7) |
| Hex socket, REV-41-1600 | Shafts 8 past the motor face (launcher, intake), 6 (drive) | Hex ends 4.2 behind the face; the next gear stands about there. Allow about 4 past the face (computed). With no cartridge the pinion is not modelled, so check by hand | **launcher:** shaft right end stays 68.5, left end -62.5: cut to 131. **intake:** motor shaft ends at MOT_FACE+4: about 40 long. **drive:** rear shafts start at \|X\| 146: cut to 50 |
| Bearing flange, REV-41-1326 | 11.5 dia x 1.2 (`FL_D`, `FL_T`) | 13 dia x 2; barrel 9 x 3; overall 5 (drawing) | **drive:** `FL_D, FL_T = 13.0, 2.0` (recess 13.2 x 2). As drawn all six stand 2 proud, and at the front hit the omni spacers and collars |
| Switch, REV-31-1387 | 25 x 51 x 25 box held by a cable tie | See below: a snap-in rocker switch and an optional 45 x 31.5 x 3 bracket (STEP) | **drive:** replace the box, bracket part and tie with a panel cut-out or the real bracket. It needs about 27 clear behind a 3 wall |
| Control Hub, REV-31-1595 | Held by 2 cable ties; port faces unknown | Four 3.4 through holes, 88 x 128 (STEP) | **drive:** screw it. With the motor ports rearward: (Y, Z) = (-38.5, 114.5), (-38.5, 202.5), (89.5, 114.5), (89.5, 202.5). The tray's uprights and rails already cover these |
| Motor plugs, REV-41-1600 | Guard 8 behind the intake motor's back end | Both sockets face straight back, recessed about 2 in the cap (STEP). Plug sizes are in no file | **intake:** fit a real plug and bent lead into the 8 before printing the guard |
| Battery lead, REV-31-1302 | Route needs about 190 to the switch (255 in `interfaces.md`) | 150 plus XT30; leaves one end at one side edge (drawing, STEP) | **drive:** put the lead end rearward. The switch's input lead must supply the rest (length not found) |

Already matching: motor lengths 90 / 100 / 110, 38 across flats, 22 x 6 boss, M3 face holes on the 32 circle and their screw depths; servo body 40 x 20 x 38, shaft 10 off the middle, ear height (within 0.2) and ear length (54.6 for 54); battery 113.5 x 90.5 x 23; hub 143 x 103 x 29.5; omni 90 x 15 with a 5 hex; grip wheel 90 x 25; bearing seat 9.2; shaft hex 5.0.

## Switch

- **The bracket is optional (coach).** The switch snaps into a plastic hole, so a printed wall can have that hole.
- Hole: 28.5 x 10.6 in the bracket's STEP, 27.5 x 10.6 on REV's product page. Print a 3 thick test piece with both.
- Bezel 30.2 x 13.6, 2 proud. (The 32.4 width is the side clips, about 2 behind a 3 wall.)
- Rocker, the part that moves: 24.8 x 8.2, up to 8.5 in front of the wall.
- Behind a 3 wall: body 16.4, terminals 26.6. Wires leave straight back. No wires are modelled; REV says one male and one female XT30.
- With the bracket: three 3.7 holes 16 apart, 13.85 from the middle of the switch hole.
- REV suggests mounting it slightly recessed. As placed (outside the left plate, at X -194), check that the rocker is not the outermost thing.

## Control Hub and `interfaces.md`

"Upright inside the left plate" works with the flat back against the tray and the ports facing right (+X):

| With the motor end rearward | Where on the robot (Y, Z) |
|---|---|
| XT30 (two) | rear end, Y about -35, Z 188 |
| Motor and encoder ports (four each) | rear end, Y about -40, Z 126 to 174 |
| Servo ports (six) and two more 3-pin | bottom edge, Z about 116, Y -18 to 65 |
| HDMI and USB | top side wall, Z about 208, Y -3 to 64; about 48 below the flywheel motor |
| Sensor and RS485 ports | front end, Y 77 to 87 |
| Light and button (probably) | front end, Y about 90 |

This matches the leads in `interfaces.md` (motors to the rear end, servo to the bottom). Port numbers are not in the file. If the ties are kept, the front one (Y 75) overlaps the sensor ports' edge by about 1.

## Servo

- Spline: 25T, 6 dia, 4.2 long, M3 hole 6 deep. Lead 300 long, probably leaving the shaft-end face 4 to 6.5 above the case bottom.
- **The horn is still assumed** (22 dia, 3 thick, holes 15 apart). It is in neither the servo's STEP nor its drawing, and the kit's plastic horns have no file. Measure the one you use before printing the finger.
- REV sells aluminium horns REV-41-1820 and 1828, and its page links files for them. Not measured: the network refused the download.

## Wheels, collar and bearing

- **Traction wheel REV-41-1354** (suggested for the drive): 15 at the bore boss, hub and tread only 11 wide (the printed wheel is 24). For a printed hub plate, use six M3 on a 32 circle, one in line with the middle of each hex flat, with a hole for the 9 boss. The grip and omni wheels share this circle and the 16 circle.
- Full hole grids for all three wheels are in `dimensions.csv`.
- **Collar REV-41-1327:** 13 dia x 8, 6 bore, one M3 set screw at mid length. The printed collars are 4.4 long; a bought one would not fit the rear space (6.4).
- **Bearing:** yes, a bush. One acetal piece keyed to the hex, so it turns in its seat. Leave the seat free and do not clamp the flange.
- The motor's output has its own radial M3 set screw in the boss, hidden once the motor is mounted: tighten it first.

## Please add, or measure

- The servo horn (measure the kit's, or allow the download of REV-41-1828).
- Switch lead lengths; motor and encoder plug depth with the lead bent; battery fuse holder.
- With no cartridge (flywheel): push the shaft in by hand and measure how much goes past the face. Do the same with a 4:1 + 5:1 and a 5:1 motor to confirm the 4.
