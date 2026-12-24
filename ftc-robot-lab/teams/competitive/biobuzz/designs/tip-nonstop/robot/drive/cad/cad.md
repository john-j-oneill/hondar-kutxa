# CAD: drive base and electronics

**Print only from `robot/cad/print/`.**

`model.py`, full run against the launcher and the intake: 0 problems. 45 printed parts, **1626 g** (budget 1100), about 55 h (PrusaSlicer, rough). Module about **6.3 kg** (budget 5.5; estimate). `TEAM_NUMBER = "00000"` is one constant in `model.py`.

Two PETG side assemblies (front and rear inner plate, lapped over Y -56 to -24, **behind** the middle rail; outer plates), three 298 cross rails, two **318** side rails (Y -215 to 103). Rear wheels direct; front wheels on 56 links of #25. Drive gearing is now **4:1 + 5:1** (317 rpm, about 1.6 m/s), the same motor as intake and ramp. **No set screw in any drive motor.**

**Axle cartridge (all four the same):** shaft 72, the wheel hub on the **outer** side of the web, an 11.2 spacer, wheel, 4 x M4x18 from inside. The long bearing sits at |X| 185 to 196, in a boss inside the wheel's recess. An 8 spacer and the collar (rear, 169 to 177) or sprocket (front) hold it endwise; the front also has its collar at 148 to 156.

## Build order

1. Inserts; bearings into all plates (long ones from the inner face, flange inward). Tap the 24 rail end holes and 4 brace holes M3. Drill 3.4 across each side rail 8 from its front end, through both slots.
2. **Load the rail nuts first:** flywheel and middle rails 2 on top (launcher feet) and 2 underneath (tray) each; rear rail 4 on top (camera, launcher rear feet) and 2 underneath (strip); each side rail 5 in the inner slot, 2 in the outer.
3. Motors to the inner plates (4 x M3x10). Front collars into their pockets.
4. **On a flat table:** lap front to rear (2 x M3x8), cross rails (**4** x M3x16 per end), then side rails: they cover the upper rail screws. Washers under the screws at Y 30, 70 and 95; at 95 an M3x25 through the rail with a nyloc outside.
5. Tray, latch, strap, rear rail strip, camera post. Chain, sprockets, shoe. Outer plates (rear M3x25, front M3x10).
6. Funnel to the front inner plates (intake), **then** the launcher. Cheeks, brace, roller, chain, guard.
7. Cartridges, **after the cheeks**. Hub on the shaft, end flush with the hub's outer face, **pinch screws tight with medium thread locker**; spacer; wheel; 4 x M4x18 with thread locker. Outer spacer in the bearing bore, collar (rear) or sprocket (front) held in the gap, slide the axle in, tighten the collar **from below**.
8. REV hubs, switch, wiring, ties, bay roofs, hub end caps (M3x8), cradle, signs last (they cover the cap screws).

**Screws:** M3x8 32, M3x10 41, M3x16 32, M3x25 12 = 117; M4x18 16; inserts 69; extrusion nuts 22; nyloc 2; 9 mm washers 6; bearings 8 short + 4 long; 4 collars; 17 zip ties. All motor screws are M3x10.

## Repairs (times assumed; practise with a timer)

| Job | Steps | Minutes |
|---|---|---|
| Battery | strap, latch, slide out left, unplug at the notch | 1 to 2 |
| Wheel or bent axle | collar set screw from below (turn the wheel till it faces down), pull the cartridge out (**catch the collar**), 4 x M4 to move the wheel | 4 to 6 |
| Rear motor | cartridge, 4 screws through the outer plate, plugs, 16 inward, down | 8 to 10 |
| Front motor | cartridge, chain link, outer plate, sprocket and shaft, 4 screws, re-tension | **12 to 18** |
| Hubs | sign (2 screws, 85 forward, out), 4 screws, pull straight out sideways | 4 to 6 |

If a front motor will not fit between matches, play on three wheels and swap after. **Between matches:** each shaft end still flush with its hub; tug each wheel.

**Spares:** 4 cartridges (shaft, **spare goBILDA hub**, spacer) already pinched; a wheel of each hand if money allows; the **3 spare motors** the team owns, built 4:1 + 5:1 (one with cartridges re-stacked for the flywheel) and labelled; 2 motor shafts; a front and a rear outer plate of each side; a front inner plate of each side; sign legs, camera post, latch, chain shoe, hub cap. Mark L/R and F/R on mirrored parts.

