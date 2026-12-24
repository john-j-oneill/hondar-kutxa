# Structures review: whole robot

Hand calculations, a beam model and CalculiX. Robot about 11 kg (partly guessed masses; they do not change any finding). Hit loads are assumed: 600 N is the drive designer's figure, and two robots closing at 2 m/s could give 1 to 2 kN.

## Findings, worst first

### 1. Drive axles bend in an ordinary hit (drive)

**Checked.** 5 mm hex: section modulus 13.0 mm3 (across corners), wheel centre at |X| 203.4, bearing boss ends at 188. At 400 MPa: first yield at 339 N, so the designer's figure is right. It is the best case: an acetal bush carries its load inside its end. With support at mid-barrel (arm 19.9) it is 262 N; annealed SUS303 (240 MPa assumed) gives 160 to 200 N. A clear set needs about 1.3 times first yield. A 16 mm drop on one wheel is 510 N.

**Fix: put the hub on the outer side of the wheel web, and take the bearing into the inner recess.** No new parts.
- Hub body 16 max radius fits the 37.2 recess. Its outer face is at |X| 217.4, inside the wheel (222), so width is unchanged.
- M4x18 from the inner face of the web (heads 193.4 to 197.4, radius 7.8 to 14.8).
- Outer plate boss: 24 dia up to |X| 193, then 14.5 dia to 196 (clears the screw heads, inside the 14 bore region). Long bearing REV-41-1329 seated at 187 to 196, flange inward, put in from the 177 face through a 13.2 bore.
- Axles about 70 to 73 mm, still from 90 mm stock. Rear collar needs a printed spacer to the bearing flange.

| | arm, mm | yield at 400 MPa | yield at 240 MPa |
|---|---|---|---|
| Now (support at bush end / mid) | 15.4 / 19.9 | 339 / 262 N | 203 / 157 N |
| Hub outboard (end / mid) | 7.4 / 11.9 | 704 / 438 N | 420 / 262 N |

Outer bearing load also falls (about 1.8 F to 1.3 F). Boss stress at 700 N is about 12 MPa.

**Cost.** Build order changes: pinch the hub on the shaft end, slide the wheel on from the inner end, screw it on from inside, then fit the cartridge. A wheel change means pulling the axle. Check the pinch screw with the real wheel. It still bends in a kN hit, so carry four built cartridges.

**Rejected.** A tube over the shaft: the peak moment is at the bearing mouth, and the bore is 5 hex. An outer support beyond the wheel: 3 mm plate plus clearance both sides takes 17.48 in to about 17.8 in and needs a new arm round each wheel. A bigger shaft: no hub or bearing for one has sizes in `inventory/`.

### 2. Side hit on a front wheel: one screw holds the front half (drive)

Nothing ties the two front plates together low down. Each is a cantilever from the middle cross rail. The side rail bridges the half-lap and is what saves it.

FEM (both right inner plates and side rail, screw patches tied, rail-end faces clamped, E 2000 MPa solid PETG, 149k nodes; 8 to 5 mm mesh moved deflection 1.5% and p99 stress under 10%), 600 N inward at the front outer plate:

| | tip moves | p99 von Mises at the lap |
|---|---|---|
| side rail on | 27 mm | 43 MPa |
| side rail off | 85 mm | 118 MPa |

Beam model with rail: screw at Y 70 carries 2.3 kN in tension (FEM 2.2 kN). Its head sits on PETG (14.7 mm2, about 150 MPa) with 6 mm under it, so it sinks or pulls through, and the slot nut (1.2 mm aluminium lips) is near its limit too. Once it gives, the lap goes toward the "off" row: break at about 250 N. With it holding, the margin at 600 N is only about 1.1. The cad.md figure of 14 MPa does not include the root at Y -12 to 5.

**Fix.** Under the side-rail screws at Y 30 and 70: 9 mm washers (already used in the launcher) in a 9.4 counterbore 3 deep, not 6.4 x 6 (40 MPa under the washer). Add a second screw and nut 12 mm from Y 70 (needs a hump on the plate top). Print the front plates solid from Y -30 to 40. Not re-run in FEM.

### 3. Cross-rail end screws are both at the bottom of the rail (drive)

Both M3 are at Z 78.7, 2.5 mm above the rail's lower edge (76.2). A side hit at axle height (Z 48) rolls the side plate about that edge: moment 28 F, held on a 2.5 mm arm. At 200 N that is about 2.2 kN over two screws, against about 700 N per head before PETG crushes (hand bound; the brace and side rail take some, and the FEM above clamps this joint, so it is optimistic). The same two screws, 10 mm apart, also carry frame twist: friction holds about 1.9 Nm (assumed 800 N clamp), less than the 3 Nm per rail needed to lift a wheel, and the 3.4 holes then allow about 1.6 degrees of slop.

