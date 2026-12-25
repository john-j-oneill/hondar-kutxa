# known-spots-only arm, wrist and claw: structures

**Loads.** Core Hex stall 3.2 Nm, 4:1 = 12.8 Nm at the pivot, 316 N chain pull, 37 N at a level claw and 43 N at CHAMBER. Arm and load by gravity about 1.2 Nm. Servo at 5 V about 1.1 Nm (1.32 Nm at 6 V scaled, assumed). Robot 9.3 kg: it pushes sideways about 45 to 70 N (friction, assumed), and a 1 m/s hit stopping in 10 mm is about 450 N (assumed). No strength values are in the inventory, so these are **assumed**: PETG 50 MPa along layers, 25 to 30 across; short M3 insert pull-out 400 N.

## Findings, worst first

**1. Wrist stop screw and its insert in the claw base's left ear (CHAMBER snap, normal scoring).**
The pipe acts 107 mm ahead of the wrist and the stop is 14 mm from it, so 43 N gives 330 N on the stop (230 N at a 30 N CLIP). The M3 is a cantilever of about 3.7 mm: 1.2 Nm, **about 900 MPa** (yield about 450 for A2-70 stainless, 1100 for 12.9, both assumed). The 4 mm insert takes about 1.9 Nm, roughly 70 MPa on the PETG. It will rock loose, then the claw droops.
Fix: M4 stop screw in an 8 mm insert, with a boss on the ear's outer face to hold it (slot 1 mm wider). Screw about 350 MPa, plastic about 20 MPa.

**2. Cheek-to-plate inserts (side hit, or the robot turning or strafing the claw into something).**
A side force at a level claw, 410 mm ahead of the plate, is reacted by inboard screws only 34 mm apart. The lower screw on the loaded side takes about 8 to 10 times the force, so **it pulls out at about 40 to 50 N**, less than the robot can push. A 450 N hit is far past it.
Fix: one more M3 insert and screw per cheek at z = 252, on a tab **outboard** of the wall (two more plate holes). This gives about 120 N. That still will not take a hard hit, so a side guard or keeping the claw inside the frame while driving matters too.

**3. Arm hub socket, open on +X (motor stalled, claw against something).**
The extrusion levers the hub's 4.85 mm top or bottom flange with about 540 N. The flange is a cantilever from one wall, and the hub prints -X face down, so its stress runs **across the layers**. FEM: about 30 MPa at the flange root (hand calculation 62 MPa on a narrower strip), **SF about 0.9**. A side push also loads it: the outer side screw carries about 500 N at 46 N on the claw.
Fix: add a 5.85 mm +X wall from r = 19 to 48 (x 7.65 to 13.5, up to the sprocket face). FEM: the flange root falls from about 30 to 5 MPa (SF above 2 everywhere checked, apart from screw-hole edges). The 15.3 mm roof prints as a bridge.

**4. Drive shaft, 5 mm hex (motor stall).**
It has no bearing in the right cheek, so the 316 N chain pull bends it between the left bush and the motor bore: at least 3.8 Nm (5.5 if the motor supports it at mid-length), 290 MPa bending plus 136 torsion, **about 370 MPa combined**. SUS303 yields at about 240 annealed to 415 cold drawn (assumed): SF 0.65 to 1.1. The motor's own bore also carries about 210 N sideways, with no rating on file.
Fix: a third REV-41-1326 in the right cheek (9.1 seat, 13.2 x 2 counterbore on the motor face). This gives 3.0 Nm, 330 MPa, and almost no side load on the motor. That alone is not enough if the shaft is soft, so also cap arm power in software at about 60% except while holding at CHAMBER.

**5. Touch sensor used as the arm's end stop (homing, or lift driven down onto something with the arm at -46.6).**
Only the button (1.9 mm proud) and then the sensor body stand under the hub. At stall that is **about 320 N on a plastic sensor** at 39.6 mm radius. Its strength is unknown.
Fix: a printed rib on the left cheek's shelf, at x -13.5 to -8, that catches the hub after about 1.4 mm of button travel.

## Other cases checked

| Case | Result |
|---|---|
| Head-on hit, arm level, about 450 N | Extrusion butts into both sockets; screws about 8 MPa bearing. Passes. Jaws and servo gears are unchecked |
| Side knock on one jaw | 60 N is about 3 Nm, above the claw servo's 1.1 Nm: its gears take it (strength unknown); jaw about 40 MPa |
| Vertical hit or lift stall through the arm | The arm back-drives at 12.8 Nm; cheek screws about 70 N. Passes, apart from findings 3 and 4 |
| Robot lifted by the claw or outer arm | 90 N or more at 350 mm is over 30 Nm: the arm swings and back-drives the Core Hex, shaft and lift belt. **Lift by the chassis** |
| 40T to hub, 3 M3 at 16 mm | 270 N each, about 15 MPa. Passes |
| CLIP force into the lips; SAMPLE squeeze | About 27 N per lip screw; jaws about 5 MPa. Passes |

FEM does not cover fatigue, creep, loosening screws or a poor print. Findings 1 and 2 depend on inserts staying well bonded.

**FEM setup (hub only).** CalculiX, 10-node tetrahedra, E = 2000 MPa, nu 0.38. Fixed at the three sprocket insert holes. 536 N up on the top flange (r 31 to 48) and 499 N down on the bottom (r 14 to 31), triangular. Local mesh 2 and 1 mm: face stresses moved under 5%. The sharp root corner is left out. The extrusion contact and screw clamping are not modelled.

