# CAD: drive base and electronics

`model.py`, checked against the launcher and the intake: 0 problems, full run. 34 printed parts, **1291 g** (budget 1100), about 44 h (PrusaSlicer, rough). Module mass about **5.9 kg** (budget 5.5; estimate). `TEAM_NUMBER = "00000"` is one constant in `model.py`.

Two PETG side assemblies (a front and a rear inner plate, half-lapped over Y -30 to 5, plus outer plates), three 298 cross rails, two 300 side rails. Rear wheels direct; front wheels on 56 links of #25, 15T to 15T at 130.2. Every axle: plain bearing at 161, **long** REV-41-1329 at 177 in a 20 boss reaching to 189, 0.4 inside the wheel hub. Front axle held by a collar inside the inner plate (set screw from below); rear by a collar against the outer bearing; front motor shaft by a blind hole in the outer plate. Bay roofs (1.6 plate, 6 degrees, falling to the rear) close the pockets beside the launcher.

## Assembly order

1. Inserts. Bearings into all plates. M3 motor set screws tight, as interfaces.md says.
2. Rear motors to rear inner plates (4 x M3x10 from the outer face), shaft already in the socket. Front motors to front inner plates. Front axle: collar into its pocket from inside, push the shaft through the bearing into it, tighten from below.
3. **On a flat table:** lap front to rear plates (2 x M3x8), cross rails (M3x16; the middle rail's two go through the lap), side rails (M3x10 and nuts). Keep all four axle corners down while tightening.
4. Battery tray under the two front-most rails (4 x M3x8, nuts), latch. Camera post on the rear rail (before the cradle, which covers its screws).
5. Sprockets, chain, shoe. Rear collars. Rear spacers and outer plates (M3x25); front outer plates (4 x M3x10).
6. Launcher. Then the intake: **cheeks before the front wheels** (a wheel covers two of each cheek's three screws), funnel, roller, chain, guard.
7. Hub on each axle against the boss with 0.4 gap, **pinch screws tight with the wheel off**, then wheel, 4 x M4x18. Turn the axle until a pinch screw head points fore or aft; a 3 mm key then reaches it.
8. REV hubs (M3x16), switch box and switch, wiring, ties, bay roofs (push the peg in, one M3x10 from outside), camera cradle, signs (bench-build frame and legs; one M3x8 per leg into a rail nut).

**Screws:** M3x8 26, M3x10 41, M3x16 20, M3x25 10 = 97 (budget 100); M4x18 16; inserts 59; extrusion nuts 20; bearings 8 short + 4 long; 4 collars; 15 zip ties. Cheek and funnel screws are the intake's; their 10 inserts are here.

**Service (times assumed):** battery: turn the latch flat, slide out left. Axle: wheel, hub, collar, pull out. Front motor: wheel, hub, chain link, 4 outer-plate screws, plate, sprocket, 4 screws; slide 33 inward, drop. Rear motor: wheel, hub, loosen collar, 4 screws through the outer plate's holes; slide 50 inward, drop. Hubs: two sign screws. No launcher removal for any of these.

## Strength (computed; loads and material strengths assumed)

PETG 45 MPa, SUS303 400 MPa (annealed could be 240), hit 600 N, TILE-edge drop 16 mm with 3 mm give = 510 N on a wheel.

| What | Result |
|---|---|
| **Axle**, wheel centre 15.4 outboard of the bearing | yields at about **340 N** radial (200 if annealed); the 510 N drop is 600 MPa: **it can take a set** |
| Front plate, 600 N side hit at Y 165 (worst at Y 95, with the outboard rib) | 14 MPa |
| Front half-lap, 510 N under one front wheel (82 Nm at Y 5) | about 24 MPa |
| Outer plate and nose block / rear spacers, 920 N at the outer bearing | under 10 MPa |
| Cheek screws, 100 N at Z 200 inward / outward, before the brace shares | 360 N / 1.3 kN in all (about 120 / 430 each). Inserts 4 long in 12 mm plate, 6 walls; pull-out 600 to 800 N assumed |
| Battery, 20 g toward the latch (111 N) | latch bar 31 MPa |
| Sign, 100 N corner hit | legs about 44 MPa: **they give above about 100 N**; wheels stick out 4 further than the signs |

**Flat on the floor:** the two sides can twist against each other only through the cross rails. With the launcher holding the middle of two of them, about 860 Nm/rad (rail torsion constant assumed), a wheel lifts off at about **3 to 4 mm** out of plane. Enough for TILE seams; build it flat.

## Changed from interfaces.md

Long outer bearings and a boss instead of the rear 6 spacer. Front axle 148..198 with a collar. Front outer plate on 2 standoffs and a nose block, 4 x M3x10 (not 3 x M3x25). Front inner plates reach Z 106 behind the cheeks. Sign frames Y -214.5..-38.5, Z 120..192, |X| 211..217.8. **Added:** bay roofs, |X| 105..161, Y -212..103, Z to 245.

## Printing

No supports wanted. The check lists flat ceilings: motor boss pockets (22 bridge), bearing recesses, counterbores, slots. Print `fit coupon switch` first (hole with one dot 27.5, two dots 28.5) and the launcher's PETG coupon (bearing 9.1, insert 4.0). Sign panels: one of each in red and one in blue, filament changed for the raised number.

**Spares:** 4 axles (cut from the 8 spare 90 mm shafts), 2 front outer plates, 1 front inner plate of each hand, 1 chain shoe, sign legs, a latch.

## Measure or buy before printing

C270 body without clip (73 x 32 x 30 assumed; slots and fixed back stop take about 5). Switch hole. Chain width (7.8 assumed). Plug lengths at the hubs (20 assumed). Battery lead: about 410 of path for 150 + 300. Switch lead length. REV hub corner flanges (9.6). To buy: 16 M4x18 and the cables in interfaces.md section 6.

## Worries

- The axle. It is the robot's fuse; a bigger shaft is not possible with this wheel hub.
- A ball can still sit, shallow, on top: on the roller fingers right of centre (X 114, Y 140; the roller should throw it), between the left roof's front edge and the intake motor (10 mm dip), and on the hood (9 mm dip). Test by dropping balls.
- A 1.6 roof reaching 130 past its front screw will flex.
- The sign legs, and the latch turning under vibration (only friction and a 0.8 nib).
- Bay roofs are not in the plan. The launcher lifts straight out between them with 1 mm at its full-queue sensors (|X| 104); take them off if it snags.
