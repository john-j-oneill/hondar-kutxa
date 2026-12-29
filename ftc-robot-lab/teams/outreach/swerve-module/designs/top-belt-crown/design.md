# top-belt-crown: swerve module

An upright motor at the module's inner corner drives a 200 mm belt across the top, a hex shaft down the steering axis, a spur pair, a short side shaft and a pinion on a crown gear printed on the wheel's face. A servo, shaft down, turns a gear on the pod's neck, and an AS5600 reads a second gear the same size as that one. The pod hangs from one 6003 in a middle deck; everything goes together with M3 and plain tools.

All sizes in mm. Figures from `figures.json` are **computed**; other numbers are marked. `design.json` and `sketch.svg` come from one script.

## Drive path

| Step | Ratio | Held by | Loads taken by |
|---|---|---|---|
| Motor (one 5.23 cartridge), 5 hex stub in its socket, 40T pulley | 5.23 | Motor face, 2 x M3x8, slotted top deck | Gearbox bearings take belt pull |
| 200 GT2 belt, centres 60, to 40T pulley | 1:1 | Motor slides in its slots: 2 mm in, 0.6 mm out | |
| Central hex shaft, 84 long, on the steering axis | | 608 in the top deck (under the pulley), 608 in the pod's fork | Belt pull: top 608 |
| Spur 20T on it to 18T on the side shaft (module 1.23) | 0.9 | Side shaft 23.4 off axis, 40 long, between two 608s (fork below, lid above) | Both 608s |
| 12T pinion to 24T crown (module 1.5, face 6) | 2 | Pinion rests on a fork shelf; crown is part of the wheel | Crown's end thrust: wheel, sleeve, fork cheek |
| Wheel 62 x 25 on two 608s on a fixed 5 hex axle, 40 long | | Fork cheeks, one M3x8 set screw | Robot weight: two 608s, axle, cheeks |

Total 9.42:1, 1.66 m/s on tiles. The reduction after the steering axis is 1.8, so steering also turns the wheel 0.56 turn per turn: code adds that back on the motor. A full push puts about 0.6 Nm on the pod, which the steering must hold.

## Steering and sensing

