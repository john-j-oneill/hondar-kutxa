# tip-nonstop: interfaces

mm; X right, Y forward, Z up. **M** measured (CAD), **S** sourced, **A** assumed; unmarked positions are as drawn. Modules: `launcher` (`../cad`), `intake`, `drive`; rest pose `empty`. "Both" = mirrored at +/-X. Open points: `joining.md`.

## Shared numbers
- **Intake roller axle (Y 160, Z 127)**, along X: 8 square tube (13 dia TPU round it) on hex shaft, fingers **R 74**, discs |X| <= 144, end hubs to 158.7.
- Inside |X| < 48, intake finger discs only at |X| 12 to 36 (ramp roller 3 has -48..-36, -12..12, 36..48).
- **Wheels** 96 dia, 37.2 wide (S), axles Z 48, front Y **165**, rear Y **-167**, mid-plane |X| **203.4**. File `3606-0000` front left and rear right, `3606-0100` the other two.
- **Envelope** X +/-222, Y -215.9 to 234, Z 0 to 380: **17.48 x 17.71 x 14.97 in** (M; limit 18; 13, 7, 77 mm spare).

## 1. Modules

| Module | Job and parts owned | Space (X, Y, Z) |
|---|---|---|
| launcher | ramp, gate, launcher, 3 motors, servo, beams, colour sensor, lid, 6 feet, motor braces and caps, head ties, their screws and rail nuts | \|X\|<=185, Y -215..151, Z 48..380 |
| intake | roller, cheeks, brace, roller cover, motor, chain, guard, funnel, lip | \|X\|<=184.4, Y 55..235, Z 2..261 |
| drive | rails, side plates, wheels and axles, 4 motors, front chains, hubs and end caps, battery, switch, camera, signs, bay roofs, rear strip, cables and ties | \|X\|<=222, Y -215.9..213, Z 0..245 |

**Drive** (per side; |X| unless said):
- **Inner plates** PETG 149..161, lapped over **Y -56..-24** (2 x M3x8 at (-46, 60), (-34, 80)). Front to Y 200, Z 22..106. Rear Y -215..: to Z 106 full thickness, then 155..161 to Z 210.
- **Outer plates** 177..183 (bosses to 196). Front Y 4..199, Z 28..68, 4 x M3x10. Rear Y -205..-130, Z 28..87, on spacers, 5 x M3x25.
- **Motors** REV-41-1600, all **4:1 + 5:1** (317 rpm), face at 149, body to 39. Front (Y **34.8**, Z 48), rear (Y -167, Z 48) direct. 4 x M3x10 at (Y_m +/-8, Z 48 +/-13.86). **No set screw.**
- **Axle cartridge:** 72 shaft (|X| 145.2..217.2); **hub 1309-0016-2005 outside the web** (207.4..217.4, end flush), 4 x M4x18 from inside; 11.2 spacer; wheel; **long** bearing 185..196; 8 spacer 177..185; rear collar 169..177, front sprocket there and collar 148..156. Inner bearings short.
- **Front chain:** 15T, plane 169, centres 130.2 = **56 links**; shoe at Y 75. Front motor shaft 145..182, outer bearing short and blind.
- **Cross rails** 3 x 298, Z 76.2..91.2, Y **-207.5, -99.2, -12.8** (M). **Side rails** 2 x **318**, 161..176, Y -215..103, Z 88..103.
- **Hubs** flat on the rear plates, 161..190.5, **Y -205..-62, Z 107.5..210.5**, XT30 and motor end rearward. **Control Hub right** (USB up), **Expansion Hub left** (servo ports up). 4 x M3x16 at (Y -197.5, -69.5; Z 115, 203). **End caps** Y -215..-205, 2 x M3x8 at (Y -208.2; Z 130, 185).
- **Signs** 165 x 63.5 (S), frames |X| **215.5..222**, Y -214.5..-38.5, Z 118..192; legs at Y **-174, -60**, M3x8 into a nut in the side rail's outer slot.
- **Battery** REV-31-1302 flat, X -130..-16.5, Y -110..-19.5, Z 20..43, lead at -X, in a tray under the -99.2 and -12.8 rails; turn latch and hook-and-loop strap. Left plate notched.
- **Switch** REV-31-1387 in a box on the right rear plate, (Y -22, Z 135), rocker to 180.5, lips to 184.
- **Camera** C270 (**A** 73 x 32 x 30), centre about (0, -181, 188), looking back, pitched 48 up; post on the rear rail. **Rear strip** under that rail, |X| <= 39, down to Z 55.
- **Bay roofs** |X| 105..161, Y -212..103, Z 212..245: peg (Y -140, Z 196), one M3x10 (Y -28, Z 196).

