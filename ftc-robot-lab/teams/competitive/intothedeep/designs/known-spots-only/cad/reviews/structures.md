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

- **Weakest part:** wrist stop screw and insert, CHAMBER snap, SF about 0.5 to 0.7 at 43 N.
- **How sure:** fairly sure of the loads' geometry, much less of the failure values. CLIP force matters most (at 15 N the stop passes), then insert strength in PETG.
- **Break test:** print the claw base and wrist bracket, assemble with the M3 stop screw, clamp the bracket, and pull up with a spring scale 107 mm ahead of the wrist axis. Prediction: the screw starts to lean or takes a set between 25 and 40 N. If it holds 60 N with no set, finding 1 is wrong.
