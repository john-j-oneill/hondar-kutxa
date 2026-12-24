# Test plan: tip-nonstop ramp, gate and launcher

This tests the machine only. Ball supply, hit rates, balls per TIP and FLOWER pickup are taken as working. Funnel, intake and drive are not tested. **Eye protection on whenever anything turns. Hands, hair and sleeves away from chains, wheels and rollers. Unplug the battery before reaching in.**

## 1. Measure first
Fill the "M" rows of `test_results.csv`. Mark the smallest POLLEN and largest NECTAR you have; "small" and "big" below mean those. If a bought part differs from the CAD size, change its constant at the top of `model.py` before printing what touches it.

## 2. Print first
Print the two fit coupons (11 g, 0.5 h), check every fit and fix the constants. Then print only what the next test needs. Tests 1 to 3 run on **plywood side plates**, so a bad result there costs no big print.

| Before | Print | About |
|---|---|---|
| Test 1 | finger discs 1-3, 1-4, 2-1, 2-2, 2-5, 2-6, 3-0, 3-3, 3-4, 3-7 (TPU); all 14 roller spacers, 6 roller end spacers, sprocket spacer roller 3; ramp stub bracket; chain tensioner shoe | 104 g, 7.5 h |
| Test 2 | both hood halves, hood joint strap, 12 sleeves, 2 inertia rings, wheel spacer, 2 flywheel motor plates | 243 g, 10 h |
| Test 3 | gate flag | 15 g, 0.5 h |
| Test 4 | feet 0 left and right | 15 g, 0.6 h |
| Test 5, only after 1 to 4 pass | everything else: side plates, channel halves, lid, sensor arms, feet 1 and 2, head ties, bench stands | 750 g, 25 h |

## 3. Set-up
**Plywood rig:** two 6 mm plates, about 330 x 340 mm, inner faces 112 mm apart. Drill them clamped together. Cardboard channel inside, 100 mm wide, walls 65 mm. Measure holes from the point where the channel floor starts, held 73 mm above the table: **back** (toward the flywheel) / **up**, in mm.

| Hole | back / up |
|---|---|
| Bearings, 9 mm: rollers 1, 2, 3 | 78.3/225.7; 23.5/169.8; -20.7/124.2 (minus = in front) |
| Bearings: flywheel; motor gear | 149.7/262.7; 116/262.7 |
| Flywheel motor plate screws (M3x25 and nut) | 92/284.7; 92/240.7; 124/293.7; 124/231.7 |
| Ramp motor, 22.4 mm boss hole | 102.7/53.7; four M3 on a 32 mm circle at 0, 60, 120, 180 degrees, 0 = forward; sink heads 3 mm |
| Stub bracket (small wood screws); tensioner (5 mm level slot) | 124.3/45.8 and 106.7/31; 113.6/99.8 |
| Hood slots, 6.4 mm wide, from to | 177.7/164.9 to 191.8/144.8; 234.1/205.8 to 248.1/185.7 |
| Band posts for front pin (try middle first) | 150.2/204.2; **143.3/214**; 135.3/225.5 |
| Band posts for rear pin | 206.5/245.1; **199.6/255**; 191.6/266.4 |
| Gate: right plate 8.3 mm hole; left plate servo shaft | 201.2/119.8 |

**Cardboard floor:** straight at 46 degrees. Mark along it from the start: gate sensor 160, gate paddle 222 (its face; it opens by tipping up the ramp). For test 1 only, after 200 bend it over on a 33 mm radius and tape it under the wheels to stand in for the hood.

**Shafts (mm):** flywheel 156, roller 1 155, rollers 2 and 3 170, motor stubs 35, ramp stub 30. **Bearing holes:** the bearings sit flange inside, barrel only 3 long, and gear, sprocket and collar bosses (9 dia) must not drop into the hole: drill 6.5 through, then 9 mm only 3.2 deep from the inner face (ramp motor boss hole stays 22.4). For test 3 cut an 18 mm wide floor slot from 140 to the end of the cardboard for the flag (it stands at 222 to 227 and tips up the ramp). The plate screws into wood need M3x25.

**Power:** Control Hub and the 12 V battery. Ramp motor at half power (the planned limit). Flywheel motors turn opposite ways, on velocity control. Show wheel rpm and ramp motor current on the Driver Station. Test sensors can be taped in place.

## 4. Tests, riskiest first

**Test 1. Do the rollers carry every ball up?** Flywheel off, wheels fitted. A pass is the ball pressing on a wheel within 1 s.
- Small POLLEN alone: 20 from rest at the entrance, 20 from rest against a card held at 222 then pulled. Big NECTAR alone: 20.
- Queues against the card: 4 POLLEN (small, then big) and 2 NECTAR, 10 each.
- 50 big NECTAR passes, then check fingers, chains, and roll the shafts on a table to see that they are straight.

