# CAD: ramp, gate and launcher

From the channel entrance to the hood exit (`model.py`). It stands on the robot's two rear cross rails; on a bench, on two 225 mm extrusions and four printed stands screwed to a board. Bought parts are now drawn from the makers' files (`../robot/measured.md`). 71 printed parts including two fit coupons: 1137 g, 43.9 h (PrusaSlicer, rough; PETG 1052 g, TPU 86 g).

**Holds 4 POLLEN or 2 NECTAR** (accepted), not the concept's 3 NECTAR.

Rails, ball path, flywheel position, exit angle and feet are unchanged.

**Wider than before:** right side at rollers 2 and 3, x = +100 (was +86), at (y 46, z 242) and (y 90, z 197); left side at rollers 1 to 3, x = -70 (was -62). Stub bracket x 84.4. Flywheel motors are still the widest (±185).

## Room the other mechanisms must leave

Two keep-outs in the model replace `layout.json`'s camera and intake core.

**Camera** (`keepout hood travel`, x ±58): the hood pushed fully out, plus 3 mm. In side view (y, z) nothing may be inside (-186, 286), (-200, 266), (-185, 241), (-172, 228). The layout's camera box (48 degrees, 63.5 x 25.4 x 35.6) must drop **8 mm to just miss, 12.5 mm for 3 mm clearance** (centre z 237.7, y -201.7 unchanged). The real C270 is not that box (unmeasured): check it against the keep-out. The NECTAR's flight (`keepout nectar flight`) passes over 60 mm from the layout camera.

**Intake** (`keepout nectar way in`): the old "18 mm core or less" only tested the channel entrance. 31 mm before it, the biggest NECTAR (95.3) passes 48.0 from the layout's axle (y 160, z 116.8): **0.3 mm to spare**, less than any shaft. So the NECTAR must squeeze:

| Core at the layout's axle | Squeeze on a 95.3 NECTAR | Or raise the axle, for no squeeze |
|---|---|---|
| bare 5 hex (5.8 across corners) | 2.6 mm | 4 mm |
| **13 mm (drawn; squeeze 6.35, assumed, as in the launcher)** | 6.35 mm | 9 mm |
| 18 mm | 8.7 mm | 12.5 mm |
| 35.6 mm (layout) | 17.5 mm | 25 mm |

Every NECTAR passes that point; the second then rests far up the channel (s = 82). A **third** rests under the axle (s = -13), 3.6 mm from it: with a 13 mm core it is squeezed 2.9 mm, the fingers bend about 60 mm and it trips the front beam. So eject it.

**Funnel rear walls** butt against the slanted front edges of the side plates and channel walls, with one 8 mm hole each at about 69 up, 89 forward of robot centre, 77 out, for the 4th-piece beam.

## Print first

`fit coupon PETG` (seat 9.1, gate journal 8.3, insert 4.0, screw 3.4 and counterbore, hood slot 6.4, hex 5.2) and `fit coupon TPU bore`. Correct the constants at the top of `model.py`, then print the rest.

## Assembly order