**Fix.** Use all four corner holes of the extrusion: two more M3x16 per rail end at Z 88.7 (the side rail covers the counterbores; fit cross rails first). Raise the front plate's tongue from Z 86 to 91. The arm goes from 2.5 to 12.5 mm.

### 4. Flywheel motors shake on their plates near shooting speed (launcher)

Each motor (about 0.4 kg) hangs 100 mm outboard of a 6 mm plate on four standoffs. Modal FEM (side plates, channel, lid, motor plates, lumped wheels and motors; fixed at the four foot screws; 14 and 9 mm meshes agree within 1%): 25, 34, **38, 53, 56 Hz**. The last four are mainly motor motion. The flywheel turns at 40 to 67 Hz, and 2370 rpm is 39.5 Hz. Joints are modelled bonded and solid, so real modes are probably lower: treat this as "resonance likely between 25 and 55 Hz", not exact values. Unbalance is small (about 4 to 11 N for 0.3 mm on 0.2 kg, assumed), but with little damping it can loosen the motor-plate screws, move the 30T/60T mesh and scatter shot speed.

**Fix.** A printed V-brace from each motor body (clamp ring near |X| 150) down to two points on the side plate. In a rough model (straight legs, 12 mm mesh, some bad elements dropped) the motor nodding modes in 30 to 60 Hz went away; side-to-side sway modes at 51 and 64 Hz remained, which wheel unbalance drives weakly. Test first: spin up slowly from 1500 to 4000 rpm with a phone accelerometer on a motor.

### 5. Hub ends and XT30 plugs are the rearmost things above the wheels (drive)

The REV hubs end at Y -215, the same plane as the wheels, at |X| 161 to 190 and Z 104 to 207. The XT30 and motor plug space is at Y -211.5 to -197.5, out to |X| 210. The rear plate covers only |X| 155 to 161, and the signs only cover the sides. Anything taller than 96 mm backing into the robot lands on a hub end or plug: a dead hub or lost power ends the match.

**Fix.** Move both hubs 10 mm forward (move the lead holes with them) and add a 4 mm PETG end cap at Y -215 to -211, from the rear plate to the sign frame.

### 6. Cheek screws on the far side from a high side hit (intake, drive)

The brace passes a hit on one cheek to the other and pulls it outward. Its screws at Z 80 then have a 10 mm arm to the cheek's lower edge. At 300 N on one side at Z 200, shared equally (assumed): about 2 kN over three inserts, 650 N each, at their 600 to 800 N pull-out.

**Fix.** A second row of three M3 at Z 98 (Y 115, 150, 190); the plate reaches Z 106 there, and the chain starts at Z 114. Outward arm 28 mm, about 230 N each. Keep the Z 80 row for the other direction.

## Checked, no change needed

- **Four wheels on the floor:** one lifts at about 3.5 mm out of plane (agrees with the designer's 860 Nm/rad). Fine on tiles, provided finding 3 is fixed so the joint does not slip and walk.
- **Launcher feet:** one M3x12 into each 4 mm insert; about 200 N per screw in a 600 N hit. Across the robot (X) the feet are held only by friction in the rail slot (about 500 N against about 270 N needed, assumed), so tighten them and mark them.
- **Stalls:** drive chain about 140 N, intake chain about 200 N, hex torsion about 90 MPa. All hold.
- **Front hit on cheeks and brace:** about 500 N shear per end screw at 600 N. Marginal but not first to go.
- **Lifting** by the brace and rear plates: small loads.
- **A fall off a table** (about 0.75 m) is not survivable for the axles and was not calculated.

## What is hit first

| Side | Outermost |
|---|---|
| Front | Fingers Y 234 (soft); cheeks, brace, blocks 215; front wheels 213 |
| Back | Rear wheels, rails, rear plates, hubs, camera post -215; signs -214.5 |
| Left, right | Wheels 222 (Z to 96); signs 218 (rear half, Z 120 to 192); then outer plates 189, chain guard 184, flywheel motors 185 (Z 313 to 357) |

**Weakest part:** a drive axle, radial hit on one wheel: yields at 260 to 340 N against 510 N from a 16 mm drop (safety factor 0.5 to 0.7).

**How sure:** high for the axle; the steel's yield strength matters most. Medium for findings 2 and 3 (screw and contact behaviour is simplified). Low to medium for the exact frequencies in 4.

**Break test:** clamp one outer plate with bearing and axle, hang weights at the wheel-centre position (15.4 mm out), and unload every 5 kg to find where it stays bent. Predicted 27 to 35 kg (16 to 21 kg if the steel is annealed).