## Recheck (after the fix run)

The findings above describe the earlier design. CHAMBER stall is now taken as **46 N** (43 before): gravity helps the motor, as the modeler says. Strengths are assumed, as above.

| Finding | Status | Now | SF |
|---|---|---|---|
| 1 Stop screw and insert | **Fixed** (but see B below) | M4 at 28 mm, 8 mm insert: 115 N at 30 N CLIP, 176 at 46 N. Screw 230 MPa (A2, worst lever), insert about 18 MPa | about 2.0 (was 0.5 to 0.7) |
| 2 Cheek screws, side load | **Partly fixed** | Screws into nuts, so nothing pulls out. Nut face sinks at about 850 N and the flange root (across layers) reaches about 24 MPa there, so it holds about 85 to 105 N on the claw | 1.2 to 2.3 against a 45 to 70 N push (was below 1); about 0.2 against a 450 N hit |
| 3 Hub socket | **Fixed** | Closed socket, now printed along the arm (layers across the arm axis). FEM across layers: at most 15 MPa at motor stall. At 90 N sideways, 16 MPa broadly and 25 at the side-screw counterbores | 1.8 at stall (was 0.9); 1.1 to 1.7 at 90 N sideways |
| 4 Drive shaft | **Partly fixed** | Right bearing added: 3.05 Nm, 235 MPa bending, 136 torsion, 333 combined. At the 60% cap, 200. CHAMBER with a 30 N CLIP (63%), about 210 | 0.7 to 1.25 at full stall; 1.2 to 2.1 capped (was 0.65 to 1.1) |
| 5 Sensor as end stop | **Partly fixed** | The rib (10 MPa) touches at 2.19 degrees of over-travel, the sensor body at 2.27: **0.07 mm apart**, inside print tolerance | rib about 5; the sensor may still take the load |

For 2, the modeler's reason against my outboard tab is fair. A side hit still needs a guard. For 5: once the switch point is measured, raise the rib face 0.6 mm (`HUB_H + 1.2`).

**A. The claw's back stop does not hold the SPECIMEN (new, most serious).** The pipe pushes up 35 mm ahead of the SAMPLE's centre; the lips end at 17. So the SAMPLE turns nose up about the front edge of the lips: 0.83 Nm at 46 N, 0.54 at 30. Its lower part then swings **forward, away from the prongs**. A forward push from a prong below the lips would add to the turn, not oppose it. Only pad friction resists, about 0.16 Nm (12 N a side, mu 0.5, assumed), so it starts to hinge at **about 9 N** (5 to 20). The prongs are strong enough for a rearward shove, but cannot do this job. A front stop is ruled out by the TILES, as the modeler says, and I have no small geometry fix that I can show. Test with a real CLIP first. If it hinges, try TPU pad faces (perhaps twice the holding, still short of 30 N), then a front finger that folds away at FLOOR.

**B. Wrist pivot screw and its insert (I missed this the first time).** The stop's reaction leaves the claw through the left M3 pivot: about 160 N at 46 N CLIP force (it was about 300 before, unreported by me). Screw about 350 MPa (SF 1.3 in A2). The 4 mm insert in the bracket plate sees 30 to 65 MPa, depending on where the ear bears: **SF 0.8 to 1.6**. Fix: an M4 pivot in a 6 mm insert filling the plate (ear hole 4.3, M4 x 12, head sunk so the tip ends flush at x = -19.6, against the servo). This gives insert about 28 MPa (SF 1.8), screw 155 (SF 2.9).

**Other new or changed parts**

| Part | Result |
|---|---|
| Longer lips, loaded at their front edge | 8 MPa. Passes |
| Idle jaw pivot under those lips (only if pads or pipe load them that far) | 1.4 Nm of tilt, about 320 N on its M3 insert: SF about 1.25. The driven side puts the same tilt on the servo spline, strength unknown |
| Pads squeezing 1.55 a side | The claw servo sits at stall: heat and gear wear, not checked by FEM |
| Stop slot end in the 34 mm bracket plate | About 5 MPa. Passes |
| Right drive bearing seat | The 45 degree roof leaves about 1 mm of round seat; the flange in its counterbore carries the rest. About 230 N, under 10 MPa. Passes |
| Sensor rib's root; tensioner ridges; hub tie holes | Pass. The diamond holes split the hub's -X wall, inside the stresses above |

**Hub FEM.** Same method and material as before, with two cases: 536 and 499 N on the top and bottom flanges; 1306 and 1216 N on the side walls (90 N on the claw). Local mesh 2 and 1.4 mm: broad stresses moved under 5%. Sharp corners of the diamond holes read higher and keep rising (43 MPa); they are not counted.

- **Weakest part:** for function, the claw's hold on the SPECIMEN (A), about 0.3 of what a 30 N CLIP needs. For breakage, the wrist pivot insert (B), SF 0.8 to 1.6 at 46 N. The drive shaft is as low at full stall if its steel is soft.
- **How sure:** fairly sure of the direction of the turn in A, since it is geometry and statics; less of the 9 N. CLIP force matters most for both A and B.
- **Break test:** clamp the printed wrist bracket with the claw, servos and stop fitted, grip a 38 x 38 x 89 block, and pull up with a spring scale 35 mm ahead of its centre (107 mm from the wrist) through a stiff tab on its top end. Predictions: the block tips nose up at 5 to 20 N without bearing on the prongs. Then pull the claw base itself at 107 mm: the pivot side takes a set between 35 and 70 N, the stop screw stays straight.