Screws by length: **M3x6** 1 (horn's centre screw, sold with it); **M3x8** 37 (everything not listed here); **M3x12** 16 (feet, band posts, sensor arms); **M3x20** 12 (motor plates, hood pins); **M3x25** 3 (stub bracket, tensioner). Bag by step: a long screw in a motor face can wreck the gearbox. 45 inserts, 13 washers 9 mm, 4 washers 7 mm (servo ears), 1 M3 nut, 8 extrusion nuts.

1. Set inserts. Press bearings into both side plates and the stub bracket from the inner face. Join the hood halves with the strap.
2. All three motors: shaft into the socket, **tighten the motor's M3 set screw** (it ends up hidden in a plate bore). Stubs 35 mm (flywheel), 30 mm (ramp). Flywheel motors onto their plates (M3x8, 4 of 6 holes).
3. **Zip ties first:** thread the two gate-beam ties and the colour sensor's tie through the side plates, lying in the grooves on the inner faces. The channel halves cover them.
4. Right plate flat: ramp motor on its inner face, tensioner nut behind the slot, right channel half.
5. Roller shafts (cut 155, 170, 170): finger discs in slots 3-4 (roller 1), 1-2-5-6 (roller 2), 0-3-4-7 (roller 3), from the left, spacers in the rest, a 6 mm end spacer each end. Flywheel shaft (156): wheel spacer; wheels with the **counterbored face against it**; inertia rings, boss into the wheel; collars into the ring recesses, 108 over their outer faces, set screws tight.
6. Left plate: left channel half; colour sensor from outside, cable end up, M3x8 in the lower ear, then pull its tie; servo from outside, 4 x M3x8 with washers; centre the servo in software; horn on the spline (M3x6); flag on the horn (2 x M3x8, hides the centre screw).
7. Stand shafts and hood in the right plate and close with the left.
8. Feet and rail nuts. 30T gears on the flywheel shaft, 60T on the stubs, bosses against the plates, then the motor plates (M3x20).
9. Right side: motor sprocket, then stub bracket (M3x25). Roller 1: sprocket. Roller 2: two sprockets. Roller 3: 15 mm spacer, sprocket. Right collars. Push each stack against the plate, then set the **left collars** against the left plate with 0.3 mm float. Chain A (inner), chain B (outer), one master link each; tensioner (M3x25).
10. Hood pins, band posts, bands. Gate beam sensors: slide into line with the slotted hole, pull the tie. Then the sensor arms (**after** the tray and colour screws, which they cover), full sensors tied in their slots, leads, lid.

**Hidden later:** motor set screws, horn centre screw, ramp motor screws (behind bracket and chain), colour and front tray screws (behind the arms; L key). Flywheel collar set screws stay reachable with a 1.5 key in the 5 mm gap between ring and plate.

Leads: tie holes in both plates. The right gate sensor's lead goes through the 5 mm hole in the right plate and out of the big hexagon in the left. The ramp motor's lead leaves there, and the motor backs out that way once sprocket and bracket are off.

## Drive and fits

- Flywheel 3:1, 60T to 30T at 33.75: 4140 rpm free (2370 needed). Teeth 11 wide, at least 9 in mesh with the float.
- Ramp 4:1 and 5:1, 10T to 10T: 317 rpm. Chain planes x 69.5 (A, 72 links) and 84.5 (B, 30 links).
- Every shaft: two bearings. Flywheel held by its collars on the bearing flanges; rollers by a collar outside each plate (or collar on sprockets); stubs by the motors' set screws.
- Bearing seats 9.1 step down to 6.5, so gear, sprocket and collar faces bear on the plate.
- Colour sensor window 0.2 behind the channel face, 36 up the ramp, 15 above the floor. Horn slot in the left hood half: x -48.5 to -43.5 and a 45 degree roof; no ball reaches it.
- Hood: 109.75 radius, slides 24.5. POLLEN squeezed 2.5 to 10, NECTAR about 6 if the bands allow.

## For the programmer

Stop the ramp motor when the gate beam sees a ball leave, close the gate, restart. Cap ramp power at about half. Full = front beam blocked (4th POLLEN or 3rd NECTAR): stop the intake, don't reverse it.

## To measure or choose

Chain width (7.8 x 5.8 assumed). Colour sensor: how far its plug and wires stick out of its end (slot allows 8.6 mm). Break-beam pair (10 x 20 x 8 assumed; ties and slots forgive a few mm). Balls, bands. Zip ties are 2.5 mm. Hex shaft is stainless SUS303.

## Worries

- The NECTAR squeeze under the intake, above: test it, or raise the intake axle.
- Band force: start with one thin band per pin; test with a scale on the hood.
- Smallest POLLEN still has about 8 mm below the gate with no finger on it.
- A big NECTAR bends the fingers about 36 mm; drag and TPU fatigue untested. A sliding hood can cock or stick.
- The colour sensor has one screw and one tie. Soft stainless shafts, now longer on the right (38 mm past the plate on rollers 2 and 3): check they stay straight.
- Carry the robot by the frame, never by the lid or a motor.

## Review findings

A = assembly, M = mechanism, S = structures, R = `measured.md` row.

| Finding | Done | Still open |
|---|---|---|
| A1, A2, A3, S2, A7, M2, M4, S1, S5 | Fixed earlier, still so (motor holes, ramp motor exit now 39.5, strap inserts, cable path, roller 1, software gate, feet, lid) | plate stiffness, wiring, gate timing, pull test |
| A4, A5, A6, A8 | Coupons; tensioner; covered screws listed above; discs alike | print coupons; L key |
| M1, M3, M5, M6 | 42 mm fingers; 4th-ball beam; limit 2 accepted; three band anchors, camera keep-out | 8 mm short stretch; funnel holes; band test |
| S3, S4 | Flag bolted to the horn; power cap | stainless, strength unknown |
| "insert lid a" in air | Its lid tabs never touched the lid and were silently dropped. Screws moved to s 134 and 52; `fuse` now fails on a dropped piece | none |
| R1 gears 15 long | x 62 to 77; flywheel shaft +/-78; no stub collar; thrust boss removed | 2 mm float |
| R2 sprockets 15 long | Planes, spacer, collars, bracket, tensioner shoe to suit | wider, above |
| R3 collar 13 x 8 | Coned recess in the ring; rollers' collars outside | none |
| R4, R5 servo ears, colour sensor | Four inserts; sensor through the plate, window inward | plug size; one screw and a tie |
| R6 horn | REV-41-1828 uncut, hood slotted | set centre in software |
| Wheel hub off centre; flange 13 x 2; spline; socket, set screw, cap | All drawn; ring has a 9 mm boss to the hub | set screw angle |
| Beam sensor size unknown | Ties, 6 x 10 holes, slots; clips removed | measure the pair |
