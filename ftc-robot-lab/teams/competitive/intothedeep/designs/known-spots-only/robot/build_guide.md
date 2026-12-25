# known-spots-only: build guide

**This robot has not been built or tested.** Sizes and fits come from CAD. Many are assumed.

**Time: 6 build sessions of 3 hours with three people** (about 45 person-hours, an estimate). The brief sets no length, so 3 hours is our assumption. Plan a 7th for test failures and fixes. Printing (38 h) happens between sessions. Software and driver practice are extra.

Folders are relative to this one (`robot/`). People are A, B and C. **Eye protection whenever anyone cuts, drills, files, tests CLIPS or powers a mechanism.**

## 1. Measure and order first

### Measure before printing or cutting

| Measure | Where the number goes |
|---|---|
| Print `../cad/fit-coupon.stl`. Try shaft, bearing, M3 and M4 screws, inserts | hole sizes in the `model.py` files; then re-export |
| **A real UltraPlanetary output: is there a set screw?** If not, stop: the wheel stubs need another stop | `drive/cad/model.py` |
| Wheel web and hex adapter holes; motor can across flats; hub holes; battery and lead corner; switch cutout; M3 nut in the extrusion slot | `drive/cad/model.py` |
| Slide cube inside and rear holes; carriage and channel holes and thread depth; HD Hex face holes; 45T width and diameter (15, 35.3 assumed); idler shape; servo ears; M4 insert | `lift/cad/model.py` |
| Servo horns and case; chain width (8 assumed); touch sensor travel | `../cad/model.py` |
| **CLIP snap force F** (spring scale, 1.05 in pipe, 10 CLIPS, keep the highest) | 20 N or less: carry on. 20 to 30 N: the front wheels lift at about 21 N, so bolt on the front ballast and test again. Over 25 N, also plan the arm on a spare HD Hex. Over 30 N: stop, the robot tips instead of seating the CLIP |
| **Field: barrier outer face to LOW RUNG centre** (9 mm assumed). Before cutting the hooks | `BARRIER_OUT` in the lift, `BARRIER_Y` in the drive |
| Field: wall height, CHAMBER pipe, BASKET position, if you can | `software.md` |

### Shopping list (beyond what you own)

Prices are from `../../../prices.csv`; several are search results, so check them.

| Buy | Price-row part number | Qty of row | USD |
|---|---|---|---|
| Control Hub | REV-31-1595 | 1 | 375.00 |
| 240 mm Viper slide kit | 3210-0004-0004 | 2 | 439.98 |
| Pulley hub | 1309-0016-2005 | 2 | 15.98 |
| 75 mm mecanum set with adapters | REV-45-1655 | 1 | 160.00 |
| Main switch and cable | REV-31-1387 | 1 | 13.00 |
| Touch sensor | REV-31-1425 | 2 | 17.50 |
| Claw servo horn | REV-41-1820 | 1 | 7.75 |
| Servo horn V2 (wrist, latch) | REV-41-1828 | 2 | 15.50 |
| 1/8 in 6061 plate, 12 x 12 in | SpeedyMetals-2406 | 2 | 29.22 |
| Neoprene 0.8 mm (2 sheets); contact cement | BULK-RS-NHS40-218; 00107 | 1 each | 19.37 |
| Sign sheet; red and blue vinyl; 2 in numbers | 56EC59; ORACAL651-RED, ORA-651-GENT-12; 847008 | 1 each | 16.14 |
| Hook-and-loop roll (battery strap); zip ties | 90340; 46-104 | 1 each | 9.33 |
| M3 socket: x6 (2 packs), x8 (12), x10 (4), x12 | 2800-0003-0006, -0008, -0010, -0012 | 19 | 59.11 |
| M3 socket: x14, x16, x20, x30 | M07000.030.0014, M51050.030.0016, UST179692, M51050.030.0030 | 1 each | 16.51 |
| M3 button: x6, x8, x10, x12 | M07150.030.0006, M51030.030.0008, M07150.030.0010, M51030.030.0012 | 1 each | 15.59 |
| M3 flat x6, x8; M3 x 6 set screw | M07400.030.0006, -0008; 380968 | 1 each | 7.23 |
| M4 x 5; M4 x 12 (2); M4 nut | 2800-0004-0005, -0012; 2811-0004-0007 | 4 | 12.56 |
| M3 nut (2 packs); washer; 9 mm washer (check size) | REV-41-1126-PK100; M38250.030.0001; M38210.030.0001 | 4 | 16.98 |
| Inserts: M3 short; M4 6 long; M4 8 long | RX-M3Sx4.0; NO-PART-NUMBER-M4x6-INSERT, -M4x8.1-INSERT | 1 each | 30.97 |
| Servo extensions 36 in, 4-pack | REV-11-1130-PK4 | 2 | 25.00 |
| Motor cable 100 cm, 4-pack; 2-pin joiners, 4-pack | REV-31-1526-PK4; REV-31-1429-PK4 | 1 each | 18.50 |
| Sensor cable 100 cm, 4-pack; 4-pin joiners, 4-pack | REV-31-1409-PK4; REV-31-1388-PK4 | 1 each | 17.50 |
| #25 master links; chain tool | REV-41-1366-PK5; REV-41-1442 | 1 each | 43.50 |
| Thread locker 242 | 2922-0001-0001 | 1 | 7.99 |
| **Parts** | | | **1390.21** |
| Filament: PETG 993 g, TPU 31 g (cost of grams used) | FILAMENT-PETG, FILAMENT-TPU | | 24.13 |

