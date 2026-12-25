# known-spots-only: arm, wrist and claw

**What it is.** A 3 mm aluminium cross plate (425 g, computed; cut from `cross-plate.dxf`, 1:1, seen from behind) on the two slide carriages; two printed cheeks holding a Core Hex, 10T:40T #25 chain and a 5 mm hex pivot; an arm of owned 15 mm extrusion (cut 222 mm); a one-servo wrist with two end stops; a claw with two geared jaws on one servo and a fixed back stop. 14 printed parts, 287 g, 11.1 h (PrusaSlicer). M3 and M4 only.

**Presets** (computed; lift in inches). Wrist stop A: claw down at FLOOR, level at BASKET. Stop B: level at WALL and CHAMBER.

| Pose | Start | FLOOR, zone | WALL (lifted) | CHAMBER (snapped) | BASKET | HANG UP |
|---|---|---|---|---|---|---|
| Arm, wrist | -41, A | -41, A | -46.6, B | -46.6, B | +55, A | +90, A |
| Lift | 1.2 | 0.33 | 6.7 (10.7) | 23.4 (19.9) | 27.1 of 27.4 | 15 |

**Aim the claw 12 mm toward the lips** (farther at FLOOR, higher at WALL; already in the lifts). That allows about 13 mm of error either way along the SAMPLE. CHAMBER: drive in at 23.4; the pipe slides the SAMPLE up to the lips before the CLIP snaps.