- MG995 (body at 45 degrees beside the belt), horn let into a 27T gear, to the 22T pod gear, module 1.5. Ratio 1.23, so 90 degrees takes 0.31 s at 62 rpm with drive idle (0.37 s at 50, 0.26 s at 77) and 0.47 s cruising.
- Neck, pod gear and 6003 seat are one print. Three M3x20 clamp the 6003's inner ring between neck and lid; flats on the neck carry torque. The lid sits on two posts with tongues and two M3x18 on the fork.
- Weight goes floor, wheel, axle, fork, lid, 6003 inner ring, lip in the middle deck. The 6003 can drop 1 mm when lifted and is stopped by the pod gear.
- Sensor gear: 22T, on its own 608, magnet on top, AS5600 board on a bridge above (gap 1.5). Two lugs on the bridge stop it lifting. One reading per wheel angle.
- Design play 0.69 degrees (servo's own play not included: assumed 1.5, so 1.8 at the wheel). Reading error 1.38. Pointing error 2.65.

## Main sizes

Square 100.0; axis 35.75 from both outer edges; wheel sweep radius 33.4, pod reach 35.75. Height 151.5 (S8 "about 150"). Lowest non-wheel point 10.0 (motor plugs; the crown, part of the wheel, also reaches 10.0). Levels: fork 63 to 71, spurs 72 to 79, lid 80 to 89, middle deck 90 to 100, steering gears 101 to 108, top deck 125 to 132, belt 134 to 140.

16 printed parts (about 228 g, **assumed** fill; about 4 h at 12 mm3/s), 74 bought pieces counting screws and inserts, 99 steps.

**Bought:** HD Hex with one cartridge, MG995-360, AS5600, 6 x 2.5 magnet, 7 x 608, 1 x 6003, 200 belt, 2 x REV 90 mm hex shaft (cut to 84; 40 + 40), cut REV cable, 26 inserts, 4 washers. The 25 mm motor stub comes from the motor kit's shaft. **Screws:** M3x6 x4, x8 x13, x10 x6 (frame), x18 x2, x20 x3.

## Assembly

Blind joints: insert plus threadlocker. The full list is `steps` in `design.json`.

1. Cut shafts, set inserts, solder the sensor cable, glue the magnet, fit the tread.
2. Wheel: two 608s, then the sleeve from the crown side. Fork: two 608s from above.
3. Lift the wheel into the fork, push the axle in from the crown side, tighten its set screw.
4. Slide the pinion in along the shelf into the crown teeth. Set the side spur, drop the side shaft through it into the pinion, set the central spur.
5. Press the upper 608 into the lid, lower the lid on, two screws.
6. Middle deck: sensor 608 and sensor gear; 6003 from below. Neck down through the 6003 into the lid, three screws.
7. Sensor board to bridge, bridge to posts.
8. Top deck on the bench: horn and gear on the servo, servo, top 608, motor.
9. Central shaft down into the central spur; lower the top deck (servo gear meshes), four screws.
10. Loop the belt over both pulleys and push them on, set screws, slide the motor out, tighten.

Insertion paths for the wheel, axle, pinion, side spur, lid and top deck were swept by script against the parts already in place: no overlap.

**Print:** wheel crown up; fork deck top down (shelf is a bridge); neck gear down; lid top down with a little open support under its 1 mm centre step; middle deck flat; top deck and bridge top down; pinion and pulleys hub up; side spur needs open support under its teeth. No pauses. Chamfer the small overhangs (wall bosses, axle pad, wall groove).

## Frame joint

The frame wraps the two inner faces (x = 100, y = 100). A frame tongue 2 deep sits in a groove in each module wall (z 103 to 107), and 3 x M3x10 per face, driven from the frame side, go into inserts at z 95 (two) and z 115 (one). The module comes off with 6 screws and three plugs. The frame is not designed.

## Knocks (computed by hand formulae; strengths assumed)

- **2,000 N at the corner:** the middle deck and walls are flush with both outer edges, so they take it, 2.3 mm before the wheel. About 550 mm2 of deck beside the 6003: under 4 MPa, bearing on the frame.
- **660 N up through the wheel:** 608s 384 and 276 N (static rating 1,370, sourced). Axle 1.5 Nm, 115 MPa against 205 assumed minimum yield (230 at a 1,320 N peak: may bend). Lid bears straight on the 6003's inner ring (rating 3,250, sourced). Deck lip shear 6 MPa.
- **Frame:** 42 Nm about one face with a 20 mm screw couple is 1,060 N on each lower insert if one face takes it all, 530 if both share (second-hand pull-out 1,170).
- **Gear teeth:** crown 21 MPa at motor stall, spur 15. Steering teeth 44 MPa in a 2.5 Nm snag (about PETG's strength) and break at the 8 Nm high case; that snag also back-drives the servo at 3.1 Nm, over its stall.
- **Current:** a wheel slipping at friction 0.9 needs about 7 A per motor, 28 A for four, against a 20 A fuse: limit current in code.

## Unproven, worst first

1. **Printed crown and pinion**, 10 to 20 mm above the floor at the bottom of the turn, carrying grit up to the mesh. Test: print the pair with the axle 0.3 off each way, run at 1 Nm with tile dust for 2 h.
2. **One 6003 holds the whole pod's tilt.** A 30 N side force is about 2.8 Nm on it. Tilt shifts no sensor part but may wobble the wheel and load the gears. Test: print neck, lid, fork and deck; pull sideways at the floor and measure.
3. **Steering gears and servo in a snag** (above). Test: clamp the servo, twist the pod with a spring scale until something gives.
4. **Servo speed, play and creep** (62 rpm and 1.5 degrees assumed; D13 needs about 9 rpm creep). Test: MG995 on the Servo Hub, logged with the AS5600.
5. **Thin printed walls:** 1.1 at the hex journals in 608s, 0.8 to 1.0 beside the neck screws. Test: coupons, torqued to 0.5 Nm and clamped.
6. **Guessed sizes:** servo ears, horn and height; AS5600 holes. Measure before CAD.

## Left open

- Floor clearance has no margin for tread squash (S6).
- The belt and top gears are open to fingers; no guard.
- Zip-tie points and wire openings (A6) and print coupons are not drawn.
- The pulley and axle set screws run past the far end of their inserts (J6).
