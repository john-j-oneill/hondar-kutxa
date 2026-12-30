# ring-drive-axis-sensor: the module in CAD

Frame ledge to wheel: 17 printed parts, 4 ledge blocks (field parts, ours to invent: one M3 insert each), every bought part, fastener and cable. 99.9 x 99.9 in plan, 145.8 high, 10 under everything but the wheel. **The three test prints are assumed to pass, as the coach said. Nothing has been printed.**

Files: `model.py` (assembly, poses), `printed.py`, `gears.py`, `layout.py` (sizes and fits), `check_gears.py`, `check_assembly.py`. `scripts/cad.py` needs a `printer.json` that teams/outreach lacks; it was run through a wrapper supplying a 256 mm bed (requirement P2). Its `grid` infill can't slice at 100%, so the slices were redone with `rectilinear` through its own slicer function: **328 g, 15.8 h** (deck 5.7, fork 3.2, tyre 1.7).

## Goes together
1. Cut 5 shafts (core 45, side 27, axle 40.7, jack 68.5, motor 19). Set 11 inserts. Print the ring with a pause at **16.0** (6003 in, 0.4 under the lip).
2. Fork on the bench: core; 608 A from above, 608 B from the side; wheel, axle, set screw; crown pinion, side shaft, pod pinion; ring and 1.2 spacer down the neck.
3. Deck on the bench: two 6003s and spacer; jack 608s, gear, shaft, jack pulley and its set screw. Deck down on the neck.
4. Clutch pulley and pinch screw; magnet; motor; servo, horn, pulley; belts and tension; sensor bridge; cables. Drop into the ledges, four screws.

The pinch screw key reaches only with the wheel turned to 105, 180, 225 to 285, or 345 deg. Set the clutch to slip at 5.8 kg on the tyre's front tip (design).

## Gears and fits
| Mesh | Ratio | Profile shift | Backlash (at pitch circle) |
|---|---|---|---|
| Jack 19 to ring 34, m1.25 | 1.79 | 0 | `BL_JACK_RING` 0.15 |
| Ring 23 to pod pinion 16 | 0.70 | -0.064 / +0.064 | `BL_RING_POD` 0.15 |
| Pinion 13 to crown 27 | 2.08 | +0.24 (root kept deep) | `BL_CROWN` 0.30 |

Involute, tip relief 0.05. The crown is the envelope of its pinion swept through the mesh. Over a full tooth: no overlap, contact both ways (also with the wheel floated 0.10 either way). **Play at the wheel 1.71 deg, 0.90 at the tyre.** Steering has no gear; belt play 0.25 (assumed) is 1.5 deg.
Print fits: hex 5.08 (core 5.05), 0.8 reliefs, bearing seat +0.15, insert 4.2 x 7, M3 clear 3.4, journal 7.9, sleeve bore 5.9 (last three assumed).

## Changed from the concept
- From the test model: clamp slit, open screw-head notch, lug at the corner, hex reliefs, cone under the ring bearing.
- Flange 1 had no room for a ledge: screw at (95.3, 59.35), column rebuilt, ledge comes from +x. Flange 0: the servo-ledge tie moved past the servo's end, screw at (67.5, 6). Flanges 2, 3: back tie moved inward; flanges raised to 129.4, counterbored. Lugs clear the inserts.
- Motor screws at 105 and 285 (90 and 270 are not face holes).
- Drive belt 1 higher (the motor pulley's insert had no wall); jack pulley has a second flange.
- **One screw and one insert gone:** the jack gear sits blind on the shaft, held between shaft end and bearing. 15 screws, 11 inserts, 2 nylocks, 2 washers.
- Crown teeth radius 14.6 to 19.6 (13.9 to 19.9 undercut or came to a point). Shaft lengths as above. Arm faces and fork side bars trimmed; bearing B pocket closed; wires rerouted.

## Printing
Orientations are in `model.py` (`PRINTED`), as design.md: gears need nothing under their teeth. Supports: fork (neck flat, under one arm), deck (ledges, ribs, columns), ring (under the 34T floor), wheel hub (under the hub step). `cad.py` flags those as flat undersides; other small ones are screw-hole roofs and short steps. Elephant-foot chamfers on bed faces.

## Measure before printing
HD Hex socket depth (6 assumed), can and end-cap diameter and length, face holes, set screw. MG995 case, ears, holes, horn centre screw. Plugs and cable sizes. Bearings (OD, width). Magnet. Then coupons for gear backlash, GT2 groove, 7.9 journal, 5.9 bore.

## Still worries me
- Neck strength and clutch hold: assumed passed.
- **Flange 1's column** is new: about 34 MPa at 452 N (flange 2: 17; design said 30), across layers. Run frame test 3 on flange 1, not only 2.
- Fork to motor **0.26** at the short belt end; servo and ledges are tight too. A motor can over 38 AF hits.
- Flange 2 insert wall 0.8; sleeve wall 1.0.
- Crown accuracy, and its mesh depends on the wheel's float staying near 0.1.