## Buy (cables and small parts are not drawn)

1 m RS485 3-pin (along the rear rail); motor and encoder cables 50 cm with `REV-31-1413`/`1408` and joiners `1429`/`1388`; XT30 extensions (2 x 30 cm battery to switch, 2 x 50 cm hub to hub); #25 master links, 1 five-pack; spare 20 A fuses; 4 hubs for spare cartridges; M4x18 16, the screws above, M3 nyloc, washers, hook-and-loop strap, zip ties, thread locker. Wheels and fixed parts are in `bom.csv`.

**Wiring:** battery lead loops back to the left notch; tie its XT30 joint to the two tie holes there, outside the plate. Front motor leads run diagonally to the plate hole (Y -60 to -44). Rear rail tie heads underneath.

## Strength (computed; loads and materials assumed)

| What | Result |
|---|---|
| Axle, radial hit | arm 7.4 to the bush's end, 11.9 to its middle: yields at **704 / 438 N** (420 / 262 if annealed). Was 339 / 262 |
| Side hit, 600 N inward on a front outer plate (CalculiX, plates and side rail, rail ends clamped, 7 and 5.5 mm mesh) | front tip moves **22 mm** (old shape, same model: 27); front screw 2.2 to 2.3 kN, through the rail, 43 MPa under its washer (was about 160 MPa on a slot nut); lap 11 MPa; plate about 27 MPa overall and 40 to 50 near the screws (p99, clamp corners left out) |
| Camera post, push at the camera | about 320 N (was about 70) |
| Sign legs | about 170 N a leg before yielding (was about 55) |

Good for a 600 N hit with little to spare; **not for 2 kN**. Clamped rail ends flatter the joint.

## For the programmer

Ramp keeps running until the flywheel's speed dips, then the gate closes and the ramp stops. Acceleration limit about 0.5 g and a current limit on the drive motors. A button that ignores the beam and colour sensors; timeouts on both beams; stick movement cancels auto-aim. Ball count by gamepad rumble (no light).

## Before printing

Print `fit coupon switch` and the launcher's coupon. Measure: C270 body (73 x 32 x 30 assumed), switch hole, chain width, XT30 and motor plug length (25 of room), battery lead. Ceilings listed by the check are hole, pocket and slot bridges; no supports wanted. Sign panels: one red and one blue per side. Changed from `interfaces.md`: lap, side rails, side rail screws, hub positions, sign frames |X| 215.5 to 222 and Z 118 to 192, sign legs Y -174 and -60, camera 7 forward, outer bearing and axle layout.

## Findings

| Finding | Done | Still open |
|---|---|---|
| Axle bends (structures 1, driving 5) | cartridge above; pull outward, so the bent end passes no bearing | pinch screws only reachable with the axle out; a kN hit still bends it |
| Side hit on front half (structures 2) | washers, through bolt at Y 95, lap moved behind the rail, front plates 90% infill | FEM figures above; +0.3 kg; bench test |
| Rail end screws (structures 3) | 4 per end, tongue to Z 91 | tap the holes |
| Cheek screws (structures 6) | second insert row at Z 98 | none |
| Hubs and plugs rearmost (structures 5) | hubs 10 forward and 3.5 up, 4 mm end caps | see hub lights from the gap's front or top (R606) |
| Sign digits, legs, plug room (rules 1, 6; joining) | 57 digits, 7 thick, 25 behind each hub, slide off 85 forward | team number |
| Battery latch and plug (rules 3, assembly 4, coach 2) | strap across the latch, joint at the notch | mock up with the real lead |
| Ball under the back (rules 5) | strip to Z 55, X -39 to 39 | none |
| Switch (rules 7) | lips to \|X\| 184, "POWER" engraved (paint it) | none |
| Length, ties (rules 8) | nothing drawn behind Y -215.9 | gauge at 17.9 in |
| Camera post (coach 1) | 14 deep, printed lying down, camera 7 ahead of the rear | aim check after a knock |
| Motors (assembly 1, mechanism 4) | 4:1 + 5:1, 3 spares | current on a shoving test |
| Set screw, nuts, order, RS485 (joining, assembly 2) | as above | none |
| Motor boss pocket (assembly 8) | 1.0 clearance | none |
| Service times, hidden screws (assembly 5, 6) | honest times; thread locker; wheels-off torque check before each event | front motor is slow |
| Ball traps (G407) | 67 to 95 balls dropped on the whole top with the intake's cover | one 9 mm dip on the launcher's hood (launcher) |
