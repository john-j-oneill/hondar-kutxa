# tip-the-hive: module interfaces (as drawn)

mm; X right, Y forward, Z up. Shapes and fits are in each module's `cad.md`; this file holds what they share. **M** measured from CAD, **S** sourced, **A** assumed. Open changes are in `joining.md`.

## 1. Modules

| Module (poses) | Owns | Space (M) |
|---|---|---|
| **intake**, `../cad` (stage 4, plus `launching`) | Channel walls, side plates, braces, rollers, belt, plate, gate and servo, intake motor, gears, round belt, motor guard. Feet and coupons dropped | X -168..191, Y -175..232, Z 1..244 |
| **launcher** (`idle`, `ball at wheel`, `ball mid hood`, `ball at exit`) | Towers, hood, tie bar, motor, shaft, spacers, wheel, 608, disc, guard, its wall screws | From gate exit to hood exit: X -149..73, above the walls |
| **drive** (`rest`) | Rails, front blocks, four wheels, shafts, bearings, collars, beams, battery and strap, hub and tray, switch, signs, cables and ties | X -195..195, Y -214..140, Z 0..212 |

Each owns the screws and inserts of its own joints. Cuts in intake parts are made by the module that needs them; there are no ADDS and nothing for the intake's owner to redraw.

## 2. Joints

Load path: flywheel, towers, channel walls, braces, side plates, rails and front blocks, wheels. All M3, on both sides of each joint in CAD (M).

| Joint | Parts | Screws | Centres | Insert |
|---|---|---|---|---|
| L1 | towers to rear channel walls | 3 x8 a side | (Y,Z) (-12,150), (-12,176), (-28,184); X +/-52.5 | wall |
| D1 | rails to rear side plates, from inside | 2 x12 a side | (-52,33), (-38,33); X +/-157.6 | plate (old foot inserts) |
| D2 | front blocks to front side plates, from inside | 2 x12 a side | (113,33), (127,33) | plate (old foot inserts) |
| D3 | rear side plates to rails, from outside | 2 x12 a side | (-160,80), (-105,80) | rail |
| D4 | hub tray to left plates, from inside | 3 x12 | (-62,140), (-40,88), (70,90); X -157.6 | plate |
| D5 | signs to side plates | 2 x8 a side | (-55,100), (60,92); X +/-167.6 | plate |
| D6 | switch bracket to left rear plate | 2 x8 | (-168,128), (-150,128); X -167.6 | plate |

Front omni shafts run in one bearing in the block and one in a 9.2 bore cut in each front side plate at (Y 95, Z 45).

## 3. Shared positions

- **Flywheel:** axis (Y -40, Z 277), hood radius 106 (slots 103.5 to 108.5), 162 to 234 deg, exit 72 deg. Squeeze 13.9 on a 74.9 ball, 6.3 on 67.3. Belt ends at s 282, wheel grips from s 267, hood starts near s 295; no lip.
- **Flywheel motor:** REV-41-1600, no cartridge, left, face at X -58.5, body to -148.5; 135 shaft, no coupler. Right bearing is a 608, not a REV-41-1326.
- **Towers:** \|X\| 52.5..58.5, inboard of the round belt (X 64+). The left one is notched for the gate finger and relieved for the servo.
- **Drive:** rear axle (Y -165), front (Y 95), both Z 45; 90 wheels; rear motors 4:1 + 5:1, face at \|X\| 150, inner ends at 40.
- **Battery:** on the two cross beams (no deck), Y -158..-44.5, Z 70..93; slides out rearward. Beams are trapped between the rails, not screwed.
- **Hub:** upright inside the left plate, X -151.6..-122, Y -46..97, Z 107..210, held to its tray by two ties. Port faces are unknown (A).
- **Switch:** left rear, outside, X -194..-169, Y -212..-161, Z 140..165 (size A).
- **Signs:** one printed part a side, 2 screws. Red fitted; blue spare set not modelled.

## 4. Cables

Lengths are along a route tried against the CAD (M); add slack. Supplied lead lengths are unknown except the battery's.

| From, to | Route | mm |
|---|---|---|
| Left drive motor, port 0 | under the rear beam, out behind it, up the left side to the hub's rear end | 260 |
| Right drive motor, port 1 | same, from the right | 330 |
| Intake motor, port 2 | out of the guard rearward, tie hole (-128,100) through the right plate, under the rear beam, left | 520 |
| Flywheel motor, port 3 | two ties on the left tower, down behind the hub | 210 |
| Gate servo, servo port 0 | down inside the left wall to the hub's bottom | 110 |
| Battery to switch | rear of battery, left above the motor, round behind the plate | 255 (lead 150, S) |
| Switch to hub | up over the rear plate's edge, forward | 200 |

Keep clear of wheels, round belt, finger and tensioner.

## 5. Assembly

1. **Intake:** its `cad.md` steps 1 to 8, without feet. Bench-test.
2. **Launcher on the bench:** its `cad.md` steps 1 to 6.
3. **Hub** tied to its tray, tray in (D4). This must come **before** the launcher: the flywheel motor is over it.
4. **Launcher** straight down onto the walls (L1). The gate can stay fitted.
5. **Rails** with motors, shafts, bearings and both beams, as one unit, up from below (D1, D3). Then front blocks and omnis (D2).
6. Switch, signs, rear wheels, battery, cables.

D3's rear screw and the motor screws are behind the rear wheels: wheels go on last.

**Afterwards:** battery out the back; switch at left rear; launcher lifts off with 6 screws; finger and servo screws stay reachable. **Belt or wall change:** launcher off, right omni off (it covers two brace screws), then the right side plates come off with rail, block and sign still on them, and `cad.md`'s wall procedure follows.

## 6. Budgets

| Module | Printed g | Print h | Screws + grubs (inserts) | 2 h practices (A) |
|---|---|---|---|---|
| intake | 1335 | 48 | 58 + 3 (65) | 3 |
| launcher | 221 | 8 | 14 + 1 (13) | 1 |
| drive | 379 | 15 | 25 + 6 (13) | 2.5 |
| **Total** | **1935** | **71** | **97 + 10 (91)** | **6.5** |

- Robot 5.45 kg (part estimate), centre of mass (-0.4, -48, 117), lifts at 1.0 g back and 1.2 g front. Size 15.4 x 17.6 x 12.8 in.
- Brief: 4 to 5 practices wanted; 6.5 estimated, so two groups at once.
- Motors and servo $232.50 against $350. `figures.json`'s parts total leaves out unpriced shafts, omnis and bushes. Filament about $99 of $100 if bought as three PETG spools and one TPU.

## 7. Left over from stage 4

Path to a drive base, omni and motor holes, the intake lead and the wheel 3 mm closer are all drawn. Ball grip, FLOWER, NECTAR, belt and fits are for testing. Carry the robot by the channel walls, never the flap rod: say so in the build instructions.
