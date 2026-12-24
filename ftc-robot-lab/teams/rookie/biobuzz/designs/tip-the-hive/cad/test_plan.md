# tip-the-hive intake and ramp: test plan

We test the machine only: does it grab, lift, hold and release balls, and stay in one piece. Sizes are in mm. "Ours" after a pass number means we chose it (assumed); change it before testing, not after.

**Balls:** the smallest and largest POLLEN you have (CAD: 67.3 and 74.9) and one NECTAR, which must stay **out**. Use the smallest NECTAR you have.

**Safety, every test:** eye protection for everyone near. Hair tied back, no loose sleeves or lanyards. Hands out of the flaps, belts and gears while anything can turn. Drill battery out or robot switch off before reaching in. One person runs the power and says "going".

## 1. Measure first (rows M in the results sheet)

- **POLLEN and NECTAR:** size across several ways, weight, how far a POLLEN squashes under a 500 g weight.
- **FLOWER (real one if you can):** lower ring hole and thickness, height under the middle ring, how far the lower ring reaches out, pipe size and place. The pipes are **not in the CAD**: check by hand that the nose can get in.
- **Bought parts:** 8 mm rod, 608 bearings, inserts, the servo horn (size and two holes), servo ears and shaft place, motor hex socket depth and connector.

## 2. Print first, in this order

Stop at any stage that fails. Grams are from `report.json`; all 44 parts are about 1400 g and 50 hours. Cut the rods and buy the screws, inserts, grubs and bands as each stage needs them.

| Stage | Printed parts | Grams | Tests |
|---|---|---|---|
| A | fit coupon petg, fit coupon tpu | 26 | fits |
| B | flap roller, floor lip | 36 | 1 |
| C | left and right channel wall front and rear, both wall splices, 4 tension shims, belt bed, upper roller sleeve, conveyor belt (print at 99.3%), sprung plate, plate entry ramp | 640 | 2 |
| D | gate finger, gate servo bracket | 12 | 3 |
| E | 4 side plates, 6 braces, 4 bench feet, 3 flap spacers, motor gear pulley, upper roller gear, flap pulley, motor shaft cup, intake motor mount, motor end guard | 685 | 4, 5 |

**Fit check (stage A):** 608 pushes in by hand or light clamp and does not drop out; rod turns in the 8.15 hole; TPU ring grips the rod; hex shaft slides in; insert, screw, head and tab fit. If not, change that constant and reprint the coupon only.

## 3. Set-up

- **Test 1 rig (wood and cardboard, no walls printed):** flat board as the floor. A frame with two side uprights, open underneath, that slides over it: 8 mm holes 82 up, for the 330 rod. Flap roller pressed on the middle, tape collars each side. Two thin walls 85 apart, from 15 to 48 above the floor, ending 44 ahead of the rod, last 10 flaring out 8 each side. Floor lip fixed between them: front edge 3.6 up and 26 behind the rod, back edge 17.6 up and 47 behind. Cardboard ramp at 36 degrees behind it. Drill on the rod, about 380 turns a minute, **bottom of the flaps moving backward**.
- **Mock FLOWER:** plywood ring on the board, 11 thick, 71 hole, 122 across. Second ring (102 hole) with its underside 90 up, open toward the rig. One ball on the lower ring, one on top of it. Mark a stop so the rod ends 48 short of the ball centre. Use your measured sizes instead if they differ.
- **Test 2 and 3 rig:** walls, bed, rollers, idler, belt, lip and plate built as in `cad.md`, resting on the board (4 of cardboard under the noses) and clamped to wood blocks. 4 #32 bands. Drill on the free right end of the upper rod, about 550 turns a minute, belt top moving **up** the ramp.
- **Power for 3 to 5:** servo and motor from the team's hub and battery, run from the gamepad with a stop button. Motor starts at low power.

## 4. Tests, riskiest first

**1. Does the mouth grab a ball? (stage B)** Slide the rig at a ball at a slow walking pace. 10 tries each for small and large POLLEN, centred; 10 each off-centre by 17 (small) and 13 (large); 20 each at the mock FLOWER; 10 pushes of the NECTAR, some hard and at a corner.
Write: grabbed (ends up the cardboard ramp), stuck, pushed away; roller slipping on the rod.
Pass: at least 9/10 centred and off-centre, 18/20 at the FLOWER, NECTAR never gets in or sticks. Adjust: 7 or 8 in 10 (14 to 17 in 20). Stop: below that. Numbers are ours; 20 tries is from `concept.md`; 17 and 13 are the catch widths in `cad.md`.