- Only if you have none: Driver Hub (REV-31-1596, 275.00) and two gamepads (REV-31-2983, 26.00 each).
- Optional: wire (am-2839, 13.00), spare fuse holder (40A12018, 4.64), ballast bar (hf.25x1.5, 8.61).
- **Owned:** motors, gearbox cartridges (4:1 and 5:1 for six 18.9:1 motors, from spare kits too), Core Hex, 3 servos, Expansion Hub, battery, extrusion, 5 mm hex shaft, bearings, collars, 45T gears, 10T and 40T sprockets, #25 chain.
- **Arm leads, about 1.65 m each (estimate). Lay a string along the route before ordering.** Motor power: 2 x REV-31-1526 and 2 joiners 31-1429. Encoder, and touch sensor: each 2 x REV-31-1409 and 2 joiners 31-1388. Claw and wrist servos: 2 x 36 in each. The second servo pack covers the latch servo and spares.
- Check the drawers for hub-to-hub power and data leads and motor and sensor leads.
- Tools: M3 tap, 2.5 and 3.4 drills, saw, jigsaw or mill, files, soldering iron for inserts, 2, 2.5 and 3 mm keys (short and long), small spanners, spring scale, 20 kg of weight, a phone level.

## 2. Printing

Files are in `cad/print/`, named `arm-`, `lift-` or `drive-` plus the part. PETG, except the stub noses and bumpers (TPU). Times are from PrusaSlicer, not Bambu's slicer. Check the preview for supports and orientation. Label every L and R part as it comes off.

| Batch (ready before) | Files | Walls / infill | About |
|---|---|---|---|
| 0 Test (now) | `../cad/fit-coupon.stl` | as parts | short |
| 1 (session 1) | drive: 4 motor plates, 4 motor ties | 5 / 50% | 314 g, 10.7 h with the spacers |
| 1 (session 1) | drive: 4 wheel spacers | 4 / 30% | in the line above |
| 2 (session 2) | drive: 2 decks (4/40%), battery tray (3/25%), switch wall (4/30%), 4 sign posts (4/30%) | as shown | 222 g, 8.6 h with the line below |
| 2 (session 2) | drive: 2 stub carriers (5/50%), 2 stub noses (TPU 4/30%), 2 rear bumpers (TPU 4/40%) | as shown | |
| 3 Claw test (session 2) | arm: claw base (5/40%), 2 jaws (5/40%), 2 jaw lips (5/60%), wrist bracket (5/50%), servo frame (5/60%). Print spare jaws and lips | as shown | 160 g, 6.6 h |
| 4 (session 4) | lift: 2 bearing blocks, motor plate, outer plate (all 5/50%), latch bracket (5/40%), pin carrier (5/80%), sensor post (4/40%) | as shown | 202 g, 7.4 h |
| 5 (session 4) | arm: 2 cheeks (4/40%), arm hub (5/60%), chain tensioner (4/60%), 3 spacers (4/40%) | as shown | 128 g, 4.5 h |

**Inserts (hot iron; let cool before loading).** M3 short: jaws, claw base, wrist bracket, servo frame, arm hub, chain tensioner, left cheek's sensor shelf, outer plate bosses, latch bracket, pin carrier, sensor post, stub carriers, sign posts. M4 6 long: bearing blocks (8) and wrist pivot (wrist bracket, 1). M4 8 long: wrist stop (claw base, 1). Put one where each part has an insert hole.

## 3. Sessions

