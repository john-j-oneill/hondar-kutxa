# tip-the-hive: module interfaces (as drawn)

mm; X right, Y forward, Z up. Shapes and fits are in each module's `cad.md`; this file holds what they share. **M** measured from CAD, **S** sourced, **A** assumed. Open changes are in `joining.md`.

## 1. Modules

| Module (poses) | Owns | Space (M) |
|---|---|---|
| **intake**, `../cad` (stage 4, plus `launching`) | Walls, side plates, braces, rollers, belt, plate, gate and servo, intake motor, gears, round belt, motor guard. Feet and coupons dropped | X -169..203, Y -175..238, Z 1..244 |
| **launcher** (`idle`, `ball at wheel`, `ball mid hood`, `ball at exit`) | Towers, hood, tie bar, motor, shaft, spacers, wheel, 608, disc, guard | X -147..73, Y -160..8, Z 141..325 |
| **drive** (`rest`) | Rails, front blocks, wheels, shafts, bushes, collars, beams, tail bar, battery and strap, hub and tray, switch, signs, cable ties | X -195..195, Y -200..140, Z 0..212 |

Each owns the screws and inserts of its joints and makes its own cuts in intake parts.

## 2. Joints

Load path: flywheel, towers, walls, braces, side plates, rails and front blocks, wheels. All M3 (M).

| Joint | Parts | Screws | Centres (Y,Z) | Insert |
|---|---|---|---|---|
| L1 | towers to rear walls, from outside | 2 x8 a side | (-12,150), (-28,184); X +/-52.5 | wall |
| D1 | rails to rear plates, from inside | 2 x12 a side | (-52,33), (-38,33) | plate (foot inserts) |
| D2 | front blocks to front plates, from inside | 2 x12 a side | (113,33), (127,33) | plate (foot inserts) |
| D3 | rear plates to rails, from outside | 2 x12 a side | (-160,80), (-105,80) | rail |
| D4 | hub tray to left plates, from inside | 3 x12 | (-62,140), (-40,88), (70,90) | plate |
| D5 | signs to side plates | 2 x8 a side | (-55,100), (60,92) | plate |

No screws: switch snapped into the left rear plate; beams and tail bar slotted into the rails.

## 3. Shared positions

- **Flywheel:** axis (Y -40, Z 277), hood radius 106 (slots 103.5..108.5), 162 to 234 deg, exit 72 deg. Squeeze 13.9 on a 74.9 ball, 6.3 on 67.3.
- **Flywheel motor:** no cartridge, left, face X -56.5, back -146.5; shaft cut to 129.
- **Towers:** \|X\| 52.5..58.5, inboard of the round belt (X 64+). Left one cleared for gate finger and servo.
- **Drive:** rear axle Y -155, front Y 95, both Z 45; 90 wheels; rear motors 4:1 + 5:1, face \|X\| 150, inner end 40.
- **Front omnis:** bush in the block, bush in the front plate (9.2 bore, 13.2 x 2 recess outside).
- **Rear plates:** radius 3.4 notch each at (-147, 58.9) for the upper motor screw's key.
- **Beams:** Z 60..70; rear Y -130..-114, front -60..-48. Tail bar Y -179..-176, Z 30..38.
- **Battery:** X +/-45.25, Y -158..-44.5, Z 70..93; lift 6, slide out rearward.
- **Hub:** inside the left plate, X -151.6..-122, Y -46..97, Z 107..210; on tray ledges between end stops, two ties. Port faces A.
- **Switch:** centre (Y -130, Z 135) (S shape). Rocker to X -169.1, 1.5 proud; terminals in to X -131.

## 4. Cables

Route lengths tried against the CAD (M); add slack. Lead lengths unknown except the battery's.

| From, to | Route | mm |
|---|---|---|
| Left drive motor, port 0 | under the rear beam, forward of it, up to the hub's rear end | 250 |
| Right drive motor, port 1 | same, under the beam leftward | 330 |
| Intake motor, port 2 | out of the guard rearward, behind the right rear plate (Y -175) above the wheel, over right motor and rear beam, left | 540 |
| Flywheel motor, port 3 | two ties on the left tower, down behind the hub | 220 |
| Gate servo, servo port 0 | down inside the left wall to the hub's bottom | 135 |
| Battery to switch | rear of battery, left above the motor, to the terminals | 120 (lead 150, S) |
| Switch to hub | inside the left plate, up to the XT30 | 110 |

No lead goes through a plate. Keep clear of wheels, round belt, finger, tensioner.

## 5. Assembly

1. **Intake:** its `cad.md` steps 1 to 8, without feet. Bench-test.
2. **Launcher on the bench:** its `cad.md` steps 1 to 7.
3. **Hub** tied to its tray, tray in (D4). **Before** the launcher.
4. **Launcher** straight down onto the walls (L1). Left screws: short L key.
5. **Rails** with rear collars, motors, shafts, bushes, beams and tail bar as one unit, up from below (D1, D3). Then front blocks, shafts and omnis (D2).
6. Switch, signs, rear wheels, battery, cables.

Rear wheels go on last: they cover the rear D3 screws and motor screws.

**Afterwards:** battery out the back; switch at left rear; launcher lifts off with 4 screws. **Belt or wall change:** launcher off, right omni off (it covers two brace screws), then the right side plates come off with rail, block and sign on them, and the intake's wall procedure follows.

## 6. Budgets

| Module | Printed g | Print h | Screws + grubs (inserts) | 2 h practices (A) |
|---|---|---|---|---|
| intake | 1333 | 47 | 56 + 3 (57) | 3 |
| launcher | 272 | 10 | 14 + 1 (10) | 1 |
| drive (no blue signs, coupon) | 400 | 15 | 23 + 8 (11) | 2.5 |
| **Total** | **2005** | **72** | **93 + 12 (78)** | **6.5** |

- Robot 5.51 kg (estimate), centre of mass (0.5, -46, 117), lifts at 0.93 g back and 1.2 g front. Size 15.7 x 17.2 x 12.8 in.
- Brief: 4 to 5 practices; 6.5 estimated, so two groups at once.
- Motors and servo $232.50 against $350; filament about $43 by weight. Blue signs add 65 g.

## 7. Left over from stage 4

Drive base, omni and motor holes, intake lead and wheel 3 mm closer are drawn. Ball grip, FLOWER, NECTAR, belt and fits are for testing. Carry by the channel walls, never the flap rod: build instructions.