**2. Does the belt carry balls under the plate? (stage C)** Shims in the middle. Run 3 minutes empty; feel both walls at all three rollers. Then feed one ball at a time at the lip by hand (use a stick), 20 small and 20 large; then 20 runs of 4 in a row, holding the top with a cardboard stop for 5 seconds each run.
Write: reaches the top or where it stops; belt slips, rides off or breaks; plate lifts freely; walls warm or soft; shim setting.
Pass: 19/20 of each and 18/20 runs of four, nothing warmer than a finger can rest on. Adjust: move the shims (loose, middle, tight) or change bands, then repeat. Stop: below 15/20 on every setting, or a wall softens. Numbers are ours.

**3. Does the gate hold and release? (stage D)** First, servo powered and closed, pull the finger tip with a luggage scale until the servo starts to give, 30 N at most. Then 4 balls against the closed gate with the belt running 10 seconds, 10 times each size; then release one at a time (open, short belt step, close), 20 balls each size. Also push a small ball by hand against the right wall at the finger.
Write: force; screws loose or cracks; ball squeezes past or wedges; how many left per opening (0, 1, 2).
Pass: nothing loose or cracked, none squeezes past or wedges, 18/20 openings give exactly 1. Adjust: 15 to 17. Stop: finger comes off, or balls get past a closed gate. The 30 N is the structures review's estimate (assumed); the rest is ours.

**4. Does it all work on the motor? (stage E)** Check the motor turns flaps and belt the right way at low power. Run 3 minutes empty. Then from the floor, 10 tries each size, then 10 at the mock FLOWER each size, on to the gate, until 4 are held; push NECTAR 10 times. Last, with 4 held, keep running 10 seconds. If a ball jams, stop at once (2 seconds at most), then reverse.
Write: grabs; balls stuck between flaps and belt; round belt jumps off; flap roller or a gear slips; motor stalls; anything hot.
Pass: floor 18/20, FLOWER 18/20, 0 belt jumps, no stall with 4 held, NECTAR never in. Adjust: 15 to 17, or 1 or 2 jumps. Stop: motor stalls with 4 held, or below 15/20. Numbers are ours.

**5. Does the nose fit a FLOWER that is not where we think? (stage E)** Power off first: bring the nose into the mock FLOWER centred, then 10 each way sideways. Then raise or lower the middle ring by 5. Then powered, 10 tries each side with the small ball.
Write: what touches (rod, spacers, pulley, round belt) and whether the ball is still grabbed. Note how hard the nose hits; the rod can bend.
Pass: nothing touches at 10 sideways, 8/10 grabbed each side. Adjust: touches but still grabs. Stop: pulley or round belt catches. 10 is inside the 9 to 13 alignment room from the mechanism review; the field's own FLOWER height can be 25 out (sourced, field tolerance).

**Not tested here:** the small ball's grip at the flywheel (launcher not drawn), mounting to the drive base (not drawn), printed frame in a crash. Lift it by the channel walls, never the flap rod.

## 5. If it fails: first two changes in `cad/model.py`

Change nothing until the numbers are back.

| Test | First | Second |
|---|---|---|
| 1 | `F` (flap axis height and reach; keep under `MID_Z`) | `FLAP_R` (46, longer flaps). Slipping roller: `TPU_BORE`. NECTAR or off-centre: `NOSE` |
| 2 | `IDLER_D` (tension range; shims first, no reprint) | `GAP_MIN` (63.5, plate height), or the entry ramp points at "plate entry ramp" |
| 3 | `TIP_X` (-12, finger reach) | `OPEN` (75 degrees). Two balls out: `SF` or the belt step in software |
| 4 | `PR_F` / `PR_M` (round-belt ratio) | `TPU_BORE` or `D_FLAT` (slipping parts) |
| 5 | `FP_X0` (flap pulley further out) | `F` (lower the axis) |