Write: number arriving, where any stopped, current, chain skips, damage. **Pass** 20/20 and 10/10, no damage. **Adjust** 18 or 19 of 20. **Stop** 17 or fewer, a torn finger, bent shaft or stalled motor. (Our choice: one stuck ball blocks the robot.) No finger may touch a wheel.

**Test 2. Does it launch both sizes into the CELL?** Put the flywheel shaft 335 mm above the floor (ball leaves about 305 mm up, 69 mm behind the shaft). Make a cardboard opening: 20 in. wide, lower edge 53.5 in. up, sides 7.6 in., peak 14 in. along the face, top leaning 30 degrees away from you. Measure distance from the ball exit to the middle of the opening: 31, 36, 41 in.
- Stand beside the machine, never in line with a wheel. First run 1 minute behind a plywood guard; then check rings for cracks.
- Hang a scale on the hood: pull to start it moving and to the end. One thin band per pin first. Push it out 20 times: it must slide straight back.
- Start near 2370 rpm and find one speed and band for both sizes. Then 20 small POLLEN and 20 big NECTAR at each distance.

Write: rpm, band, scale readings, balls in out of 20, stalls, hood sticking. **Pass** 16/20 or better in all six sets. **Adjust** 12 to 15. **Stop** under 12, or a hood that jams. (16 and 12 are the match model's middle 0.8 and low 0.6 hit rates.)

**Test 3. Does the gate feed one at a time?** Fit flag, horn and servo, and tape the gate sensors at 160. Software: as in cad.md, keep the ramp running until the flywheel speed dips, then close the gate and stop the ramp, wait for wheel speed, restart. Flywheel on, wheels fitted. Draw a line across flag and horn. 20 runs of 4 small POLLEN, 10 of 4 big POLLEN, 10 of 2 big NECTAR, at 36 in.
Write: doubles, balls left behind, seconds for 4, rpm before each shot, whether the line moved. **Pass** no doubles, none left, 4 POLLEN in 2.5 s or less. **Adjust** 2.5 to 4 s. **Stop** any double that timing cannot cure, or over 4 s. (Times are the match model's.)

**Test 4. Do the feet hold?** Two feet on a 6 mm plywood stand-in (M3 and nuts at the side holes), on a clamped 225 mm extrusion. Pull sideways with a luggage scale 155 mm above the rail, outward 3 times, then inward 3 times. Also heat-set one insert in the PETG coupon and pull its screw straight out. Stand clear of the line of pull.
Write: force at first whitening, crack or movement. **Pass** feet 10 kg (100 N) both ways, insert 25 kg. **Adjust** 7 to 10 kg, or insert 17 to 25. **Stop** below. (100 N is the structures review's figure for the thicker foot; 25 kg is our margin over about 16 kg per screw at that pull.)

**Test 5. Does the printed machine work and count?** Build in the order in `cad.md`. Stand the board 46 mm above the floor so heights match the robot. Cardboard funnel walls as `cad.md` describes.
- Repeat 20 small POLLEN (test 1) and 20 of each size at 36 in. (test 2).
- Count: 30 loads of 4 POLLEN fed touching in pairs; "full" must show on the 4th. 10 loads of NECTAR; a 3rd must show full. Colour sensor: 20 red, 20 blue.
- 100 balls straight through. Then check screws, flag line, chains, fingers, hood slide. Check the motor wires clear the chains. Lift off by the side plates, never the lid or a motor.

**Pass** every count and colour right, tests 1 and 2 still pass, nothing loose. **Adjust** 1 or 2 misreads, or a loose screw. **Stop** 3 or more misreads (the 4-ball limit is a rule), or a cracked part.

## 5. If it fails: change these first

| Test | First | Second |
|---|---|---|
| 1 | `ROLLER_R` 42, `ROLLER_1_R` 47: longer if small balls stall | `ROLLER_HUB` or blade thickness in `finger_disc` (NECTAR drag); `R1`, `R2` for a dead spot |
| 2 | `ANCHORS` distance 60 (band pull) and wheel rpm | `SQUEEZE` 6.35 (moves the hood) |
| 3 | stop and restart timing (software) | `S_GATE` 226 or `FLAG_UP` 30 |
| 4 | foot base width 24 and thickness 8, in the feet section | `foot_screw_pt` height 25 |
| 5 | the fit constants at the top (`HEX_BORE`, `BEARING_SEAT`, `SLOT_W`, `INSERT_HOLE`) | `FULL` or `COLOUR` sensor position |
