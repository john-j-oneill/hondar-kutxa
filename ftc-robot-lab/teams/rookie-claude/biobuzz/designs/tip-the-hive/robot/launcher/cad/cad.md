# tip-the-hive: launcher

Two ribbed towers on the channel walls, a curved hood between them, and a 90 mm grip wheel with a printed inertia disc on one hex shaft, driven directly by a REV-41-1600 with no cartridge. **8 printed parts, 272 g, 9.5 h** (budget 350 g, 14 h). **15 screws** (14 M3x8, 1 M3x4 grub), **10 inserts** (budget 20 and 12).

**Print only from `robot/cad/print/`.** This module's own `print/` lacks the other modules' holes.

## Go together

Inserts first: 4 into the channel walls, 4 into the hood's ends, 2 into the right tower's outer face. The hub goes on the robot before the launcher.

| Step | Do | Screws |
|---|---|---|
| 1 | Cut the shaft to 129. Push it into the motor to 4 past the face and **tighten the set screw in the motor's round boss** (it is hidden after step 2). Label the motor FLY 1:1 | |
| 2 | Motor into the recess on the left tower's outer face, 38 mm flats front and back. 4 screws from the inside face, before the wheel | 4 M3x8 |
| 3 | Slide on the long spacer, then the wheel, **its round boss to the left** | |
| 4 | Press the 608 into the right tower from outside, up to its lip (2 stand proud) | |
| 5 | Stepped spacer on, thin end out. Tie bar and hood against the left tower, add the right tower | 4 M3x8 (hood, middle of the slots) |
| 6 | Disc on, small boss against the bearing. Push home. Drop the grub in through the hole in the rim and tighten it (it cuts its own thread) on a shaft flat | M3x4 grub |
| 7 | Guard | 2 M3x8 |
| 8 | Lower the towers over the channel walls. The left 2 screws face the hub (64 mm room): use a short L key. Motor lead: two ties through the left tower | 4 M3x8 |

## Fits and figures

- Wheel axis (Y -40, Z 277). Hood radius 106, 162 to 234 deg, exit 72 deg. Squeeze 13.9 on a 74.9 ball, 6.3 on a 67.3 (computed). Loosen 4 screws and slide the hood for radius 103.5 to 108.5.
- Motor face X -56.5 (2 deep recess), back X -146.5. Four M3 on the 32 circle, (Y, Z) = (+/-8, +/-13.9) from the axis (sourced); 4 mm of screw in the motor, 4 mm of PETG under each head.
- Shaft REV-41-1349, cut from 135 to 129: X -60.5 to 68.5. Hex socket ends 4.2 behind the face (sourced: REV model). Ratio 1:1.
- Wheel hub is off centre (sourced): left spacer 46.6 long, ending at X -3.7.
- What holds what: motor set screw holds the shaft; disc grub holds the disc; spacers hold wheel and bearing; the guard backs the disc up (2 mm).
- Holes: screw 3.4, head 6.4, insert 4.0, grub pilot 2.7, 608 pocket 22.1, hex 5.15 (spacers) and 5.1 (disc), spacer end 7.95 in the 608's 8.
- Print: towers inside face down, hood on one end, disc and guard outer face down. No supports.

## Towers: sway and the motor

**Motor screws.** At 30 g (assumed) a 340 g motor (assumed) pulls 118 N on each of two level screws, 8 MPa under the head. With four it is 67 N, 4.5 MPa, on a floor now 4 mm thick (was 2.8).

**Sway.** Modal model of the module (CalculiX; PETG 2000 MPa x 0.66 old, x 0.85 new for more infill; 340 g motor; screw seats held). The wheel runs at 37 to 45 Hz.

| | First two modes, Hz | With the wall faces also holding | Largest movement, 36 to 46 Hz (motor's back) |
|---|---|---|---|
| Before | 41, 46 | not run | 0.45 mm |
| Now | 51, 53 | 58, 80 | 0.08 mm (0.05 with walls) |

Movement assumes 3% damping and unbalance of 6 g mm (disc) and 26 g mm (wheel). What changed: towers 4 walls and 40% infill, a rib up each front edge (8 proud left, 4 right; adds about 5 Hz to the first mode), motor recessed with four screws. The margin is small: a print 30% softer puts the first mode near 42 Hz.

## Changed from interfaces.md

| Change | Why |
|---|---|
| **L1: the middle screw (Y -12, Z 176) is gone both sides**; (-12,150) and (-28,184) unchanged | Adds under 1 Hz in the model |
| Motor face X -56.5, not -58.5; shaft 129 | Four screws with no counterbore cavity on the bed face |
| 608 in the right tower, not a REV-41-1326 | The acetal bush would spin in PETG at motor speed |
| Hood: no straight lip, 105 wide; upper screws at 170 deg | Prints without support; stays inside Y -160 |
| Tie bar 10 x 8, trapped in pockets; disc X 60.5 to 68.5 | No screws; clears the 608 |

## Measure before printing

Shaft depth in the no-cartridge motor (push by hand; REV's model has no pinion), wheel hub depths, 608, motor plug and bent lead (21 to the left sign).

## Still worries me

- Sway margin, above. Spin up on the bench from 2000 to 3000 rpm with a finger on a tower before trusting it.
- The stepped spacer's end has a 1 mm wall round the hex. Print it first and try it in a 608.
- Nothing above the channel walls centres the ball except the towers, 105 apart.

## Review findings

| Finding | Did | Still open |
|---|---|---|
| Joining: upper guard insert sat in a lightening hole | 10 mm boss added there on the right tower | |
| Assembly 1: disc insert cannot go in | Insert deleted; grub cuts a 2.7 pilot, hub hole moved so the 3.4 access hole misses the web | |
| Measured: grip wheel hub, 9 of play | Boss turned left, spacer lengthened to it | |
| Measured: hex socket depth | Shaft cut to 129, 4 past the face | Check by hand |
| Mechanism 2: towers sway | Ribs, stiffer print, table above | Bench test |
| Mechanism 4, structures 6: two level screws | Four screws | |
| Mechanism 5: thin sleeve | Kept. At 30 N it sees 0.5 MPa between shaft and bearing, and cannot escape if it cracks | Fit |
| Structures 7: tie bar | 10 x 8 (29 to about 13 MPa when lifted by it) | |
| Assembly 8: tool access | Order above; screws go in before what would cover them | |
| Assembly 7: time | 3 inserts fewer; motor labelled in step 1 | |
| Joining: flywheel motor over the hub | Hub first, launcher after | |
| Mechanism 1: gate closes on the next small ball | No CAD change: a fixed step that moves the ball 60 mm (about 120 mm of belt), `software.md` | |
| Rules G409: hood mouth can hold a dropped POLLEN | Not covered: it is the shot path | Drivers stay out from under a tipping HIVE |
| Pose "ball at wheel" | `robot.json` now opens the gate. The `OK` for ball and finger is for this module's own check | |
