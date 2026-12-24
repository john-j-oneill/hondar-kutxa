# tip-nonstop: interfaces

mm; X right, Y forward, Z up. **M** measured (CAD), **S** sourced, **A** assumed; unmarked positions are set here (checked as boxes against `../cad`). Module names: `launcher` (`../cad`), `intake`, `drive`. New modules' rest pose is `empty`. "Both" = mirrored at +/-X.

## Shared numbers
- **Intake roller axle (Y 160, Z 127)**, along X. TPU core **13 dia**, fingers **R 74**, over |X| <= 146 (296 wide). Tips to Z 53 (S: 14 into a 67.3 POLLEN); a 95.3 NECTAR clears the core by 0.95 (M path). Bottom of the roller turns toward -Y.
- Inside |X| < 48, intake finger discs only at |X| 12 to 36 (ramp roller 3 has -48..-36, -12..12, 36..48; M). Elsewhere free.
- **Wheels** 96 dia, 37.2 wide (S), axles Z 48, front Y **165**, rear Y **-167**, mid-plane |X| **203.4** (184.8 to 222). Hand: file `3606-0000` front left and rear right, `3606-0100` front right and rear left.
- **Envelope** X +/-222, Y -215 to 234, Z to 380: **17.48 x 17.68 x 14.96 in** (limit 18; 13, 8, 77 mm spare).

## 1. Modules

| Module | Job and parts owned | Space (X, Y, Z) |
|---|---|---|
| launcher | ramp, gate, launcher, its 3 motors, servo, gate and full beams, colour sensor, its ties, lid, feet, foot screws and rail nuts | as modelled |
| intake | roller, shaft, bearings, collar; cheeks, bearing blocks, top brace; motor, 2 sprockets, chain, guard; funnel floor and walls; their screws, ties | \|X\|<=146, Y 65..235, Z 2..215 (funnel, roller); \|X\| 161..188, Y 105..215, Z 70..262 (cheeks, chain); motor \|X\| 51..161, Y 153..197, Z 212..256 |
| drive | cross and side rails; side plates; 4 wheels, hubs, axles, bearings, 4 motors, front chains, tensioners; both hubs; battery, tray, latch; switch and box; camera and mount; both signs; all cables, clips and ties not already in the launcher's model | \|X\| 149..222, Y -215..200, Z 14..215 (not the intake's cheek space); \|X\|<=149: rails and tray Y -215..5, Z 16..91.2; front motors Y 13..57, Z 26..70; camera \|X\|<=45, Y -215..-163, Z 91..215 |

**Drive layout** (per side; |X| unless said):
- **Inner plate** PETG, 149..161, two prints split at Y 5. Front Y 5..200, Z 22..91. Rear Y -215..5: 149..161 up to Z 106, then 155..161 up to Z 207 (bosses to 151 at hub screws).
- **Front outer plate** 177..183, Y 5..197, Z 28..68, with three 10 dia standoffs to 161 at (Y 10, 103, 191; Z 48), M3x25. **Rear outer plate** 177..183, Y -205..-130, Z 28..91, standoffs at (Y -195, Z 48), (-139, 48), (-167, 80).
- **Motors** REV-41-1600, face at 149, body toward the centre (39..149), 2 cartridges 3:1 + 5:1 (110 long; 396 rpm, 2.0 m/s, C). Front at (Y **34.8**, Z 48); rear at (Y -167, Z 48), **direct drive**. 4 x M3x10 at (Y_m +/-8, Z 48 +/-13.86), counterbored 7 deep from the 161 face. Boss pocket 22.4 x 6 in the inner face.
- **Bearings** REV-41-1326 (S: 9 barrel x 3, flange 13 x 2). Inner plate: on each wheel axle and each front motor shaft, flange recessed in the 161 face. Outer plates: flange recessed in the 177 face. So every shaft has two plate bearings, 21 apart; wheel mid-plane 20 beyond the outer one.
- **Hub** 1309-0016-2005 inboard of the wheel web (body 189.4..197.4): clamp it first (pinch screws open with wheel off), then 4 x M4x18 from outside through the web.
- **Front:** 15T REV-41-1339 on motor shaft and axle at 161.5..176.5, chain plane 169, centres 130.2 = **56 links** (S pitch). Shoe under the lower run at Y 75, slotted 8, screwed to the inner plate. **Rear:** on the axle, one collar against the outer bearing at 169..177 and a printed 6 spacer between outer plate and hub.
- **Shafts** (cut from owned 75 mm stock): front motor 145..182, front axle 156..198, rear 145..199.
- **Cross rails** 3 x 298 (cut from 420), |X| <= 149, Z 76.2..91.2 (M), Y centres **-207.5, -99.2, -12.8**; draw with slots as the launcher's `rail()`.
- **Side rails** 2 x 300 flat on the inner plates' outer faces, 161..176, Y -215..85, Z 88..103.
- **Hubs** flat on the outer face of the rear inner plates, 161..190.5, Y -215..-72, Z 104..207, connector face outward, **motor/XT30 end rearward**, sensor end forward. **Control Hub right** (USB side up, servo side down), **Expansion Hub left** (servo side up). 4 x M3x16 at (Y -207.5, -79.5; Z 111.5, 199.5) (S 88 x 128).
- **Signs** 165 x 63.5 (S), |X| 214..217, Y -208..-43, Z 125..189; slide-in red/blue panel, team number. Each holder has two legs under the hub (Z 97..103, at Y -185 and -60) to the side rail's outer slot, M3 and nut. It is the hub guard.
- **Battery** REV-31-1302 flat, X -130..-16.5, Y -110..-19.5, Z 20..43, lead at the -X end. Tray floor Z 17..20, Y -113..-17.5, inner X end stop at -14, hung from the -99.2 and -12.8 rails' bottom slots. Left inner plate notched Y -114..-16 up to Z 47. A turn latch (one M3 pivot) holds it.
- **Switch** REV-31-1387 snapped into a printed box on the **right** rear inner plate: 3 mm panel, outer face |X| 172, hole 27.5 (Y) x 10.6 (Z) (S; print a test piece) at (Y -22, Z 135); rocker to 180.5, 42 inside the wheels. Plate window Y -39..-5, Z 119..151 for the terminals (to |X| 145).
- **Camera** (C270, 960-000694; clip removed, body **A** 73 x 32 x 30): centre (X 0, Y -188, Z 188), looking -Y, pitched **48 up**. Clears the hood keep-out by over 3 (M). Post |X| <= 10, Y -213..-205 from the rear rail; cradle with 4 slots and a tilt slot +/-5 degrees, two zip ties.

