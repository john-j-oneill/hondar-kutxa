# known-spots-only: arm, wrist and claw

**What it is.** A 3 mm aluminium cross plate (425 g, computed; cut from `cross-plate.dxf`, 1:1, seen from behind) on the two slide carriages; two printed cheeks holding a Core Hex, 10T:40T #25 chain and a 5 mm hex pivot; an arm of owned 15 mm extrusion (cut 222 mm); a one-servo wrist with two end stops; a claw with two geared jaws on one servo and a fixed back stop. 14 printed parts, 289 g, 11.2 h (PrusaSlicer). M3 and M4 only.

**Presets** (computed; lift in inches). Wrist stop A: claw down at FLOOR, level at BASKET. Stop B: level at WALL and CHAMBER.

| Pose | Start | FLOOR, zone | WALL (lifted) | CHAMBER (snapped) | BASKET | HANG UP |
|---|---|---|---|---|---|---|
| Arm, wrist | -41, A | -41, A | -46.6, B | -46.6, B | +55, A | +90, A |
| Lift | 1.2 | 0.33 | 6.7 (10.7) | 22.9 (19.9) | 27.1 of 27.4 | 15 |

**Aim the claw 12 mm toward the lips** (farther at FLOOR, higher at WALL; already in the lifts). That allows about 13 mm of error either way along the SAMPLE. CHAMBER: the pipe slides the SAMPLE up to the lips before the CLIP snaps.

**Assembly**
1. Print `fit-coupon.stl`, correct the hole constants in model.py, rerun `python3 model.py` (coupon and DXF).
2. Fit inserts. Right cheek: drive bearing, motor, tensioner. Sensor on the left shelf.
3. Nuts into the extrusion slots; arm hub and wrist bracket on; 40T to the hub.
4. Wrist servo into frame, frame onto bracket. **Power and centre both servos before fitting horns.** Wrist horn and centre screw on.
5. Claw: servo, horn, driven jaw, idle jaw (gears closed), lips. Slide it onto the wrist from the front: 4 horn screws, pivot screw, M4 stop screw. Thread locker on both pivot screws (not on PETG).
6. Pivot shaft through bearing, cheek, hub, 40T, spacer, cheek; collar outside each. Drive shaft through collar, bearing, collar, spacer, 10T, spacer, bearing, motor. Chain.
7. Cheeks to plate (4 M3 x 14, nuts on the flanges). Plate to carriages (8 M4). Thread there is unmeasured: x 5 gives 1.8 mm, x 6 with a washer about 2; keep clear of the rail.
8. Leads: claw base holes, round the wrist with slack, extrusion slot, hub holes, outside the left cheek, plate holes. **Swing the arm by hand -47 to +90 before powering.**

**Fits.** Chain 54 links, centres 86.8, 4:1, stall 12.8 Nm. Gears module 1.5, 16:16, backlash 0.15; jaws swing 18.6 degrees. Pads close to 35 on a 38.1 SAMPLE, so the servo stays loaded: give it a port pair without the wrist servo and watch its heat. Clearance 3.4, inserts 4.0 x 4 and 5.6 x 8, hex 5.1, seat 9.1. Software: arm at about 60% power except holding at CHAMBER; open jaws only below lift 2.

**Changed from the concept**
- CHAMBER is arm down, lift 22.9, not arm up at 9.6: the pipe pushes the claw into its end stop.
- SPECIMEN hangs upright, CLIP on the end face (Figure 9-13, 9-14). The HUMAN PLAYER must build it so and hang it loosely.
- Arm 276 to a wrist axis 72 behind the claw centre; level claw at u = 15.3, FLOOR 13.3.
- Start lift 1.2 (17.3 in high). BASKET 55 degrees, u = 14.0, driven 0.75 in closer than the layout.

**To buy beyond the drawn parts:** second aluminium plate; horns REV-41-1820 and 1828 (not in parts.csv or prices.csv); touch sensor and lead; 1.2 m motor and encoder leads; a second 4-pack of 36 in servo extensions; #25 master link, chain breaker; thread locker. M3 x 6 (10), x 8 (18), x 10 (8), x 14 (4), x 16 (3), 11 nuts, 22 inserts; M4 x 5 (8), x 12 (1), one 8 mm insert. Print spare jaws and lips.

**Measure before printing.** CLIP on a SAMPLE and its snap force; wall height (12.25) and top (1 in round), assumed; basket and pipe positions; horn and carriage holes; chain width (8, assumed).