**Assembly**
1. Print `fit-coupon.stl`, correct the hole constants, rerun `python3 model.py`.
2. Fit inserts. Right cheek: drive bearing, motor, tensioner. Sensor on the left shelf; its switch must trip within 1 mm of button travel (the stop's limit).
3. Nuts into the extrusion slots; arm hub and wrist bracket on; 40T to the hub.
4. Wrist servo into frame, frame onto bracket. **Power and centre both servos before fitting horns.** Wrist horn and centre screw on.
5. Claw: servo, horn, driven jaw, idle jaw (gears closed), rubber pad faces, lips. Slide it onto the wrist from the front: 4 horn screws, M4 pivot screw (into its 6 mm insert; back off until free), M4 stop screw. Thread locker on both pivot screws (not on PETG).
6. Pivot shaft through bearing, cheek, hub, 40T, spacer, cheek; collar outside each. Drive shaft through collar, bearing, collar, spacer, 10T, spacer, bearing, motor. Chain.
7. Cheeks to plate (4 M3 x 14, nuts on the flanges). Plate to carriages (8 M4). Thread there is unmeasured: x 5 gives 1.8 mm, x 6 with a washer about 2; keep clear of the rail.
8. Leads: claw base holes, round the wrist with slack, extrusion slot, hub holes, outside the left cheek, plate holes (Z 200 tie heads on the rear). **620 free** behind the plate, from the plate's tie (X -143, Z 300) to the lift's on the left channel (Z 408). **At that tie keep the cable inside X -176..-168.4** (about 7 thick, centred X -172), or the left top idler catches it. Mock the loop with cord first, and **swing the arm by hand -47 to +90 before powering.**

**Fits.** Chain 54 links, centres 86.8, 4:1, stall 12.8 Nm. Gears module 1.5, 16:16, backlash 0.15; jaws swing 18.6 degrees. Pads close to 35 on a 38.1 SAMPLE, so the servo stays loaded: give it a port pair without the wrist servo and watch its heat. Clearance 3.4, inserts 4.0 x 4 and 5.6 x 8, hex 5.1, seat 9.1. Software: arm at about 60% power except holding at CHAMBER; keep the jaws closed while the lift passes 2 to 3.5, where open jaws hit the side decks.

**Pads and back stop.** 1/32 in 40A neoprene, 30 x 34 (BULK-RS-NHS40-218), contact-cemented to each pad (printed 0.8 back, so close and opening are unchanged). A 30 N CLIP needs about **11 N of friction from the two faces together** (statics): 11 N squeeze a jaw at friction 0.5, 8 at 0.7; neither measured. The prongs' upper faces are 1 mm behind the SAMPLE (tip 1.3 degrees). **Set the WALL stubs so the prongs push the hanging SPECIMEN about 1 mm.** It can give 3.5 before the wall, so stubs may be 4.5 too long; short, the gap grows one for one. FLOOR has 3 mm more.

**Changed from the concept**
- CHAMBER is arm down (lift 23.4 in, 19.9 snapped), not arm up at 9.6: the pipe pushes the claw into its end stop.
- SPECIMEN hangs upright, CLIP on the end face (Figure 9-13, 9-14). The HUMAN PLAYER must build it so and hang it loosely.
- Arm 276 to a wrist axis 72 behind the claw centre; level claw at u = 15.3, FLOOR 13.3.
- Start lift 1.2 (17.3 in high). BASKET 55 degrees, u = 14.0, driven 0.75 in closer than the layout.

**To buy beyond the drawn parts:** second aluminium plate; horns REV-41-1820, 1828 (not in parts.csv or prices.csv); touch sensor; arm motor lead REV-31-1526 with joiner REV-31-1429; encoder and sensor leads REV-31-1409 with their joiners (100 cm each); servo extensions (two 4-packs); zip ties; #25 master link, chain breaker; thread locker; rubber sheet, contact cement; M3 and M4 screws, nuts and inserts as drawn. Print spare jaws and lips.

**Measure before printing.** CLIP on a SAMPLE and its snap force; wall height (12.25) and top (1 in round), assumed; basket and pipe positions; horn and carriage holes; chain width (8, assumed).

**Worries.** Arm, stop and jaw loads all scale with the unknown CLIP force. Servo torque is not on file. **The pipe lifts the front wheels at about 21 N** (robot review; not fixed), below the arm's 46 N stall and the 30 N used here. BASKET: released 0.4 in under the far lip's assumed 45 in, 14 mm past the near lip as modelled. Slides, hooks and chassis are rough; the slides' 60 mm depth is unchecked against the climb. **Lift the robot by the chassis**, never the claw or arm.

**Needed from other modules.** Open jaws hit the side decks between lift 2 and 3.5. Stubs: tips at u = 16.2 for WALL, trimmed as above; CHAMBER needs the pipe 0.5 in beyond the face they touch.

## Review findings and what I did

Structures (S), assembly (A), mechanism (M). Numbers computed unless said.

| # | Finding | Done |
|---|---|---|
| S1, M4 | Wrist stop screw and insert too weak | One design: M4 at 28 mm radius (was 14), 8 mm insert, left ear 8 thick. 115 N at 30 N CLIP, 176 at 46; screw about 230 MPa. |
| S2 | Cheek inserts pull out at 40-50 N side force | Disagree with the outboard tab: material on both faces of a 6 mm wall needs supports, or a print direction that puts the bending across layers. Instead the 4 screws run through into nuts on the 7 mm flanges, so no insert to pull. Rough estimate 100 N (assumed nut bearing 850 N). |
| S3 | Open arm socket, about 30 MPa | +X wall added (closed socket). Hub now prints along the arm, with a flat back; holes shaped to need no support. |
| S4 | Drive shaft about 370 MPa | Third bearing in the right cheek, flange sunk under the motor; 60% power cap. The review's 330 MPa remains: watch the shaft. |
| S5 | Sensor is the end stop, 320 N | Printed stop on the left shelf catches the hub about 1 mm of button travel on. |
| A1 | Claw order did not assemble | Rewritten (steps 4, 5). |
| A2 | 1 mm walls round inserts | Hub radius 20.5; bracket half-height 15.5, frame inserts at 11.5. |
| A3 | Motor swap needs a strip-down | Two 3.5 mm key holes in the left cheek. Partly disagree that they suffice: the 10T (11.7 radius) covers the screws (8), so the drive shaft and 10T still come out; cheeks and arm stay on. 2.5 mm key. |
| A4 | Plate cannot be made; 1.8 mm thread | DXF exported from model.py. Screw length: step 7. |
| A5 | Cable route only words | Tie holes on hub and left cheek; hand swing (step 8). |
| A6 | One-screw parts can turn | Ridge on each lip; two guide ridges for the tensioner; thread locker. |
| A7 | Fits assumed | Coupon (step 1). |
| A8 | Wrist servo swap, about 14 screws | Not redesigned: spare jaws, lips and a centred servo. |
| M1 | SPECIMEN hinges instead of snapping | Disagree with the front tab: at FLOOR the claw points down and the SAMPLE's front face is on the TILES, so a tab at y 21 to 24 is 2 to 5 mm below them. Instead: lips reach 17 (were 6) forward, and two prongs on the claw base stand behind the SAMPLE, clear of the CLIP. See the recheck rows below. |
| M2 | Jaws may not touch (backlash) | Pads 17.5 (was 18.6); backlash 0.15 (was 0.6); port pairing. |
| M3 | 1.05 mm along the SAMPLE | Aim offset 12 mm, lips chamfered. WALL lift +0.47 in; start size unchanged. |
| M5 | Only the motor holds the arm at CHAMBER | Kept the Core Hex. With gravity helping, 30 N needs 60% of stall (the review's 70% leaves gravity out) and about 47 N stalls it. Measure the CLIP first; above 25 N, redesign for an owned HD Hex. |
| M6 | BASKET margins | 55 degrees: claw servo 0.7 in over the near lip (was 4 mm). The SAMPLE is still 0.4 in under the far lip, and lift spare stays 0.3 in. |
| S table | Head-on hit and side knock on jaws | Unchecked: jaw gears and servo gears have no strength figure. |

| Recheck: M1 against S-A | Do the prongs hold? | Both right, in turn (statics, friction 0.5 and 12 N a jaw, assumed). Before the SAMPLE lands on them the claw holds about 13 N at the pipe; after, about 32 N, because the turn must then centre above the prong tips. Upper faces now 1 mm behind (were 3; tip 1.3 degrees, was 4). Lower down they stay 3 behind, so a SAMPLE still low in the claw has room. **Test with a real CLIP.** |
| Recheck: M-A | Low SPECIMEN hits the pipe | Drive in at E_SNAP + 3.5. Confirmed: 3.0 hits when held 25 low, 3.5 does not. |
| Recheck: M-B | CLIP off centre | Prongs at 15 to 18.5: 2.3 a side. Not the 6 asked of a CLIP at the SAMPLE's edge (the prongs would miss the SAMPLE); past 2.3 a prong pushes on the CLIP's rear leg. |
| Recheck: M-C | Claw base touches at stop A | 1.2 mm chamfer on its back edge; 0.26 and 0.35 mm clear. |
| Recheck: S-B | Wrist pivot screw and insert | M4 x 12, head sunk 2.4 (1.6 proud), 6 mm insert filling the plate, tip flush at the servo. Review's figures: insert SF 1.8, screw 2.9. |
| Recheck: S5 | Stop and sensor body 0.07 apart | Stop face raised 0.6. |

| Robot: masses | Aluminium weighed as steel (11.02 kg) | `mass_g` on plate 425, 40T 69, extrusion 84, 10T 2, sensor 10, wrist horn 12, claw horn 5, pads 1.5 each. |
| Robot: parts list | One item two names; unpriced | Bought parts' names start with the price row. Pads are now the listed 0.8 mm neoprene (were 1 mm); GRIP and opening unchanged. Plate counts 0.76 of a sheet. |
| Robot: arm cable (ruling 11) | 750 loop too short | Two tie holes for the moving tie at Z 300; 620 free (step 8). The channel tie is the lift's. Cable not drawn. |
| Robot: slots J8, J9 (ruling 2) | Not in `cross_plate()` or the DXF | The lift's three slots copied into `cross_plate()` and the DXF (hooks X +/-74.5..77.9, Z 178..189; latch X -126.7..-123.3, Z 197.5..214.5). File the ends square. |
| Robot: CHAMBER (ruling 6) | Front wheels lift at about 21 N | Arm unchanged: snapping upward needs a new pose and end stop. Measure the CLIP first. |

Rechecked: all 21 poses; arm swings at four lifts; drive-in at CHAMBER, BASKET and WALL; snap, release and back-off; pickup with the SAMPLE up to 12 mm off along itself and 4 sideways. Hits: open jaws on the side decks at lift 2.5; prongs on the SAMPLE only if it is over 1 mm back at WALL (the intended push) or the claw is 6 mm low at FLOOR.