**Intake layout:**
- **Cheeks** 6 thick, |X| 161..167, Y 105..215, Z 70..256. Brace: 15 extrusion 322 long (|X| <= 161), Y 200..215, Z 196..211.
- Roller bearings in blocks sliding in slots open toward +Y, 2 screws each. Left REV-41-1326; right REV-41-1329 (long; only 24 short are owned), collar at 170..178. Shaft -182..+178 (one 400 rod).
- **Left drive:** motor at (Y **175**, Z **233.9**), face on the left cheek's inner face, 4:1 + 5:1 (317 rpm); 4 x M3x10 at (175 +/-8, 233.9 +/-13.86), holes slotted 1.5 vertically for tension. 10T sprockets at 167..182, chain plane 174.5, centres 107.95 = **44 links**. Guard to |X| 188.
- **Funnel:** walls 3.8 thick, back face on Y = 87.4 + (|X| - 78.2)/1.413 (M), |X| 50..146, Z from 3 to 100 where Y <= 95, falling to 70 at Y >= 125 (soft contact with fingers). 8 hole at (|X| 77..80, Y 89, Z 69.4) for the full beam. Floor at 46 degrees from the channel edge (Y 69.7, Z 72.6) to a TPU lip (Y 137, Z 3).

**Intake poses** (the names `robot.json` uses): `empty`; `small pollen floor` ball centre (0, 250, 33.7); `small pollen roller` (0, 160, 33.7); `big nectar floor` (0, 262, 47.7); `big nectar roller` (0, 170, 47.7). POLLEN 67.3, NECTAR 95.3. The drive has only `empty`; its wheels are named `front left wheel`, `front right wheel`, `rear left wheel`, `rear right wheel`. Tighten every motor's set screw before mounting.

## 2. Joints