**Worries.** Arm, stop and jaw loads all scale with the unknown CLIP force. Servo torque is not on file. BASKET: released 0.4 in under the far lip's assumed 45 in, 14 mm past the near lip as modelled. Jaw and ear gaps 0.35. Slides, hooks and chassis are drawn roughly; the slides' 60 mm depth is unchecked against the climb. **Lift the robot by the chassis**, never the claw or arm.

**Needed from other modules.** Hooks 75 to 78 mm off centre; latch room 100 to 134 mm left, z 192 to 222. Open jaws hit the side decks between lift 2 and 3.5 (47 mm clear each side would fix it). Stubs: tips at u = 16.2 for WALL (over 6 mm too far jams the SPECIMEN); CHAMBER needs the pipe 0.5 in beyond the face they touch.

**Not drawn:** lift couplers, motor plugs, pulleys, idlers, base brackets, drive axles, signs, switch, lift sensor, latch parts (a room box), barrier, RUNGS.

## Review findings and what I did

Structures (S), assembly (A), mechanism (M). Numbers computed unless said.

| # | Finding | Done |
|---|---|---|
| S1, M4 | Wrist stop screw and insert too weak | One design: M4 at 28 mm radius (was 14), 8 mm insert, left ear 8 thick. 115 N at 30 N CLIP, 164 at 43; screw about 200 MPa at 49 N. The M3 pivot screw stays. |
| S2 | Cheek inserts pull out at 40-50 N side force | Disagree with the outboard tab: material on both faces of a 6 mm wall needs supports, or a print direction that puts the bending across layers. Instead the 4 screws run through into nuts on the 7 mm flanges, so no insert to pull. Rough estimate 100 N (assumed nut bearing 850 N). |
| S3 | Open arm socket, about 30 MPa | +X wall added (closed socket). Hub now prints along the arm, with a flat back; holes shaped to need no support. |
| S4 | Drive shaft about 370 MPa | Third bearing in the right cheek, flange sunk under the motor; 60% power cap. The review's 330 MPa remains: watch the shaft. |
| S5 | Sensor is the end stop, 320 N | Printed stop on the left shelf catches the hub 1.4 mm of button travel on. |
| A1 | Claw order did not assemble | Rewritten (steps 4, 5). |
| A2 | 1 mm walls round inserts | Hub radius 20.5; bracket half-height 15.5, frame inserts at 11.5. |
| A3 | Motor swap needs a strip-down | Two 3.5 mm key holes in the left cheek. Partly disagree that they suffice: the 10T (11.7 radius) covers the screws (8), so the drive shaft and 10T still come out; cheeks and arm stay on. 2.5 mm key. |
| A4 | Plate cannot be made; 1.8 mm thread | DXF exported from model.py. Screw length: step 7. |
| A5 | Cable route only words | Tie holes on hub and left cheek; hand swing (step 8). |
| A6 | One-screw parts can turn | Ridge on each lip; two guide ridges for the tensioner; thread locker. |
| A7 | Fits assumed | Coupon (step 1). |
| A8 | Wrist servo swap, about 14 screws | Not redesigned: spare jaws, lips and a centred servo. |
| M1 | SPECIMEN hinges instead of snapping | Disagree with the front tab: at FLOOR the claw points down and the SAMPLE's front face is on the TILES, so a tab at y 21 to 24 is 2 to 5 mm below them. Instead: lips reach 17 (were 6) forward, and two prongs on the claw base stand behind the SAMPLE, clear of the CLIP. Pipe moment about 0.54 Nm at 30 N, about 14 N on the prongs, not through the jaw pivot or servo. Pad friction must still hold those 14 N: **test with a real CLIP.** |
| M2 | Jaws may not touch (backlash) | Pads 17.5 (was 18.6); backlash 0.15 (was 0.6); port pairing. |
| M3 | 1.05 mm along the SAMPLE | Aim offset 12 mm, lips chamfered. WALL lift +0.47 in; start size unchanged. |
| M5 | Only the motor holds the arm at CHAMBER | Kept the Core Hex. With gravity helping, 30 N needs 60% of stall (the review's 70% leaves gravity out) and about 47 N stalls it. Measure the CLIP first; above 25 N, redesign for an owned HD Hex. |
| M6 | BASKET margins | 55 degrees: claw servo 0.7 in over the near lip (was 4 mm). The SAMPLE is still 0.4 in under the far lip, and lift spare stays 0.3 in. |
| S table | Head-on hit and side knock on jaws | Unchecked: jaw gears and servo gears have no strength figure. |

Rechecked: all 21 poses; arm swings at four lifts; drive-in at CHAMBER, BASKET and WALL; snap, release and back-off; pickup with the SAMPLE up to 12 mm off along itself and 4 mm sideways. Only hit: open jaws against the side decks at lift 2.5 (above).
