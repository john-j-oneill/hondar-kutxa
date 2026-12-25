# known-spots-only: modules and joints

mm; X right, Y forward, Z up; rear face Y=-197.5. **M** measured from `../cad`, **S** sourced, **C** computed, **A** assumed. Unmarked places are choices made here. Beats `layout.json`.

**Changes to the concept (C):** (1) Its two coaxial lift motors don't fit: identical slide kits (S) put one motor outboard, to |X| about 310 (limit 228). A mirrored kit is unverified and leaves the pulley unsupported. Both motors now gear one cross shaft. (2) Front axle Y 80, not 95 (motor plugs met open jaws). (3) Hook seat up, lip undercut. (4) CHAMBER gets its own arm angle. Start 426 x 445 x 447 = 16.8 x 17.5 x 17.6 in (limit 18).

## 1. Modules

**arm**: `../cad` as built, less its `field` stand-ins (dropped in `robot.json`).

**drive** (X +/-213, Y -206..214, Z 0..145, outside lift's space):
- Wheels REV-45-1655 with adapters, centres X +/-192.5, Z 38.1, Y -160 and 80; 1656 front right and rear left (S). Named `front left wheel` etc.
- 4 REV-41-1600, 18.9:1, 110 long (S), faces |X| 163, plugs to 41; 4 x 36 hex stubs (owned).
- Motor plates, printed, |X| 163..168.4, Y -197.5..132.7, Z 15..76, two pieces a side.
- 15 extrusion: rails |X| 148..163, Z 61..76, 330 long; cross members 296 long, Z 61..76, at Y -197.5..-182.5, -100.1..-85.1 and 20..35, screwed through the rails.
- Decks, printed, |X| 52..163, Y -81.9..122, Z 76..78.5. **Nothing else of drive inside |X|<52, Y>50, Z<130** (floor SAMPLE passes under the Y 20 member).
- Control Hub right, Expansion Hub left, flat, long side along Y, centres (+/-106.5, 9.5), Z 78.5..108, plugs to 121, motor ports forward; holes +/-44, +/-64 (S).
- Battery tray, walled and strapped, X +/-60, Y -196..-101, Z 76..103. Switch REV-31-1387 in a printed wall, X -150..-115, Y -197.5..-170, Z 80..112, rocker back, with label.
- Stubs: bumper extrusion each side |X| 130..195, Y 132.7..147.7, Z 39.5..54.5; sliding holders; axis Z 47; last 25 a TPU 13 round nose. **Tips Y 214** (-25..+8); **half spacing 137..210, default 180**.
- Signs 165 x 63.5 with numbers, |X| 168.5..172, Y -25..140, Z 80..144, on posts, removable.
- All power and data wiring, drive motor leads, ties.

**lift** (|X|<=193, Y -231..-30, Z 61..447; nothing fixed in Y -141..-129 above Z 175, where the plate travels):
- 2 slides 3210-0004-0004 (S): centres X +/-152.4, pulley axis Y -108.6, Z 152.4; channels X -168.4..-120.4 and **136.4..184.4**, Y -84.6..-72.6, Z 128.4..416.4; stack rearward, carriage face Y -132.6. Belts on each slide's left, front run near Y -74 (S, box only). Kit motor mount and 8 mm hubs unused.
- Cross shaft: owned 5 hex 400 cut 336, X -187.4..148, Y -108.6, Z 152.4. goBILDA 1309-0016-2005 hub in each pulley (S). REV-41-1329 bearings in a printed block in each motor-end cube (X -168.4..-152.4, 136.4..156.4; 4 M4 through cube walls) and in both motor plates.
- 2 REV-41-1600, 27.4:1, faces X -90, bodies to 20, plugs to 32. Axes A (Y -74.9, Z 152.4), B (Y -107.4, Z 186.1). 3 owned 45T gears (33.75 centres, A), X -111.5..-96.5, 1:1; stubs 32.
- Printed motor plate X -96..-90 and outer plate X -120.4..-114.4, joined by 3 spacers.
- Top beam: 15 extrusion 352.8, X -168.4..184.4, Y -100.1..-85.1, Z 113.4..128.4.
- Bulkhead, 3.175 Al, X +/-148, Y -85.1..-81.9, Z 61..128 (against sway).
- Side plates, 3.175 Al, X -171.4..-168.4 and 184.4..187.4, Y -91..-30 (to -100 below Z 130), Z 61..170; right one on a 16 spacer (extrusion offcut, washer).
- Hooks: 2 J plates, 3.175 Al, X +/-76.2. **Seat (arm underside) Z 190.5 at lift 0** (arm stand-in had 178), arm to Z 212, back to Y -231. Rung centre rests at Y -210, Z 177.8. Rear lip 28 deep, inner face **undercut 15 deg**; tip gap 33; front lip 16 deep, flared 30 deg.
- Latch: Al tab on the cross plate at X -125, two fixed ears, 5 hex pin along X, 1 servo. Fixed parts inside X -175..-118, Y -175..-141, Z 113..235, on a bracket from the beam passing under the plate. Nothing above the tab's path.
- Touch sensor for lift home, X 60, on a printed post from the beam, button up at the plate's bottom edge (Z 175, Y -134).
- Poses named as the arm's; carriage lift mm (M): start 30.5; floor_open, floor_grab, zone_set_down 8.4; floor_lifted 84.6; home, swing_halfway 152.4; wall_approach, wall_grab 169.8; wall_lifted 271.4; chamber_drive_in, _before, _released 595.3; _snapping 544.5; _snapped, _open 506.4; basket* 688.3; hang_up 381; hang_end 0. Stages move 1/3, 2/3, 1.

## 2. Joints (M3 into slot nuts unless said)

| Joint | Screws, centres, direction |
|---|---|
| J1 bulkhead - drive cross member (Y -100) | 6 x M3x8 going -Y; X +/-26, 78, 130; Z 68.5 |
| J2 bulkhead - top beam | 6 x M3x8 going -Y, same X, Z 120.9 |
| J3 side plate - drive plate - rail | 3 a side along X inward; Y -81, -60, -40; Z 68.5; M3x12 left, M3x30 right. **Drive makes 3.4 holes** |
| J4 side plate - channel outer face | 3 x M4, nut inside channel; Y -76.6; Z 136.4, 152.4, 160.4 |
| J5 side plate - beam end | 1 M3x10 a side into the end hole, along X; Y -92.6, Z 120.9 |
| J6 slide cube bottom - beam | 2 x M3x8 down a side; Y -92.6, Z 128.4; X -136.4, -128.4; 168.4, 176.4 |
| J7 motor plates - left channel, beam | outer plate: 2 x M4, nut in channel, along X, Y -76.6, Z 184.4, 200.4; each plate: foot on beam top, 2 x M3x8 down, Y -92.6 |
| J8 hooks - cross plate | tab through a slot, 8 past front face; M4x12 and nut along X at Y -128.6, Z 204; lower root bears on rear face |
| J9 latch tab - cross plate | as J8 with M3, X -125, Z 206 |
| J10 latch bracket, sensor post - beam rear face | 2 x M3 each going +Y, Z 120.9 |
| J11 cross plate - carriages | arm's 8 x M4, \|X\| 144.4 |

Load: wheels, plates, rails, then bulkhead and side plates, beam, channels, stages, carriages, plate, arm. Hanging: the plate, hooks. Metal from rails to hooks.

## 3. Changes to finished CAD

`lift` CUTS `arm: cross plate`: slots 3.4 wide in X at X +/-76.2 (Z 195.5..212.5) and X -125 (Z 197.5..214.5). **Owner of arm:** add them to `cross_plate()` so the DXF matches; put zip-tie heads at its Z 200 holes on the rear.

## 4. Cables

| From - to | Path, and clear of |
|---|---|
| Battery - switch - Control Hub - Expansion Hub | under left deck, then along the Y -100 cross member; 18 AWG; off gears and shaft |
| 4 drive motors - hubs | up through \|X\| 41..52 to ports; off open jaws (\|X\| 47, Y>110) and wheels |
| 2 lift motors - Expansion Hub | from X 32 down ahead of the bulkhead |
| Arm motor and encoder, 2 servos, arm sensor - hubs | plate tie holes to its rear; loop with 750 free between the hooks (\|X\|<60), kept Y -185..-142, tied at the tray's rear wall |
| Latch servo, lift sensor - Control Hub | along the beam |

Drive motors on Control Hub ports 0..3; lift and arm on Expansion Hub; claw and wrist on different servo port pairs.

## 5. Assembly

1. drive: frame, motors, wheels, decks, hubs, tray, switch. Bench: drive it.
2. lift on bench: beam to slide cubes (J6, before the bearing blocks), blocks, pulleys on hubs, shaft, gears, motors, side plates, bulkhead. Bench: squareness, full travel.
3. Lift onto drive (J1, J3); latch, sensor.
4. Arm on carriages (J11), hooks and tab (J8, J9). Cables, stubs, signs.

Reachable afterwards: battery slides out sideways; switch from behind; hub ports from above; lift motors after their face screws; left pulley hub from outside, right from between the slides.

## 6. Budgets (A; brief has no mass, cost or time limit)

| Module | Mass kg | PETG/TPU g, print h | Screws | Build h | Main new buys, $ (S) |
|---|---|---|---|---|---|
| arm | 1.46 C | 287, 11 (M) | 90 | 5 | horns unpriced |
| lift | 3.9 | 300, 12 | 75 | 8 | slides 440, 2 hubs 16, 2 sheets 29, sensor 9 |
| drive | 4.7 | 650, 26 | 110 | 8 | wheels 160, Control Hub 375, switch 13, wire 13 |

10.1 kg in all (concept 9.3). 7 motors, 3 servos. Don't buy the couplers or REX shaft in `concept.json`. Bulkhead comes from the cross plate's offcut; side plates, hooks and tab from the second sheet.

## 7. Left over from stage 4 and the reviews

**One stub pair, tips Y 214 (u 16.2 in), serves all three (C).**
- WALL: claw u 15.3 (M); as arm CAD, wall face flat (A).
- CHAMBER: at arm -46.6 the pipe must be 0.5 in beyond the barrier face; the picture suggests 1.0 short of it (+/-1, A), and stubs can grow only 8 mm. So set the arm angle once on a field: -35..-61 covers +1.25..-1.1 in; snap lift 17.5..22.7 in. The SPECIMEN tilts up to 14 deg, **untested** (arm bench test 2, software).
- BASKET: opening centre at u 14.1 (0.45 in nearer than the CAD's). In a corner only tip plus spacing counts: half spacing in = 1.414 W - 2.1 (W: basket centre from each wall). 180 mm is W 6.5; 137..210 covers 5.3..7.5, arm 52..58 deg stretches to about 5.0..7.8. The concept's 5..9 is **not met**.

**LEVEL 2, real slides (C, masses A).** Slides u 2.55..4.92, rung u -0.5, latch u >= 0.9: no contact; HIGH RUNG 11 in off. At lift 15 the lip is 1.4 in over the rung; rear face 0.15 from the barrier. Hooks load at lift 12.5, front leaves tiles at 4.8. End pitch 85 deg (CG z 6.5 in), 70..101 for CG +/-1.5; the undercut holds to 105, so no gate. Seat at 7.0 in would slip, at 8.0 the stubs reach the barrier. Rear wheels ride up it (push up to 1.9 in). Stubs are pushed out up to 3 in (about 5 N) and cross its face about 1 in up, at its underside (Fig 9-9): **test that the noses don't catch**. Weigh and balance the robot; redo this if CG z is outside 5.5..7.5 in. 50 N a hook, 5 Nm a carriage; slides unrated, so hang 20 kg first.

Settled: open jaws clear decks (52 against 46.9, M); start pose and claw servo (arm); sway (bulkhead; slide play untested); lift rests on its jaws when off. **Open:** CLIP force against Core Hex, drive shaft stress (arm, bench); wall, barrier, pipe, basket sizes (field); HANG should need two buttons (software).