| Joint | Screws | Centres; direction; insert or nut |
|---|---|---|
| launcher feet to cross rails | 4 x M3x12 (launcher's) | (X +/-73, Y -99.2 and -12.8), seat Z 99.2, down; launcher's nuts in drive's top slot |
| cross rail ends to inner plates | 2 per end, M3x16 | (Y rail -5 and +5, Z 78.7), inward from the 161 face, counterbored 3.2; self-tapped into end holes |
| side rails to inner plates | 5 per side, M3x10 | (Y -200, -125, -60, 30, 70; Z 95.5), outward from the inner face, counterbored 6 deep; nut in rail slot |
| cheeks to front inner plates | 3 per side, M3x10 | (Y 115, 150, 190; Z 80), inward; insert in plate |
| funnel walls to front inner plates | 2 per side, M3x8 | tab \|X\| 146..149: (Y 146; Z 30, 60), outward; insert in plate |
| brace to cheeks | 2 per end, M3x12 | (Y 202.5, Z 198.5) and (212.5, 208.5), inward; self-tapped into ends |

Load paths: launcher, feet, cross rails, inner plates, bearings, wheels. Intake, cheeks and tabs, inner plates.

## 3. Changes to finished CAD
`intake` CUTS a cylinder along X, **R 75 about (Y 160, Z 127), X -70..70**, from `launcher: side plate left`, `side plate right`, `channel half left`, `channel half right`, `lid` (M: 4.2, 4.2, 0.2, 0.2, 0.6 cm3; each stays one piece; no screw or bearing seat touched). The drive cuts nothing. **For the owner:** nothing required.

## 4. Cables
Run along plates and rails, tied every 100; nothing inside the intake circle, within 10 of a chain, in the hood travel (|X|<=58, Y -200..-158, Z 228..286), or across the battery notch or the Y -33 motor hole.

| From | To | Cable and path |
|---|---|---|
| battery | switch | 150 lead (S) + one 30 cm XT30 extension, under the -12.8 rail to the right |
| switch | Control Hub XT30 | switch lead, inside the right plate (add an extension if short) |
| Control Hub XT30 2 | Expansion Hub XT30 | two 30 cm XT30 extensions, along the rear rail |
| hubs' RS485 | | 50 cm 3-pin (part number to find), rear rail |
| drive motors FL, FR, RL, RR | **Control** motor + encoder 0, 1, 2, 3 | 50 cm; from the motor back, through a plate hole above the rail, to the hub |
| flywheel left, right | **Expansion** motor + encoder 0, 1 | left 50 cm; right joined 2 x 50 cm over the rear rail |
| ramp motor | Expansion 2 | 50 cm, out of the left side plate |
| intake motor | Expansion 3 | joined 2 x 50 cm: down the left cheek, back along the left plate |
| gate servo | Expansion servo 0 | its own 30 cm lead |
| colour sensor | Expansion I2C bus 1 | 50 cm 4-pin |
| gate beam, full beam (Adafruit 2168; receivers left) | Expansion digital 0-1 (channel 1), 2-3 (channel 3) (A pinout: check) | spliced 4-pin leads; emitter power from the same port |
| camera | Control Hub USB-A | its own lead, along the rear rail, coiled |

## 5. Assembly and service
1. Launcher on its bench. 2. Drive: bearings, inserts, motors, rails, outer plates, hubs, sprockets, chains, then wheels. 3. Set launcher on the two forward cross rails, 4 screws. 4. Intake funnel, cheeks, brace, roller, motor, chain, guard. 5. Battery, hubs, switch, camera, wiring, signs.

Reachable after: battery (left, under the sign); switch (right); hub ports (from the side, after 2 sign screws); lid (lifts, 4 screws).
- **Battery:** turn latch, slide out, unplug XT30. Seconds (A).
- **Intake roller:** guard off, master link, 4 block screws, pull forward. 3 min (A).
- **Front motor:** wheel, hub, link, 3 standoff screws, outer plate, sprocket, 4 screws; push 6 inward, drop out below. Unplug. 6 min (A). **Rear:** wheel, hub, outer plate, pull shaft, collar, 4 screws, drop out. 5 min (A).
- **Flywheel wheels:** both motor plates, 30T gears, loosen 2 collars, draw the shaft out sideways above the hubs, lift wheels out. 10 min (A). Carry spares of roller and one motor.
- **Ramp motor:** out through a 46 hole in the left rear inner plate at (Y -33, Z 126.3), after the left sign.

## 6. Budgets (A)

| Module | Mass | Filament | Screws | Assembly |
|---|---|---|---|---|
| launcher | 3.0 kg | 1137 g (M) | 65 | 5 h |
| intake | 1.2 kg | PETG 350, TPU 200 g | 50 | 3 h |
| drive | 5.5 kg | PETG 1100 g | 100 + 16 M4 | 7 h |

About 9.7 kg (no limit, S R104). Stock used: short bearings 24 of 24, 15T sprockets 4 of 4, 10T 7 of 8, 420 extrusions 6 of 16. Buy spare bearings. Extra to buy: XT30 extensions, motor and encoder cables, joiners, RS485 cable, 5 master links.

## 7. Left over from stage 4
- **Intake:** NECTAR squeeze (settled above), funnel holes, old 18 core. **The FLOWER step is dropped**, AUTO included: the raised axle leaves the fingers only 0 to 7 on the POLLEN (C) and G418 is open.
- **Drive:** camera, wheel height 48 (rails unchanged), wiring, switch, lead exits, carrying (by the brace and the rear inner plates).
- **Test:** beam and camera sizes, finger stiffness at 68 long, the 296 mouth, roller shaft bending.
