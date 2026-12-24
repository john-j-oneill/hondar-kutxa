# Assembly review: tip-nonstop, ramp, gate and launcher

## Findings, worst first

1. **The motor screws will not go in (measured against REV drawing REV-41-1600).** The 32 mm face holes are six M3, 60 degrees apart, 7 mm deep. `model.py` puts four screws at 45/135/225/315 degrees. At any clocking at most 2 of the 4 line up. This affects both flywheel plates and the ramp motor in the right side plate.
   Fix: use 30/150/210/330 degrees in `motor_screw_pts`, taking 0 degrees from a motor flat as the drawing shows, then re-run the clash check.

2. **The ramp motor cannot come out without opening the robot's left plate (measured).** Its boss sits 6 mm into the right plate, but its back is 2 mm from the left plate. The 24 x 24 lead hole is too small for the 38 mm body to back into. At 2.1 mm of travel it already hits.
   Fix: make that hole a motor-shaped hexagon (about 39 mm across flats). That gives 8 mm of travel. Check that the plate is still stiff there.

3. **Hood strap inserts are 0.5 mm from the ball surface (measured).** The four inserts start at hood radius + 0.5 in a 4.5 mm shell, right where the balls run. Heat-setting will bulge or break through the surface.
   Fix: put 1.5 mm bosses on the back of the hood under the inserts and thin the strap to 2.5 mm there. The outer size stays the same, so the camera clash gets no worse.

4. **Printed fits are untested, and the TPU rollers have none (measured; effect is judgment).** Roller bores are exactly 5.0 mm on a 5 mm hex, not `HEX_BORE` 5.2. They are 99 mm long with 1.6 mm of wall at the hex corners, so they will be very hard to push on and may tear or twist. The 8.0 gate journal in an 8.3 hole, the 6.0 sleeve in a 6.4 slot and the 9.10 bearing seats will also print tight.
   Fix: print one coupon (bearing seat, journal hole, slot, insert hole, 20 mm TPU hex bore) before any big part, then set the constants.

5. **The chains have no adjustment and little room (measured).** Centres are fixed, with no tensioner. Chain A runs 0.6 mm from the ramp motor and right plate and 0.8 mm from three motor screw heads. No master links are listed.
   Fix: move the chain A plane and its sprockets and collars out 1 mm (check that chain B still clears). Buy two #25 master links, and add one idler slot for chain A.

6. **Several screws are covered by later parts (measured).** Foot screw "1 right down" is under the ramp stub bracket, so the mechanism cannot leave the rails until the bracket is off. One ramp motor screw is behind chain A. The two "upper" channel screws are under the beam sensor clips. The servo ear screws face the left hub, so use a short L key.
   Fix: put a hex key hole through the bracket over the foot screw. The others are acceptable if written into the build sheet.

7. **No cable has a path (judgment).** Three motors, a servo and three sensor units have no clips or exits. The right beam sensor lead has to get past two chains, and the ramp motor's leads leave through the left plate next to the servo and colour sensor.
   Fix: add zip-tie holes along the top edge of both plates and route the right sensor lead over the lid.

8. **Easy mix-ups (measured geometry, judgment on risk).** Roller 2 looks like rollers 1 and 3 but its blades are turned 22.5 degrees to the hex. The "half a blade" setting can also be lost when the chain goes on (one tooth is 36 degrees); the tips overlap only 1.15 mm, so this matters little. There are three screw lengths: a long screw in a motor face (7 mm deep) can damage the gearbox.
   Fix: emboss "2" on roller 2, and bag screws by length and step.

## Assembly sequence

1. Heat-set inserts. Do the hood and strap first, on the bench. Press bearings in from the inner faces.
2. Screw the flywheel motors to their plates (M3x8). Do this now: the gears cover these heads later.
3. Right plate flat: ramp motor, then right channel half.
4. Load the roller and flywheel shafts (rollers, wheels, rings, spacer, collars). Join the hood halves with the strap.
5. Stand the shafts and stub shafts in the right plate, lay in the hood and gate flag, then lower the left plate with its channel half. Fit the servo.
6. Feet and rail nuts. Then 60T gears, stub collars, 30T pinions and motor plates.
7. Sprockets, collars, chains, then the ramp stub bracket.
8. Hood pins, band posts, bands, sensors, wiring, lid.

No step needs a part that is already blocked in. The hood is loose from step 5 to step 8. Tighten the inner collars through the open top before the lid goes on.

## Repair

| Job | Work |
|---|---|
| Flywheel motor | 8 screws (4 plate, 4 motor) |
| Flywheel wheel | 1 motor plate (4 screws), collars, slide the shaft out |
| Finger roller | chain and sprocket off, 2 collars, shaft slides out either side (path measured clear) |
| Ramp motor | as drawn: left plate off (about 9 screws), chain, bracket, 4 motor screws |

Printing: every part fits the H2D and lies flat. The longest are the side plates (about 6.3 h each) and the rollers (about 4.3 h each, tall TPU, so watch them).

**Verdict:** fixable

**Worst step:** step 5, landing four shafts, two stubs, the flag, the loose hood and the channel screws as the left plate closes. Until finding 1 is fixed, step 2 stops the build.

**Shopping list** (not in `parts.csv`):
- M3 socket head screws: 38 x 8 mm, 12 x 12 mm, 14 x 20 mm
- 44 M3 heat-set inserts (4 mm long), 12 M3 washers (9 mm OD), 8 M3 extrusion nuts
- 1 break-beam pair (Adafruit 2168), 1 REV Color Sensor V3
- 8 #64 rubber bands (plus spares), 2 #25 master links, a chain breaker if none is owned
- PETG and TPU filament; wood screws for the bench stands

Motors, servo, wheels, gears, sprockets, bearings, collars, shaft, chain and extrusion are in the inventory in the quantities this mechanism uses. The rest of the robot's use was not checked.

**Print time:** 45.8 h, 1158 g for 40 parts (PrusaSlicer, from `report.json`; rough).
