# tip-the-hive: module interfaces

mm; X right, Y forward, Z up. **M** measured from stage 4 CAD, **S** sourced, **A** assumed (every new position here is A unless marked; "checked" = rough envelopes tried against the intake CAD, not a module's real parts).
Ramp points are (s, h): s up the belt, h off it. Y = 135.53 - 0.8090 s + 0.5878 h; Z = 16.85 + 0.5878 s + 0.8090 h (M).

## 1. Modules

| Module (pose names) | Job | Owns | Space |
|---|---|---|---|
| **intake** (finished, `../cad`) | Nose to gate | All of stage 4: channel walls, side plates, 6 braces, rollers, belt, plate, gate, finger, servo and horn, intake motor, gears, round belt, motor guard, their screws, bearings, bands. Feet and coupons are dropped | M: X -167.6..191, Y -175..232, Z 1..244 |
| **launcher** (`idle`, `ball at wheel`, `ball mid hood`, `ball at exit`) | Gate exit to hood exit | Two towers, hood, flywheel wheel, hex shaft, spacers, right bearing, flywheel motor and its face screws, disc, disc guard, tie bar, the 6 wall screws | X -149..73, Y -160..8, Z 141..330. Below Z 229 only the towers (\|X\| 52.5..58.5) and the hood (\|X\| <= 52.5, Y < -100) |
| **drive** (`rest`) | Base, power, signs | Drive rails, motors, drive wheels and tyres, omni wheels, front axle blocks, all drive and omni shafts and bearings, cross beams, battery deck, stop and strap, battery, hub and tray, switch and bracket, sign carriers, 4 sign plates and numbers, all cables and ties, screws and inserts for its joints | \|X\| <= 196, Y -214..140, Z 0..212, outside intake solids |

Shape rules (checked clear): drive parts under the ramp (\|X\| < 150) stay at Z 60..95; hub and tray X -157.6..-122, Y -70..100, Z 80..212.

## 2. Joints (load path: flywheel > towers > channel walls > 6 braces > side plates > rails and blocks > wheels)

"Seat" is where the screw head bears. Every insert is M3, hole 4.0.

| Joint | Parts | Screws | Centres | Direction, insert | Seat |
|---|---|---|---|---|---|
| L1 | each tower to `channel wall rear` | 3 M3x8 per side | (Y, Z) = (-12,150), (-12,176), (-28,184), at X +/-52.5 | inward; insert in wall, hole 6 deep | \|X\| 55.3 (3.2 counterbore in the 6 mm tower) |
| D1 | drive rail to `side plate rear` | 2 M3x12 per side | (-52,33), (-38,33), X +/-157.6 | outward; **existing** foot inserts (M) | \|X\| 151.6 |
| D2 | front block to `side plate front` | 2 M3x12 per side | (113,33), (127,33) | outward; existing foot inserts (M) | \|X\| 151.6 |
| D3 | `side plate rear` to rail flange | 2 M3x12 per side | (-160,80), (-105,80) | inward; insert in rail face X +/-157.6 | \|X\| 163.6 (4 counterbore, plate outer face) |
| D4 | hub tray to `left side plate rear/front` | 3 M3x12 | rear (-62,140), (-40,88); front (70,90), X -157.6 | outward; insert in plate | \|X\| 151.6 (tray 6 thick) |
| D5 | sign carrier to side plates | 2 M3x8 per side | rear (-55,100); front (60,92), X +/-167.6 | inward; insert in plate | \|X\| 171.6 |
| D6 | switch bracket to `left side plate rear` | 2 M3x8 | (-168,128), (-150,128), X -167.6 | inward; insert in plate | \|X\| 171.6 |

All points were checked to fall in solid plastic with nothing in the way of the insert.

## 3. Changes to finished CAD

CUTS only, no ADDS:
- **launcher:** L1 insert holes in both rear walls.
- **drive:** D3 clearance holes and counterbores; D4, D5, D6 insert holes; in each `side plate front` a 9.2 bore through at (Y 95, Z 45) with an 11.5 x 1.2 flange recess outside (flange size A).

**For the owner:** nothing bigger is needed. Bench feet come off; their 8 inserts are reused.

## 4. Settled choices

**Launcher**
- Wheel axis along X at **(Y -40, Z 277)**, (s 295, h 107.3). Hood is a true arc about it, **inner radius 106**, 4 thick, angle 162 to 234 deg (from +Y toward +Z). A straight lip may run down to s 290 at h 1.3. Exit 72 deg (S concept). This is the 3 mm closer position: squeeze 6.3 (67.3 ball), 13.9 (74.9 ball). Slot the hood ears so radius runs 103.5..108.5.
- Hood inner width 84.4 below Z 229, between the walls. Ears reach X +/-52.5: screw them to the towers from outside at radius 114, 175 and 215 deg.
- Ball centres (X 0) for the poses, 74.9 ball: at wheel (s 267, h 37.5); mid hood, radius 68.6 at 200 deg; exit, radius 68.6 at 162 deg. Wheel is `soft`.
- **Motor:** REV-41-1600, no cartridge, **left**. Face at X -58.5, body to -148.5 (S length 90), 22 boss through the tower (S). 38 flats face +/-Y; 2 M3x8 at (Y -56 and -24, Z 277) from the tower's inner face, 3.2 counterbore. `mass_g` 340 (A).
- **Shaft:** REV-41-1349, 135 (S), X -66.5..68.5: 8 past the motor face into its socket (depth A). Wheel REV-41-1267 X -12.5..12.5 (S width); printed spacers to the boss and to the bearing; REV-41-1326 in the right tower; disc 89 dia X 60..68.5, held by an M3 grub on a flat; guard radius 48, X 58.5..73.
- **Towers:** X +/-(52.5..58.5). Checked outline (Y, Z): (-2,141), (-2,200), (-14,262), (-12,290), (-22,305), (-55,308), then radius 118 at 166 and 185 deg, radius 120 at 205 and 220 deg, (-104,212), (-66,206), (-36,178), (-22,141). Keep them outside X +/-58.5: round belt starts at X 64.2 (M).
- **Left tower only:** cut a window at s 240..316, h 28..47 for the gate finger, and relieve the outer face 1 deep over s 216..270, h -10..30 (servo, X -58).
- Tie bar between towers, 8 dia or less, at (Y 0, Z 236). Two tie holes in the left tower for the motor lead.

**Drive**
- **Rear (driven) axle** (Y -165, Z 45). Printed hub and TPU tyre, 90 dia, X +/-(171..195), hex bore and grub. Motors REV-41-1600 with **4:1 + 5:1** (110 long, S; about 19:1), face at X +/-150, body inward to +/-40, 38 flats to +/-Y, 2 face screws at (Y -181 and -149, Z 45) from the rail's outer face, counterbored. `mass_g` 400 (A).
- **Rail:** X +/-(150..157.6), Y -190..-30, Z from 20; top at Z 90 behind Y -90 (below intake motor and guard), 48 at the front end. Round the axle a boss out to X +/-167.6, radius 12, holding a REV-41-1326 at \|X\| 162.6..167.6. Shaft cut from a 75 (REV-41-1347) X 144..196. 5 mm tie hole at (Y -128, Z 80) to match the plate's.
- **Front omni** REV-41-1190 at (Y 95, Z 45), X +/-(172..187): a 56 long shaft cut from a 135 (two per shaft), X +/-(132..188), bearings in the block (near \|X\| 135) and the plate bore; printed spacers and end cap. Block: X +/-(130..157.6), Y 86..134, Z 20..62. Wheelbase 260.
- Wheel parts are named `left drive wheel`, `right drive wheel`, `left omni wheel`, `right omni wheel`.
- **Cross beams** rail to rail: Y -142..-130 and -60..-48, Z 60..68. One piece, printed diagonally. Battery deck Z 67..70.
- **Battery:** X +/-45.25, Y -158..-44.5, Z 70..93 (S size), 113.5 along Y. Slides out rearward over the motors. Strap and printed front stop.
- **Hub:** upright on its tray, X -151.6..-122, Y -46..97, Z 107..210 (S size; which face holds which port A). Motor ports rearward, servo ports down, lid inward. 4 M3 into the hub at assumed 16 mm pitch holes, or two ties until measured. Screw heads under it are counterbored.
- **Switch:** REV-31-1387 on the **left** rear outer side (concept said right), X -193..-167.6, Y -212..-161, Z 140..165 (size A), lever outward, printed lip round it. `mass_g` 40 (A).
- **Signs:** one carrier a side, X +/-(167.6..169.6), Y -76..102, Z 127..205, legs down to Z 93. Plates 178 x 76 x 2 (S: 6.5 x 2.5 in min) on its face, 2 M3x8 each, red and blue sets, white 57 high numbers (S), number to be given. Spare set stays off the robot (`drop`), so only red is mounted.

## 5. Cables

| From | To | Path | Stay clear of |
|---|---|---|---|
| Left drive motor (inner end X -40) | motor port 0 | rear beam left, up the left plate to hub rear end (Y -46) | battery (runs under the beam), left wheel |
| Right drive motor | port 1 | along rear beam to the left, same route | same |
| Intake motor (X 180, under its guard) | port 2 | out of guard rearward, through plate tie hole (-128,100) inward, down the rail, rear beam, left | round belt (X 64..86), gears, wheel |
| Flywheel motor (X -148.5, Z 277) | port 3 | tie to left tower, down behind the hub to its rear end | wheel, finger sweep, hood mouth |
| Gate servo | servo port 0 | down the left wall's outer face to hub bottom | finger, tensioner, sprung plate tabs |
| Battery (rear end) | switch | rear of deck, left along rear beam, up to (-180,-185,150) | wheel; leave a loop to slide the battery 40 and unplug |
| Switch | hub XT30 | short run forward along the left plate | wheel |

Each motor has power and encoder leads. Leave 13 free at every connector (A). Battery lead 150 (S); switch cable length unknown, and the battery to switch run is about 190: **measure before fixing the deck**.

## 6. Assembly

1. Intake, `cad.md` steps 1 to 8, without feet. Bench-test.
2. Launcher on the bench: motor to left tower, shaft, spacers, wheel, bearing, disc, hood, tie bar, guard.
3. Set launcher on the walls; 6 screws from the sides, before the hub goes in.
4. Motors into rails (bearing, shaft), rails on (D1, D3; D1 is reached from below), front blocks and omnis, beams, deck.
5. Hub on tray, tray in (D4), signs, switch, wheels, battery, cables.

Afterwards: battery out the back; switch at left rear; hub ports from above and behind; wheels and drive motors come off without removing rails. **Belt change** now also needs the 3 right L1 screws, the right rail (D1, D3) and sign carrier off.

## 7. Budgets

| Module | Mass kg | Filament kg | Print h | Screws (inserts) | Assembly, 2 h practices |
|---|---|---|---|---|---|
| intake | 2.1 (A) | 1.33 (M) | 47 (M) | 58 + 3 grubs (65) (M) | 3 |
| launcher | 0.9 | 0.35 | 14 | 20 (12) | 1 |
| drive | 2.7 | 0.85 | 30 | 55 (35) | 2.5 |
| **Total** | **5.7** | **2.5** | **91** | **136 (112)** | **6.5** |

- Brief: 4 to 5 practices wanted, **6.5 estimated (A)**; two groups building at once is the way to fit it.
- Motors and servos: 4 x $50 + $32.50 = **$232.50** (S prices), under $350. Hub, battery, switch, driver station are outside the budget (coach).
- Filament: red, blue and white PETG plus one TPU, about $99 (S prices) against $100; no room for many reprints.
- Size about 388 x 444 x 330, limit 457 each. Centre of mass about Y -45, Z 125, between axles at -165 and 95.

## 8. Left over from stage 4

| Point | Module |
|---|---|
| No path to a drive base; omni and motor holes | drive (D1 to D3, section 4) |
| Intake motor lead must cross to the hub | drive |
| Wheel and hood 3 mm closer; small ball light at the wheel or stalling before it (wheel now grips from s 267, belt ends s 282) | launcher |
| Hood, flywheel, hub, battery, switch were keep-outs | settled above |
| No lift point but the walls | drive: label "carry by walls, not the flap rod" |
| Servo horn, FLOWER, NECTAR, belt and fit tests | no module; measure and test |
