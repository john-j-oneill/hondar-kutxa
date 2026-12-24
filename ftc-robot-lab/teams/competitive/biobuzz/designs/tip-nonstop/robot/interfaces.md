# tip-nonstop: interfaces

mm; X right, Y forward, Z up. **M** measured (CAD), **S** sourced, **A** assumed; unmarked positions are as drawn. Modules: `launcher` (`../cad`), `intake`, `drive`; rest pose `empty`. "Both" = mirrored at +/-X. Open problems: `joining.md`.

## Shared numbers
- **Intake roller axle (Y 160, Z 127)**, along X. **8 square tube** (13 dia TPU round it) on the hex shaft, fingers **R 74**, discs |X| <= 144, end hubs to 158.7. Tips to Z 53 (S: 14 into a 67.3 POLLEN); a 95.3 NECTAR clears the core by 0.95 (M path). Bottom of the roller turns toward -Y.
- Inside |X| < 48, intake finger discs only at |X| 12 to 36 (ramp roller 3 has -48..-36, -12..12, 36..48; M). Elsewhere free.
- **Wheels** 96 dia, 37.2 wide (S), axles Z 48, front Y **165**, rear Y **-167**, mid-plane |X| **203.4** (184.8 to 222). Hand: file `3606-0000` front left and rear right, `3606-0100` front right and rear left.
- **Envelope** X +/-222, Y -216 to 234, Z to 380: **17.48 x 17.72 x 14.97 in** (M; limit 18; 13, 7, 77 mm spare).

## 1. Modules

| Module | Job and parts owned | Space (X, Y, Z) |
|---|---|---|
| launcher | ramp, gate, launcher, its 3 motors, servo, gate and full beams, colour sensor, its ties, lid, feet, foot screws and rail nuts | as modelled |
| intake | roller, shaft, bearings, collar; cheeks, bearing blocks, top brace; motor, 2 sprockets, chain, guard; funnel floor and walls; their screws, ties | \|X\|<=146, Y 55..235, Z 3..215 (funnel, roller); \|X\| 161..185, Y 105..215, Z 70..256 (cheeks, chain, guard); motor \|X\| 51..161, Y 153..197, Z 212..256 |
| drive | cross and side rails; side plates; 4 wheels, hubs, axles, bearings, 4 motors, front chains, tensioners; both hubs; battery, tray, latch; switch and box; camera and mount; both signs; bay roofs; all cables, clips and ties not already in the launcher's model | \|X\| 149..222, Y -216..200, Z 14..215; rails, tray \|X\|<=149, Y -215..5, Z 7..91.2; motors, camera as below; roofs \|X\| 105..161, Y -212..103, Z to 245 |

**Drive layout** (per side; |X| unless said):
- **Inner plate** PETG, 149..161, two prints lapped over Y -30..5. Front Y 5..200, Z 22..91, up to 106 behind the cheek. Rear Y -215..5: up to Z 106 at 149..161, then 155..161 to Z 207 (bosses to 151 at hub screws).
- **Front outer plate** 177..183, Y 4..199, Z 28..68: standoffs at (Y 10, 103; Z 48) and a nose block Y 185..199; 4 x M3x10 into inserts. **Rear outer plate** 177..183, Y -205..-130, Z 28..87, on spacer blocks at Y -195, -139 and a top spacer (Y -167, Z 80); 5 x M3x25.
- **Motors** REV-41-1600, face at 149, body to 39 (110 long; 396 rpm, C). Front (Y **34.8**, Z 48); rear (Y -167, Z 48), **direct drive**. 4 x M3x10 at (Y_m +/-8, Z 48 +/-13.86), seats 7 deep from 161. **No set screw** (axle service).
- **Bearings:** inner plates REV-41-1326 (short) on every shaft; outer plates **REV-41-1329** (long) in a 20 boss to 189 on the wheel axles, short and blind on the front motor shaft.
- **Hub** 1309-0016-2005 on the shaft, \|X\| 189.4..197.4: pinch screws tight with the wheel off, then 4 x M4x18 through the web.
- **Front chain:** 15T REV-41-1339 at 161.5..176.5, plane 169, centres 130.2 = **56 links** (S). Shoe at Y 75, slot 5. **Collars:** front axle 148..156 inside the inner plate (set screw from below); rear 169..177 against the outer bearing.
- **Shafts** (from owned 90 stock): front motor 145..182 (front axle offcut), front axle 148..198, rear 145..199.
- **Cross rails** 3 x 298, |X| <= 149, Z 76.2..91.2, Y **-207.5, -99.2, -12.8** (M). **Side rails** 2 x 300, 161..176, Y -215..85, Z 88..103.
- **Hubs** flat on the rear inner plates, 161..190.5, Y -215..-72, Z 104..207, connector face out, motor/XT30 end rearward. **Control Hub right** (USB up, servos down), **Expansion Hub left** (servos up). 4 x M3x16 at (Y -207.5, -79.5; Z 111.5, 199.5).
- **Signs** 165 x 63.5 (S), frames |X| 211..217.5, Y -214.5..-38.5, Z 120..192; slide-in red/blue panel. Two legs each (Y -185, -60; Z 99.5..103.5, under the hub), M3x8 into a nut in the side rail's outer slot.
- **Battery** REV-31-1302 flat, X -130..-16.5, Y -110..-19.5, Z 20..43, lead at -X. Tray floor Z 17..20, stop at -14, hung under the -99.2 and -12.8 rails. Left rear plate notched Y -114..-16 to Z 47. Turn latch at (Y -65, Z 13).
- **Switch** REV-31-1387 in a printed box on the right rear plate, face |X| 172, hole 27.5 x 10.6 (S; print the coupon) at (Y -22, Z 135); rocker to 180.5.
- **Camera** (C270, clip removed, **A** 73 x 32 x 30): centre (0, -188, 188), looking -Y, pitched **48 up**. Post from the rear rail, cradle with tilt +/-5, two zip ties.
- **Bay roofs** 1.6, 6 degrees falling rearward, Z 212 at the back: a peg at (Y -140, Z 196), one M3x10 at (Y -28, Z 196) from outside.

