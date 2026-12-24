# tip-the-hive: intake and ramp

Nose to gate: flap roller, 85 mm channel, floor lip, belt on a bed with a tensioner, sprung plate with entry ramp, servo gate, intake motor and drive, side plate pieces, braces, bench feet. 44 printed parts (two are the fit coupons), **1.40 kg, 49.6 h** (`scripts/cad.py`; PETG mostly, 0.15 kg TPU). 0 problems; 13 "squeeze" notes, all soft parts against balls. A pass means the solids fit, not that it feeds.

**Print the two fit coupons first** (608 press 22.1, rod bore 8.15, TPU press 7.8, hex 5.15, insert 4.0, screw 3.4, head 6.4, shaft hole, tab slot). Change the constants if one is wrong.

## Go together (inserts first; 608s into walls and plates)

| Step | Do | Screws |
|---|---|---|
| 1 | Each wall: front to rear with the splice; all three braces (heads inside the channel, do before the bed). Right wall: press the motor shaft cup into its 608, then into the wall | 4 M3x8, 6 M3x12 |
| 2 | Left wall: lower and idler rods, one shim each side of each idler bearing; upper rod and sleeve, grub on its flat; floor lip tabs; bed; belt round all | 1 M3x4 grub |
| 3 | Plate tabs into slots, close with the right wall, bed from outside. Glue (CA) the entry ramp on the plate. Band pegs, bands | 6 M3x12, 4 M3x8 |
| 4 | Servo into bracket, bracket on left wall, horn on servo, finger on horn | 6 M3x8 (+ horn screw) |
| 5 | Motor on mount. Hex shaft, gear-pulley (round belt looped on it), mount to wall with the shaft end in the cup. Upper gear, grub | 2 M3x8, 2 M3x30, grub |
| 6 | Rear side plates onto the high braces (right one slides over the motor), motor guard | 4 M3x12, 2 M3x8 |
| 7 | Flap rod into left front plate. Thread: 1-groove spacer, roller, 2-groove spacer, pulley (grub), 3-groove spacer. Loop the belt. Right front plate on | grub |
| 8 | Front plates onto the nose and low braces, lap to rear. Feet, screw to a board | 8 M3x12, 4 M3x8, 8 M3x12 |

The rod cannot slide out: both plates keep a 2 mm end wall behind the 608. File only three short flats (under the grubs).
**Belt tension:** move both idler shims below the bearing (slack), middle, or both above (tight). **Change belt, shims or motor:** guard off, right plates' screws out (4 high-brace and lap, 4 nose and low), then 3 bed screws, 2 M3x30, the gear: the right wall comes off with its braces.
**Carry it by the channel walls, never by the flap rod.**

## Fits, ratios, buy

- REV-41-1600, 5:1 (REV-41-1603). Gears module 1.5, 20:40. Belt about 0.7 m/s, flaps about 380 rpm (from 6000 rpm free speed, assumed).
- Flat belt 2 mm TPU, 609 mm inside on the idler at middle: **print scaled 99.3%** (strain 0.5 to 0.96% over the three shim settings, computed).
- Round belt 5 mm PU, about 780 mm, welded; its strands run 2.9 degrees skew to reach the flap pulley.
- Every driven part: gear-pulley on the hex shaft, held between wall and motor boss; finger screwed to the horn; upper sleeve and gear and flap pulley on grubs; flap roller pressed on, held by spacers.
- Buy: 9 x 608 (walmart-15065414976), 8 mm rod 2 x 407 (walmart-14691867887), round belt (walmart-6740950971), 65 M3 inserts (walmart-14560424380), M3 x8 and x12 (ebay-168480201567, check counts). To choose: 2 M3x30, 3 M3x4 grubs, 4 #32 rubber bands (about 0.3 N each, assumed). Kit: motor, hex shaft, servo and its horn.

## Changed from the concept

NECTAR bar gone and channel 85 mm (G408); flaps 92 mm dia on a bare 8 mm rod, axis 82 high and 188 forward; motor shaft carries gear and pulley (no stub shaft); upper roller 3.5 mm down the ramp; plate ends in two rails; finger swings 75 degrees; 9 bearings instead of bushings; a tensioner. Nose to the layout's rear is 448 mm.

## Measure before printing

POLLEN size, squash, weight; NECTAR (must be over 87). FLOWER ring diameters and thickness; pipes are **not modelled**. **Servo horn** (assumed 22 dia, 3 thick, two M3 holes on 15 mm) and servo ears, shaft offset. Motor hex socket depth, connector length (face holes are from the drawing). Rod, 608s, inserts. Hood, flywheel, hub, switch are keep-outs from `layout.json`.

## Fix round

| Finding | Did | Still open |
|---|---|---|
| S1 finger screw drops through | Bolted to the servo horn, 2 screws, 4.8 mm under each head | Horn size assumed |
| S2, M1 lower rod melts PETG | 608 both ends; fits, 1.0 mm above TILES, pocket open below. Idler on 608s with shims (not MR128: brief-10) | Tension untested |
| M2 no funnel | Lead-in 8 x 10 mm: catches +/-13 (large), +/-17 (small). Not the 30 mm one: it would let NECTAR wedge | NECTAR noses in to the corners; 87.6 one touches at 14 degrees, could stick if driven hard |
| M3 square plate edge | 19 degree entry ramp over 42 mm; #32 bands named | Band force to test |
| M4 pulley hits FLOWER ring | Pulley 16 mm further out, motor unmoved, belt skewed; checked ring +/-13 sideways: clear | Skew untested; rod 4 mm under the ring, field tolerance is 25 |
| M5 small ball wedges at gate | Tip to x -12, opens 75 degrees | |
| M6 small ball light at flywheel | Not changed: wheel and hood are the launcher's | **Launcher:** wheel and hood 3 mm closer, test both sizes |
| S3, S5 no path to drive base, one front brace | Third (nose) brace. Drive base bolts to the foot inserts: two M3 pairs per plate | Drive base not drawn; omni and motor holes not made |
| S4 rod bends | Lift rule above | 8 mm kept |
| S6 D flats | Round bores, M3 grubs on flats at gear, sleeve, pulley; TPU roller is a press fit | Roller may slip in a jam |
| A1 rod not captive | Disagree: model is solid from 165.6 to 167.6 behind the bearing (point test at 166.8); rod ends at 165 | |
| A2, A8 order, labels, screws | Table above; cut L/R and names; spacers grooved. Shims are identical on purpose | |
| A3 filing | Three short flats only | |
| A4 coupon | Added | Not printed |
| A5 thin bed | 9 mm at the screws, 2.2 mm each side | |
| A6 belt and motor changes | Tensioner; procedure above | Right wall still comes off |
| A7 cables, motor end | Guard over the motor end; tie holes in high braces and rear plates | Motor lead must cross to the hub on the drive base |

**Worries:** getting hold of a ball at an 85 mm mouth; 1 to 2 mm under the middle ring and over the fourth ball; a 6 h TPU belt and friction drive on printed rollers; motor stall on a held ball.
