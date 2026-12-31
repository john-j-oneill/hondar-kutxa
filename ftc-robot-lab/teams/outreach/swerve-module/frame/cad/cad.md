# The frame: four modules joined, electronics on the inside

400 x 400 mm, 145.8 high (the modules set the height), frame parts from z 15. Printed: **side** x4 (one solid, turned), **corner key** x4, **battery cradle** x1. 1022 g and 35.5 h by PrusaSlicer (side 220 g, 7.4 h; cradle 121 g, 5.2 h; key 5 g). Files: `frame.py` (sizes, printed parts), `model.py` (bought parts, modules, wiring, poses; `python3 model.py` prints the cable list), `strength.py`. Nothing has been printed; the module's three test prints are assumed to pass.

**Why 400:** the side part is W - 156 = 244 long (256 bed), and its 188 bay takes the 143 Control Hub, or battery and switch. 432.2 allowed.

**A side** is a 12 x 103 box wall (slicer: 4 perimeters, 15 %) with a fin for zip ties, and two end plates that run along the next module's face to its inner corner. It carries ledges 0 and 1 of one module and 2 and 3 of the next, made from the module's `printed.ledge(i)` (same seats, notches, inserts; checked to 0 mm3). Ledge 0 is on a hook from the end plate, under the servo ledge and up between it and the flange column. Every module still lifts straight out. Corners butt; a bow-tie key drops in over the joint (no order trap, unlike tongues on the sides themselves).

**M3 pattern** (every side the same): columns 0, +-32, +-64 from the middle, z 23.5 / 67.5 / 111.5, plus the Servo Hub's 76.2 x 38.1. Inserts sit 1 mm under the face. Two more on each end plate.
**Which side:** right Control Hub (USB up, motor/XT30 end to the back), left Servo Hub (competition: Expansion Hub), back cradle, front empty for a face or intake (an intake needs a new front part: the wall is the structure).

## Goes together
1. Print. Set inserts: 4 ledges x 4 sides (the module's list), 2 key holes per side, then by role: right 4, left 4, back 4.
2. Stand the four sides in a square on a flat table, drop the keys in, 8 x M3 x 8.
3. Snap the switch into the cradle. Hook the cradle's two tongues into the back fin, 4 x M3 x 8 countersunk (lower two through the front holes).
4. Hubs: Control Hub 4 x M3 x 16; Servo Hub 4 x M3 x 25 with washers. Keys reach from across the open middle.
5. Lower each module in, 4 x M3 x 12 each (module's list).
6. Cables along the wall tops, zip-tied through the fin windows; battery in until the catch clicks.

Threadlocker in every insert. Fasteners added by the frame: M3 x 8 SHCS 8, M3 x 8 CSK 4, M3 x 16 4, M3 x 25 4, washers 4, inserts 20.
**Module swap:** unplug 4 cables, 4 screws, lift. **Battery:** pull the catch back, lift the pack.

## Fits (mm)
Module to end plate 0.2 (assumed). Bow tie 0.2 a side (measured dovetail). Insert 4.2 x 7 (measured); level holes have a 45 degree roof. M3 clear 3.4, switch cut 27.5 x 10.6 (product page), battery 0.25 a side: all assumed or unmeasured; test print the switch cut and the bow tie.

## How it was checked
`cad.py`: module 0 is the whole real module (wheel every 45 deg, belts at both ends, lifted 20 / 60 / 130); modules 1 to 3 are its real deck, motor and tyre. All corners are the same solids turned. No supports wanted (the script flags the cradle, 128 mm2, and slices it with them): what the script counts as flat undersides are short bridges (cradle: the 27.5 switch cut; keys and sides: small).

## Cables (route + 50 slack, mm; FL, FR, BR, BL)
| Cable | to | lengths |
|---|---|---|
| motor power | Control Hub motor 0-3 | 921, 531, 525, 915 |
| encoder | Control Hub encoder 0-3 | 909, 518, 512, 902 |
| servo lead | Servo Hub 0-3 | 550, 940, 718, 328 |
| AS5600 (soldered REV sensor cable) | Control Hub I2C 0-3 | 721, 331, 565, 955 |
| switch XT30 / Servo Hub power XT30 / RS485 | Control Hub / CH second XT30 / CH | 440 / 915 / 1059 |

Stock lengths, port positions on the Servo Hub, the second XT30 as its supply and I2C bus 0 sharing with the IMU are **assumed**: check before buying.

## Measure before printing
Control and Expansion Hub flange thickness (9.6); Servo Hub size, hole depth (18.3 through assumed) and port ends; battery size and lead exit; switch cut and lead bend; fuse holder; every plug with its bend (25 to 30 assumed); all cable lengths.

## Strength (`strength.py`, 50 along layers, 30 across, assumed)
Screws' inserts 2.8 to 3.2 (second-hand pull-out), ledges pulled up 3.2 or more, pushed sideways 2.4 or more (1 to 3), side walls 10 or more, key 5.4, battery catch 3.6. F1: axis tilt under 30 N **0.09 deg** (frame only). One wheel off the floor: it stands 9.6 mm up before the frame gives, axes 0.85 deg.

**Under 1.3**
- **Ledge 0 post: 0.27 along x, 0.64 along y** if one lug load of 460 N went into it alone. It is 6.6 thick between the module's column and servo ledge. It is soft (99 N/mm in x), so ledges 1 to 3 take the load first: 6.2 and 2.5 at 0.2 mm notch misfit (assumed).
- Flange screw stays closed: 1.19 at 421 N on an assumed 500 N preload (the module's own figure). Re-tighten after the first runs.
- 2,000 N on a corner: lugs 4 x 460 against 1,414 a way is 1.30. If flange 1 alone bore on its end plate, 1.24.

## Still worries me
- No FEM. PETG creeps: hook and screws.
- A 2,000 N hit relies on the lugs or on the flanges bearing across 0.3 of air.
- Long cables, to 1.06 m. Hubs and plugs reach 67 in from the edge, more than S7's 25 (middle still 266 square).
- Open bottom and top: fingers and belts.
- The cradle's finger and the 2.4 walls of the switch bay are the things a child can break (the cradle is one small reprint).
