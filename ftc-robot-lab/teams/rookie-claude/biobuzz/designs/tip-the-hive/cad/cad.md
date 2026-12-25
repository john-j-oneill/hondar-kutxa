# tip-the-hive: intake and ramp

**Print only from `robot/cad/print/`.** The files in this folder's `print/` have no launcher or drive holes.

Nose to gate: flap roller, 85 mm channel, floor lip, belt on a bed with a tensioner, sprung plate with entry ramp, servo gate, intake motor and drive, side plate pieces, braces, bench feet (bench only). 44 printed parts (two are fit coupons), **1.40 kg, 49.3 h** (`scripts/cad.py`: 0 problems; the "squeeze" notes are soft parts against balls). A pass means the solids fit, not that it feeds.

**Print the two fit coupons first** (608 press 22.1, rod 8.15, TPU press 7.8, hex 5.15, insert 4.0, self-tap pilot 2.7, screw 3.4, head 6.4, shaft hole, tab slot).

## Go together (inserts first; 608s into walls and plates)

| Step | Do | Screws |
|---|---|---|
| 1 | Each wall: front to rear with the splice; three braces (heads inside the channel, before the bed). Right wall: motor shaft cup into its 608, then into the wall | 4 M3x8, 6 M3x12 |
| 2 | Left wall: lower and idler rods, one shim each side of each idler bearing; upper rod and sleeve, grub on its flat; floor lip tabs; bed; belt round all | 1 grub |
| 3 | Plate tabs into slots, close with the right wall, bed from outside. Glue (CA) the entry ramp on the plate. Band pegs (they cut their own thread), bands | 4 M3x12, 4 M3x8 |
| 4 | Servo into bracket, two screws on a diagonal; bracket on left wall; metal arm on the spline, pointing left-right, with its centre screw; finger on the arm | 6 M3x8 |
| 5 | **Motor:** shaft (cut to 40) into the socket, tighten the set screw in the boss now (hidden later). Motor on mount. Gear-pulley on the shaft with the round belt looped on it. Mount to wall, shaft end into the cup. Upper gear, grub | 2 M3x8, 2 M3x30, 1 grub |
| 6 | Rear side plates onto the high braces (right one slides over the motor). **Plug in the motor leads, then** fit the guard (no inserts) | 4 M3x12, 2 M3x8 |
| 7 | Flap rod into left front plate. Thread: 1-groove spacer, roller, 2-groove spacer, pulley (grub), 3-groove spacer. Loop the belt. Right front plate on | 1 grub |
| 8 | Front plates onto the nose and low braces, lap to rear. For the bench: feet, screwed to a board | 8 M3x12, 4 M3x8, (8 M3x12) |

**Belt tension:** both idler shims below the bearing (slack), middle, or above (tight). **Change belt, shims or motor:** guard off, right plates' screws out, 2 bed screws, 2 M3x30, the gear; the right wall comes off with its braces. That is not a between-match job (on the robot more comes off first): pack a spare flat belt and weld the round belt in place. **Carry it by the channel walls, never by the flap rod.**

## Fits, drive, buy

- REV-41-1600 with 5:1 (REV-41-1603). Gears module 1.5, 20:40. Belt about 0.8 m/s, flaps (80 across) about 380 rpm (6000 rpm free speed, assumed).
- What turns and what holds it: shaft turned by the motor's hex socket (8 mm in), held by the boss set screw, far end in a 608 through the printed cup; gear-pulley between cup and boss; finger screwed to the metal arm, arm on the spline; upper sleeve, gear and flap pulley on grubs on filed flats; flap roller pressed on, held by spacers.
- Flat belt 2 mm TPU, 609 mm inside: **print scaled 99.3%**. Round belt 5 mm PU, about 780 mm, welded.
- Holes: motor on two face screws (90 and 270 deg, socket measured), M3 6.2 deep into 7. Servo 4.5 ear holes at 34.8 and 14.7 from the spline (measured). Arm threads 8 each side (measured). 608 and flap holes are ours.
- Buy: REV-41-1820 arm ($7.75), 9 x 608, 8 mm rod 2 x 407, round belt, **57 inserts** (was 65), M3x8 and x12, 2 M3x30, 3 M3x4 grubs, 4 #32 bands. 56 screws on the robot (was 58). No plastic horn.

## Mouth: NECTAR first (computed)

The throat (85 wide) is where a NECTAR stops; the flare is ahead of it, so it does not let one further in. Flaps cut from 92 to 80 across.

| | NECTAR stops, centre Y (87.6 / 91.4) | Flap overlap on it | Catches off centre (large / small POLLEN) | Front of robot |
|---|---|---|---|---|
| Before | 233 / 239 | 31 / 29 mm | 13 / 17 mm | Y 232 |
| Now | 242.6 / 248.8 | **17 / 15 mm** | 12 / 16 mm | Y 238 |

Flaps still touch a NECTAR; only a throat far further out, or flaps too short to meet a POLLEN early, would stop that. They now first meet a floor POLLEN at Y 244 / 251 (was 251 / 259) and still overlap it 7 mm or more 40 mm up the ramp. A wider flare (driving review asked about 30 mm) needs a thicker wall. Test a NECTAR and the FLOWER with the new flaps.

## Measure before printing

POLLEN and NECTAR size; FLOWER rings (pipes not modelled); **motor plugs with the lead bent** (20 mm allowed behind the motor, size in no file); hub and boss clearance of the arm on the spline (0.7 computed).

## Review findings

| Finding | Did | Still open |
|---|---|---|
| Servo could not be screwed on (measured.md) | Real ears; 2 screws on a diagonal through the 4.5 holes | |
| Unmeasured horn; finger could snap (structures 5) | REV-41-1820 metal arm. Finger 10 wide x 5: about 19 MPa at 2 Nm stall (assumed), was 50. Wall slot now open at the top | Left wall lower by the gate (h 33 from the belt) |
| Hex socket depth | Shaft ends 4 past the face, 40 long; set screw named | |
| Motor plugs under guard | Guard 8 to 20 behind the motor, outer face X 203 | Try a real plug |
| Motor on two screws (structures 6, mechanism 4) | **Kept two:** mine are one above the other, not level. 400 g motor at 30 g (assumed): 170 N on the top screw, 11 MPa under its head, 5 MPa shear in the floor; sideways shock 135 N each. PETG about 50 MPa | |
| NECTAR at the mouth, G408 (rules 3) | Table above; no cross bar (it would hit stacked POLLEN at the FLOWER) | Flaps still overlap 15 to 17; test |
| 5th ball under flaps (rules 4) | No sensor (coach). Smaller flaps overlap it 6 mm less (20 to 25) | Driver; short reverse pulses (software) |
| Mouth too narrow to line up (driving 1) | Catch about as before (1 mm less each side); NECTAR came first | Practice |
| Too long to build (assembly 7) | Removed 2 bed screws and 8 inserts (bed, band pegs, guard); no horn to measure or drill | Printing and steps much the same |
| Belt or motor change (assembly 2, driving 5) | Spare belt, weld in place | Right wall still comes off |
| Wrong print folder (assembly 3) | Note at top | |
| Pose with plate up, gate open | `launching` kept | |
| Servo legality (rules 8) | Not a design change | Coach: bring REV's spec sheet |

Joint positions in `interfaces.md` are unchanged. Nose is 6 mm longer (Y 238). Bench feet stay as bench parts; their inserts carry the drive.