**Intake layout:**
- **Cheeks** 6 thick, |X| 161..167, Y 105..215, Z 70..256. Brace: 15 extrusion 322 long (|X| <= 161), Y 200..215, Z 196..211.
- Roller bearings in blocks sliding in slots open toward +Y, 2 M3x8 each. Left REV-41-1326; right REV-41-1329 (long; only 24 short are owned), collar at 170..178. Shaft -182..+178 (cut 360 from a 400).
- **Left drive:** motor at (Y **175**, Z **233.9**), face on the left cheek's inner face, 4:1 + 5:1 (317 rpm); 4 x M3x10 at (175 +/-8, 233.9 +/-13.86), holes slotted 1.5 vertically for tension. 10T sprockets at 167..182, plane 174.5, centres 107.95 = **44 links**. Guard 169..184.4, 2 x M3x8.
- **Funnel:** walls 3.8 thick, back face on Y = 87.4 + (|X| - 78.2)/1.413 (M), |X| 50..146, Z from 3 to 100 where Y <= 95, falling to 70 at Y >= 125 (soft contact with fingers). 8 hole at (|X| 77..80, Y 89, Z 69.4) for the full beam. Floor at 46 degrees from (Y 69.7, Z 72.6) to a flat TPU lip screwed under it (6 x M3x8), nose Y 131, Z 3.

**Intake poses** (the names `robot.json` uses): `empty`; `small pollen floor` ball centre (0, 250, 33.7); `small pollen roller` (0, 160, 33.7); `big nectar floor` (0, 262, 47.7); `big nectar roller` (0, 170, 47.7); also `big nectar pinch`, `small pollen on floor`, `two pollen`, `roller out`. The drive has only `empty`; its wheels are named `front left wheel`, `front right wheel`, `rear left wheel`, `rear right wheel`.
## 2. Joints