| Session | A | B | C | Done when |
|---|---|---|---|---|
| 1 Frame | cut extrusion and wheel stubs | drill and tap rails, stubs | start the cross plate and bulkhead | frame square, nuts loaded |
| 2 Drive, metal | motors to plates, wheels | cut side plates, latch tab | decks, tray, switch; **claw bench test 1** | rolling chassis |
| 3 Wire, lift bench | wire and test-drive | lift steps 24 to 28 | lift steps 29 to 31 | it drives; lift slides by hand |
| 4 Lift on | steps 32 to 33 | steps 34 to 38 | steps 39 to 40 | lift full travel by hand |
| 5 Arm | steps 41 to 51 | **cut hooks** (barrier measured) | hooks, tab, plate to carriages | arm swings by hand |
| 6 Finish | cables, first power | signs, label, size check | bench tests, 20 kg hang | inspection ready |

Practise driving from session 3. If the barrier is not measured by session 5, leave the hooks and do not cut them on a guess.

## 4. Steps

### Cutting and drilling

1. Cut from 15 mm extrusion (REV-41-1432): 2 rails 330; 3 cross members 296; top beam 352.8; arm 222; a short offcut spacer, drilled 3.4 (15 x 55 x 15, for the lift's right side).
2. Cut 2 stub extrusions 143 from REV-41-1431.
3. Cut 5 mm hex: cross shaft 336; 6 wheel stubs 36 (2 spare), each drilled and tapped M3 in one end; 2 lift stubs 31; latch pin 32, chamfered 1.2. Pivot shaft is a whole 75 mm shaft; drive shaft a whole 90 mm.
4. Drill each rail 3.4 for the cross screws. Under each hub's two outer holes drill 2.5 and tap M3, using the hub as the jig.
5. Cut the 7 plate parts from the 1:1 DXFs: `lift/cad/dxf/` (bulkhead, 2 side plates, 2 hooks, latch tab) and `../cad/cross-plate.dxf` (seen from behind). Clamp the plate; keep hands clear of the blade. File slot ends square and every edge smooth.
   - Check: each plate lies exactly on its drawing. **Leave the hooks until the barrier is measured.**

### Drive frame (load nuts first: the rails close the cross members' ends)

6. Load M3 nuts in **both rails**, outer slot, at Y -172, -130, -108, -81, -60, -40, -12, 8, 28, 55, 105, 126.
7. Load rail top slots at Y -72, 96, 114; left rail also -190.
8. Load the **rear** cross member: top 64 (left side also 110); bottom 60, 68; rear face 126, 138.5.
9. Load the **mid** cross member: **front 26, 78, 130 (both sides)**; top 64; bottom 60, 68.
10. Load the **front** cross member: top 100; bottom 60, 68.
11. Load each stub extrusion: top 60, 68 and two for the carrier; bottom 150, 160, 78, 120.
    - Numbers are positions in mm in the robot (Y along rails; X either side of centre on cross pieces). Check: count against steps 6 to 11 before closing.
12. Screw rails to cross members: 12 M3 x 20 socket. Check: diagonals equal, sits flat.
13. Screw a motor into each motor plate: 4 M3 x 10 button each, 16. Label gearbox "18.9 drive" and corner.
14. Screw the plates to the rails: 14 M3 x 10 button. Check: nothing below the plates' notches at the rear.
15. Slide a motor tie onto each motor's free end, before plugging it in.
16. Screw the ties' cross-member tabs from below: 12 M3 x 8 socket (2 each front tie, 4 each rear tie).
17. Push a wheel stub into each motor, set screw onto a flat. Thread locker (keep it off PETG). Tighten M3 x 6 set screw through the hole under the plate.
18. Slide on the spacer, then adapter and wheel: 4 M3 x 6 button join wheel to adapter. **Wheel 1656 goes front right and rear left; 1657 the other two.**
19. Fit a 9 mm washer and M3 x 8 button into each stub's end. Check: each wheel spins freely, no in-out play. Rollers make an X seen from above.
20. Screw on each deck: 3 M3 x 8 button and 1 M3 x 8 flat (flat first, before the hub).
21. Screw each hub down, motor ports forward: 4 M3 x 16 each. Control Hub right (USB right), Expansion Hub left.
22. Screw down the battery tray: 4 M3 x 6 flat, heads flush. Thread the strap. Check: the battery slides out to the right.
23. Screw on the switch wall (2 M3 x 8 button), fit the switch, rocker at the back. Stick "Main Power Switch" (66 x 27) above it.
23a. Feed each stub extrusion in from the front onto the plate shelves. Each side: 2 M3 x 8 button from below, and 2 M3 x 8 button down through the front tie's tabs.
23b. Put an M3 insert in each carrier. Screw on the nose (1 M3 x 8 socket). Screw the carrier to the extrusion (2 M3 x 10 socket), half spacing 180, tips at 214.
23c. Screw on each rear bumper: 2 M3 x 10 socket. Check: chassis sits on four wheels; noses level and solid.

### Lift, on the bench

24. **Load the top beam's nuts first.** Top slot X -136.4, -128.4, -108, 168.4, 176.4. Front -130, -78, -26, 26, 78, 130. Rear -154, -122, 37, 74. Count 15.
25. Screw the slide cubes to the beam from inside: 2 M3 x 8 a side.
26. Screw each bearing block into its cube's outer side: 4 M4 x 12 from behind.
27. Screw the outer motor plate to the left channel (2 M4 x 12 and nuts) and to the beam (1 M3 x 8 foot screw and nut).
28. Screw a pulley hub to each slide pulley (4 M4 x 12 each). Place bearings and gears. Feed the cross shaft in from the left. Tighten the pinch screws. Fingers clear of the gears.
29. Screw **both lift motors** to the inner plate first: 4 M3 x 8 each.
30. Put the stubs through their gears into the outer plate's blind seats. Fit the inner plate: 3 M3 x 8 into the bosses.
31. Screw on side plates (3 M4 x 12 and nuts a side to the channel; 1 M3 x 12 a side into the beam end) and bulkhead (6 M3 x 8). Grommet or deburr its three 34 mm holes.
    - Check: square, both carriages run full travel by hand, evenly.

### Lift onto drive

32. Screw the bulkhead to the mid cross member from underneath: 6 M3 x 8, short key.
33. Screw side plates to rails: left 3 M3 x 12; right 3 M3 x 30 through the offcut spacer, with 1 mm of washer (two thin ones) behind the spacer and under each head.
34. Screw on the sensor post (2 M3 x 10) and lift touch sensor (2 M3 x 8).
35. Screw on the latch bracket (2 M3 x 10) and latch servo (3 M3 x 8).
36. With the horn **off** the servo, fit the crank screw (M3 x 8) into it.
37. Centre the servo with power on the bench. Fit the horn and its centre screw (M3 x 8).
38. Fit the pin and carrier, then the grub screw (M3 x 8). Check: 11.3 mm travel, slides without catching.

### Arm, on the bench (only after claw test 1 passes)

39. Right cheek: fit drive bearing, Core Hex (2 M3 x 10) and tensioner (1 M3 x 10).
40. Sensor on the left cheek's shelf (2 M3 x 8). Check: it clicks within 1 mm of button travel.
41. Nuts into the arm extrusion. Arm hub on: 2 M3 x 8 top, 2 M3 x 6 side.
42. Wrist bracket on: 3 M3 x 10 (2 top, 1 bottom).
43. 40T sprocket to hub: 3 M3 x 16.
44. **Power and centre both servos before any horn.**
45. Wrist servo into its frame (4 M3 x 8). Frame onto bracket (4 M3 x 8). Wrist horn and centre screw (M3 x 6).
46. Claw base: servo (4 M3 x 6), claw horn (centre M3 x 6), driven jaw (2 M3 x 6), idle jaw with gears meshed with jaws closed (pivot M3 x 10).
47. Glue a 30 x 34 pad to each jaw (contact cement; ventilate). Screw on lips (M3 x 8 each).
48. Slide the claw onto the wrist from the front: 4 M3 x 8 into the horn, M4 x 12 pivot (back off until free), M4 x 12 stop. Thread locker on pivot screws' metal threads only.
    - Check: wrist swings freely between both stops; jaws close together.
49. Pivot shaft through: bearing, cheek, hub, 40T, spacer, other cheek and bearing; a collar outside each.
50. Drive shaft through: collar, bearing, collar, spacer, 10T, spacer, bearing, motor.
51. Fit the chain, 54 links, with a master link. Set the tensioner. Fingers out of the sprockets. Check: arm turns by hand, no skipping.

### Plate

52. Screw the cheeks to the cross plate: 4 M3 x 14, nuts on the flanges.
53. Fit hooks and latch tab **while the plate is on the bench**: hooks 1 M3 x 8 and nut each; tab 1 M3 x 8 and nut, head toward +X.
54. Screw the plate to the carriages: 8 M4 x 5. **Only 1.8 mm of thread: measure first; an M4 x 6 with washer must not touch the rail.** Check: up and down by hand, nothing touches; latch pin enters at the bottom.

### Signs

55. Put inserts in the 4 sign posts; screw posts to the plates: 4 M3 x 12 button.
56. Stick red on one face and blue on the other of each sign, team number on both. Screw on: 4 M3 x 8 button each. Check: the right sign comes off for the Control Hub's USB port.

## 5. Wiring

Battery unplugged while wiring. Set the ports as in `software.md`.

| From - to | Route and ties |
|---|---|
| Battery - switch - Control Hub | out of the tray's left notch to the switch; through the bulkhead's left hole; along the bulkhead's front face, tied at X -44, -36, 36, 44 |
| Control Hub - Expansion Hub (power, data) | same ties |
| Front drive motors | up between the motors, tied at the decks' inner front holes, to the hubs |
| Rear drive motors | forward under the mid cross member, then the same |
| Lift motors | down ahead of the bulkhead to the Expansion Hub |
| Latch servo, lift sensor | along the beam, through the left hole |
| Arm motor, encoder, sensor, claw, wrist | claw base holes, round the wrist with slack, extrusion slot, hub holes, outside the left cheek, plate holes; tie behind the plate (X -143); **620 mm free**; tie on the left channel (Z 408); down the channel in front of the side plate's screws to the Expansion Hub |

57. Mock the free loop with cord first. Run the lift full height by hand. Check: cord never catches the latch or top idler.
58. Run the cables. Keep them inside X -176 to -168.4 at the channel tie.
59. Swing the arm -47 to +90 and run the lift by hand. Check: no cable pulls tight.

## 6. First power-up

**Robot on blocks, wheels off the ground. One person on the switch. Hands out of arm, gears, chain and lift.** Start with arm and lift at the start pose.

1. Switch on. No movement, no smell, hubs light and see each other.
2. One drive motor at a time: the named wheel turns, forward for positive.
3. Latch servo: pin out, pin in (only at lift 0).
4. Lift, latch out, low power: nudge up 50 mm. Both sides rise together, encoder counts up, then down until the touch sensor reads.
5. Raise to 150 mm. Then arm, low power: up is positive, encoder agrees. Find the arm sensor.
6. Wrist to A and B, then claw: watch for buzzing or heat on the claw servo.
7. Full lift slowly, hand on the switch. Never drive into the top.
8. Then the tests in `../cad/test_plan.md` (its pad note says 1 mm rubber; the pads are 0.8 neoprene).
9. **Load test: hang 20 kg on the hooks, sideways and along.** Slides have no load rating. Keep feet clear.
10. Check size: 18 x 18 x 18 in box, stubs at 0 (CAD: 16.8 x 17.8 x 17.6).

**Lift the robot by the frame only**: never by hooks, plate, claw or arm (the motors back-drive). Never set it down hard: the wheel stubs bend. Do not reverse into walls: the hooks stick out.

## 7. Before every match

1. Charged battery, strapped, plugged.
2. Wheels tight: end screws in, no play.
3. Stubs at this field's marks, screws tight.
4. Arm cable free, both ties holding.
5. Chain tight; jaws and lips tight.
6. Latch pin out; hooks tight and straight.
7. Slides and belts: nothing frayed or off a pulley.
8. Signs show your alliance colour and number.
9. Arm and lift at the start pose; preload in the claw.
10. Drivers choose the OpMode and INIT it. There is no default.

## 8. Repairs

Switch off and unplug first.

| Likely to break | How to swap | Spare |
|---|---|---|
| Stub carrier tongue, nose | 2 M3 x 10; nose 1 M3 x 8 | 2 carriers, 2 noses |
| Wheel stub (bends) | wheel end screw, wheel off, loosen set screw | 2 cut stubs; one geared motor with stub |
| Wheel | 1 end screw, washer | none |
| Drive motor | wheel off, tie screws, 4 motor screws, out underneath | the geared spare |
| Jaws, lips | lips 1 screw; jaws off the claw servo and pivot | print both jaws and lips |
| Wrist servo | about 14 screws; centre the new servo first | 1 servo |
| Lift motor or gear | 3 spacer screws, inner plate off to the right, 4 motor screws | 45T gear, geared motor. Practise once |
| Chain | open the master link | links |
| Arm motor | drive shaft and 10T come out, 2 screws | owned spare Core Hex |
| Battery | strap, slide out right | charged battery |

## Not settled

- Slides carrying the robot, the hang, CLIP force and every time are untested.
- The front wheels lift at about 21 N of push on the CHAMBER. Ballast (steel bars under the stub extrusions) is off by default.
- The third SPIKE MARK SAMPLE, nearest the end wall, cannot be picked without first pushing it out.
- The stub noses meet the barrier 3.8 mm under its top: try 20 approaches, one on a worn tile.