**Intake:**
- **Cheeks** 6 thick, |X| 161..167, Y 105..215, Z 70..256. Brace: 15 extrusion 322 long, Y 200..215, Z 196..211.
- Roller bearings in blocks in slots open toward +Y, 2 M3x8 each. Left short, right **long** REV-41-1329, collar 170..178. Shaft -182..+178 (360 cut from a 400).
- **Left drive:** motor at (Y **175**, Z **233.9**) on the left cheek, 4:1 + 5:1; 4 x M3x10 at (191, 233.9), (183, 247.8), (167, 247.8), (159, 233.9), slotted 1.5 up. 10T sprockets, plane 174.5, **44 links**. Guard 169..184.4, 2 x M3x8 at (139, 167), (146, 215).
- **Funnel:** walls 3.8, back face on Y = 87.4 + (|X| - 78.2)/1.413, |X| 50..146, Z 3..100 falling to 70 forward; floor at 46 degrees; one TPU lip (nose Y 131, Z 3) joins the halves.
- **Cover:** two pieces over the roller, Y 103..215, from Z 211 to 245.6 (right) and 260.5 (left, over the motor).

**Intake poses** (`robot.json`): `empty`; `small pollen floor` ball centre (0, 250, 33.7); `small pollen roller` (0, 160, 33.7); `big nectar floor` (0, 262, 47.7); `big nectar roller` (0, 170, 47.7). POLLEN 67.3 to 74.9, NECTAR to 95.3.

## 2. Joints

| Joint | Screws | Centres; direction; insert or nut |
|---|---|---|
| launcher feet to cross rails | 6 x M3x12 | (X +/-73, right middle X 78; Y -207.5, -99.2, -12.8), down; nuts in the top slot |
| **head ties** to rear inner plates | 2 per side, M3x8 | (Y -76, -68; Z 170), outward from 151; inserts in the plate, cut by the launcher |
| side plates to head ties | 1 per side, M3x10 | (X +/-68, Y -72), down from Z 227; insert in the tie |
| cross rail ends to inner plates | **4** per end, M3x16 | (Y rail +/-5; Z 78.7, 88.7), inward from 161; end holes tapped |
| side rails to inner plates | 6 per side | M3x10 at (Y -200, -125, -60, 30, 70; Z 95.5), nut in slot; M3x25 at Y 95 through the rail, nyloc; washers at 30, 70, 95 |
| cheeks to front inner plates | **6** per side, M3x10 | (Y 115, 150, 190; Z 80, 98), inward; insert in plate |
| funnel to front inner plates | 2 per side, M3x6 | (Y 146; Z 30, 60), outward, heads sunk; insert in plate |
| brace to cheeks | 2 per end, M3x10 | (Y 202.5, Z 198.5), (212.5, 208.5); end holes tapped |
| cover to brace and cheeks | 3 M3x8, 2 M3x10 | down into nuts at X -90, -12, 90; through each cheek into an insert |

Load paths: flywheel head by feet and head ties to rails and rear plates; rails, plates, bearings, wheels.

