# Assembly review: known-spots-only arm, wrist and claw

## Sequence

1. Print a test coupon (hex bore, bearing seat, insert hole). Cut the plate. Cut the extrusion to 222.
2. Fit 27 inserts. Right cheek: motor (2 M3x10 from inside), tensioner (loose).
3. Left cheek: touch sensor.
4. Slide 7 nuts into the extrusion. Fit hub and wrist bracket. 40T to hub (3 M3x16).
5. Servo into frame (4 M3x8), frame to bracket (4 M3x8).
6. Claw bench: servo, horn (set servo closed first), driven jaw, idle jaw, lips.
7. Centre the wrist servo. **Horn onto the servo first**, slide the claw on from the front, then 4 horn screws, pivot screw, stop screw (see 1).
8. Pivot shaft, collars. Drive shaft through collars, bearing, spacers, 10T, into motor. Chain.
9. Cheeks to plate, plate to carriages, tension chain, cables.

## Findings, worst first

1. **The written claw order does not go together (measured).** cad.md puts the wrist horn on the right ear, then onto the servo. The horn boss overlaps the spline by 4 mm, so the claw must move sideways, and the other ear hits the bracket. Sliding it on with the horn already on the ear hits the servo from front or below. With the horn on the servo, the claw slides off and on from the front with no overlap. **Fix:** change step 4 of cad.md to the order in step 7 above, and add "power and centre both servos before fitting horns". No CAD change.
2. **Thin walls round inserts that carry load (measured).** The three sprocket inserts in the arm hub have 1.0 to 1.1 mm of plastic outside them and carry all the arm torque. The four servo-frame inserts in the wrist bracket have about 1.2 mm. A hot insert will bulge or split these. **Fix:** hub radius 19 to 20.5; bracket half-height 14 to 15.5, with those inserts at z ±11.5 (frame to match).
3. **A motor swap means stripping the drive (measured).** Both motor screw heads sit inside the right cheek, behind the 10T sprocket and chain. You must loosen the collars, pull the drive shaft, and drop chain and sprocket. Even then the left cheek is 39.5 mm from the heads: room for a short-leg L key only, with the plate limiting the swing. **Fix:** two 4 mm tool holes in the left cheek in line with the screws (about 1.4 mm wall to the bearing seat). Put the chain's master link where you can reach it.
4. **The cross plate has no way to be made, and its M4 screws barely bite (measured; bracket thickness assumed).** There is only the STEP model: no drawing, DXF or drill template, for a 305 x 233 x 3 mm plate with windows and 18 holes. M4x5 through 3.175 mm leaves 1.8 mm (about 2.5 turns) in the carriage, and these 8 screws hold the whole arm. **Fix:** export a 1:1 DXF, or print a flat hole template. Measure the real carriage, then use the longest M4 that does not touch the rail (M4x6 would pass a 2.5 mm bracket by 0.3 mm).
5. **The cable route is only words at the joints (judgment; 0.5 mm gap measured).** The hub and arm have no tie point. The text's "loop at the pivot" is not in the CAD, and the hub runs 0.5 mm from the left cheek while swinging about 140 degrees. A snagged servo lead stops the claw. **Fix:** add a tie-hole pair on the hub and one on the left cheek's front edge, route the leads outside that cheek, and swing by hand through -47 to +90 before powering.
6. **Parts on one screw will move (measured: one M3 each; effect is judgment).** Each jaw lip and the chain tensioner can swivel. The wrist pivot screw clamps the left ear across its 0.4 mm gap if tightened, and backs out if left loose. The idle jaw screw is the same with 0.3 mm. **Fix:** a 1 mm locating ridge on each lip and a guide slot or second screw for the tensioner; thread locker on both pivot screws, backed off until the joint turns freely (keep it off the PETG).
7. **Fits are all assumed and will print tight (judgment).** Hex bore 5.1, bearing seat 9.1 and insert hole 4.0 are stated, but none is tested. An undersize hub bore stops step 8 after an 83-minute print. **Fix:** print the coupon first and adjust the three constants.
8. **A wrist servo swap is about 14 screws (measured).** Its four screws face the bracket plate, so the claw (4 horn, pivot, stop) and then the frame (4) must come off before the 4 servo screws. The claw is likely to break first: a lip is 1 screw, the driven jaw 2 (claw off the arm for the driver), the idle jaw 1. **Fix:** print spare jaws and lips, and keep a second wrist servo already set to centre in a spare frame.

Checked and fine: the pivot and drive shafts slide in and are held by collars; sprocket screws can be reached by moving the arm (one only at +90, chain permitting); the tensioner screw clears the motor; every print fits the H2D.

**Verdict:** fixable. Finding 1 is a text change; 2 needs new prints of hub, bracket and frame.

**Worst step:** step 7, the claw onto the wrist, as cad.md writes it.

**Shopping list** (not in parts.csv; check the drawers for screws):
- 1/8 in 6061 plate (SpeedyMetals-2406); a second for the hooks and brackets
- Horns REV-41-1820 and 1828 (also missing from prices.csv)
- Touch sensor REV-31-1425 and its lead
- Core Hex motor and encoder extensions, about 1.2 m
- 36 in PWM cables, one 4-pack (all used, so buy a spare pack)
- M3 socket heads: x6 (10), x8 (22), x10 (9), x16 (3); 7 M3 nuts; 27 short M3 inserts; 8 M4 (length per finding 4)
- PETG, 244 g; #25 master link and chain breaker; thread locker

Already owned: shafts, bearings, collars, sprockets, chain, Core Hex, servos, extrusion.

**Print time:** 9.4 h for 14 parts (PrusaSlicer, from report.json; not Bambu's slicer). Longest part 97 min.