| Joint | Screws | Centres; direction; insert or nut |
|---|---|---|
| launcher feet to cross rails | 4 x M3x12 (launcher's) | (X +/-73, Y -99.2 and -12.8), seat Z 99.2, down; nuts in the top slot |
| cross rail ends to inner plates | 2 per end, M3x16 | (Y rail -5 and +5, Z 78.7), inward from 161, counterbored 3.2; end holes tapped |
| front to rear inner plate | 2 per side, M3x8 | lap (Y -24, Z 60), (-4, 38), inward; insert |
| side rails to inner plates | 5 per side, M3x10 | (Y -200, -125, -60, 30, 70; Z 95.5), outward, seats 6 deep; nut in rail slot |
| cheeks to front inner plates | 3 per side, M3x10 | (Y 115, 150, 190; Z 80), inward; insert in plate |
| funnel to front inner plates | 2 per side, M3x6 | tab \|X\| 146..149 (Y 146; Z 30, 60), outward, heads sunk 1; insert in plate |
| brace to cheeks | 2 per end, M3x12 | (Y 202.5, Z 198.5), (212.5, 208.5), inward; end holes tapped |
Load paths: launcher, feet, cross rails, inner plates, bearings, wheels. Intake, cheeks and tabs, inner plates.
## 3. Changes to finished CAD
`intake` CUTS a cylinder along X, **R 75 about (Y 160, Z 127), X -70..70**, from `launcher: side plate left`, `side plate right`, `channel half left`, `channel half right`, `lid` (M: 4.2, 4.2, 0.2, 0.2, 0.6 cm3; each stays one piece). The drive cuts nothing. **For the owner:** `joining.md` (left middle foot, sign legs).
## 4. Cables
Along plates and rails, tied every 100; nothing inside the intake circle, within 10 of a chain, in the hood travel (|X|<=58, Y -200..-158, Z 228..286), or across the battery notch or the Y -33 motor hole.

| From | To | Cable and path |
|---|---|---|
| battery | switch | 150 lead looped to the left notch (joint there), 2 x 30 cm XT30 extensions under the -12.8 rail |
| switch | Control Hub XT30 | switch lead (length unknown), inside the right plate |
| Control Hub XT30 2 | Expansion Hub XT30 | two 30 cm extensions, round the hubs' rear ends and along the rear rail (about 485) |
| hubs' RS485 | | **1 m** 3-pin, rear rail (about 700) |
| drive motors FL, FR, RL, RR | **Control** motor + encoder 0, 1, 2, 3 | 50 cm; from the motor back, through a plate hole (Y -70..-54), to the hub; front pair run diagonally |
| flywheel left, right | **Expansion** motor + encoder 0, 1 | left 50 cm; right joined 2 x 50 cm over the rear rail |
| ramp motor | Expansion 2 | 50 cm, out of the left side plate |
| intake motor | Expansion 3 | joined 2 x 50 cm: down the left cheek, back along the left plate |
| gate servo | Expansion servo 0 | its own 30 cm lead, over the left plate |
| colour sensor | Expansion I2C bus 1 | 50 cm 4-pin |
| gate beam, full beam (Adafruit 2168; receivers left) | Expansion digital 0-1, 2-3 (A pinout: check) | spliced 4-pin leads; emitter power from the same port |
| camera | Control Hub USB-A (top) | its own lead, along the rear rail, coiled |
## 5. Assembly and service
1. Launcher on its bench.
2. Drive sides: inserts, bearings, motors (no set screw), rear shafts in; front collar in its pocket, axle through, tighten.
3. **Funnel:** lip on the halves, then both halves to the front inner plates.
4. **Load the 10 rail nuts** (`joining.md`). Join on a flat table: lap, cross rails, side rails.
5. Tray, latch, camera post. Sprockets, chains, shoes, rear collars, outer plates.
6. Launcher (4 foot screws, L key). Cheeks, brace, roller, motor, chain, guard. **Then** front wheels, rear wheels, hubs first.
7. REV hubs, switch, wiring, ties, bay roofs, cradle, signs (leg on bench; put on 85 forward, slide back).

Reachable after: battery (left); switch (right); REV hubs (lift straight up, 4 screws); hub ports (slide the sign, 2 screws); lid (4 screws).
- **Battery:** unplug at the notch, turn latch, slide out left. Seconds (A).
- **Intake roller:** guard, master link, 4 block screws, pull forward. 3 min (A).
- **Axle:** wheel, hub, loosen collar, pull out. **Front motor:** wheel, hub, link, outer plate, sprocket and shaft, 4 screws; 16 inward, drop. **Rear:** wheel, 4 screws through the outer plate, 16 inward, drop. 6 min (A).
- **Flywheel wheels:** both motor plates, 30T gears, loosen 2 collars, draw the shaft out right, lift wheels out. 10 min (A). Carry a built roller and one motor.
- **Ramp motor:** left sign, chain, sprocket, bracket, left middle foot, out through the 46 hole in the left rear plate.
## 6. Budgets

| Module | Mass (M, part guesses) | Filament | Screws | Assembly (A) |
|---|---|---|---|---|
| launcher | 3.7 kg | 1137 g | 65 | 5 h |
| intake | 1.6 kg | 522 g | 31 | 3 h |
| drive | 7.5 kg | 1291 g | 97 + 16 M4 | 7 h |

**11.2 kg** (`figures.json`; about 0.6 high). No limit (S R104). Stock: short bearings 20 of 24, long 5 of 24, 15T 4 of 4, 10T 7 of 8, 420 extrusions 6 of 16. Extra to buy: XT30 extensions, motor, encoder and RS485 cables, joiners, 4 master links, a second battery.
## 7. Left over from stage 4
- **The FLOWER step is dropped**, AUTO included (raised axle; G418 open).
- **Test:** beam and camera sizes, plug lengths at the hubs, switch hole, finger stiffness, the 296 mouth, roller shaft bending, sign legs.