## 3. Changes to finished CAD
`intake` CUTS a cylinder along X, **R 75 about (Y 160, Z 127), X -70..70**, from the launcher's side plates, channel halves and lid. `launcher` CUTS the head tie insert holes from the drive's rear plates. **For the owner:** `joining.md`.

## 4. Cables
Along plates and rails, tied every 100; nothing inside the intake circle, within 10 of a chain, in the hood travel (|X|<=58, Y -200..-158, Z 228..286), or across the battery notch or the ramp motor hole. Lengths **A**.

| From | To | Cable and path |
|---|---|---|
| battery | switch | 150 lead looped to the left notch (joint tied there), 2 x 30 cm XT30 extensions under the -12.8 rail |
| switch | Control Hub XT30 | switch lead (length unknown) |
| Control Hub XT30 2 | Expansion Hub XT30 | **2 x 50 cm** XT30, forward to the plate holes (Y -60..-44), across under the channel (about 720) |
| hubs' RS485 | | 1 m 3-pin, through the same holes, along the rear rail (about 780) |
| drive motors FL, FR, RL, RR | **Control** motor + encoder 0 to 3 | 50 cm; diagonally from the motor back to the plate hole, then back along the hub |
| flywheel left, right | **Expansion** motor + encoder 0, 1 | left 50 cm; right joined 2 x 50 cm |
| ramp motor, intake motor | Expansion 2, 3 | 50 cm out of the left side plate; joined 2 x 50 cm down the left cheek |
| gate servo | Expansion servo 0 | its own 30 cm lead |
| colour sensor; gate and full beams (receivers left) | Expansion I2C 1; digital 0-1, 2-3 (A pinout) | 50 cm 4-pin; spliced 4-pin leads |
| camera | Control Hub USB-A (top) | its own lead, coiled |

## 5. Assembly and service
1. Launcher and roller on the bench. Intake: cover and cheek inserts, **3 nuts into the brace** before the cheeks close it, tap its ends.
2. Drive: inserts, bearings, tap the rail ends, drill the side rails. **Load the rail nuts:** flywheel and middle rails 2 top, 2 bottom; rear rail **4 top** (X -73, -16, 16, 73), 2 bottom; side rails 5 inner, 2 outer.
3. Motors (no set screw), front collars. Flat table: lap, cross rails, then side rails (they cover the upper end screws).
4. Tray, latch, strap, rear strip, camera post. Chains, shoes, outer plates. **Head ties** to the rear plates.
5. **Funnel with lip** to the front plates. Then the launcher, straight down: 6 foot screws, 2 tie screws, tie screws tightened last.
6. Cheeks, brace, roller, chain, guard, cover. **Then** the axle cartridges. Hubs, switch, wiring, roofs, end caps, cradle, signs (85 forward, slide back).

**Repairs** (times A): **battery:** strap, latch, slide out left, unplug. **Wheel or axle:** collar set screw from below, pull the cartridge. **Rear motor:** cartridge, 4 screws, 16 inward, down. **Front:** also chain, outer plate, sprocket, shaft. **Intake roller:** guard, link, 4 block screws, pull forward. **Hubs:** sign (2 screws, forward, out), plugs, 4 screws, **straight out**. **Lid:** cover off, 4 screws. **Flywheel:** caps up, braces out, motor plates, 30T gears, 2 collars, shaft out right. **Ramp motor:** left sign, chain, sprocket, bracket, out left. **Launcher:** cover off, 6 foot and 2 tie screws.

## 6. Budgets

| Module | Printed (M) | Screws | Inserts |
|---|---|---|---|
| launcher | 1547 g | 87 | 65 |
| intake | 604 g | 41 | 15 |
| drive | 1626 g | 117 + 16 M4 | 69 |

**11.4 kg** (`figures.json`, part guesses). No limit (S R104). Stock and shopping: `joining.md`.

## 7. Left over
The FLOWER step is dropped, AUTO included. **Test:** beam, camera and plug sizes, switch hole, fingers, the mouth, roller shaft, sign legs, flywheel modes.
