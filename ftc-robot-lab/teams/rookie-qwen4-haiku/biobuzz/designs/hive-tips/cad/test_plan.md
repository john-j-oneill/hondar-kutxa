# Test plan: hive-tips intake and lift (stage 4)

Team rookie, BIOBUZZ. Nothing has been built or tested. Results go in `cad/test_results.csv`, left blank.

**Where things stand.** `cad/cad.md` is the latest record. Fixed in CAD: the S1 crank now clears the blade through 135 to 225 degrees, the bearing seats are 8.8 mm, screw lengths come from their stacks, and the chassis edge is at x 1.2. Still open: the top hand-over onto the ramp (the drop check fails in the model), the flights are press-fitted (no screws), the grip and lift share one motor (a jam at the top stops both), the lift's bottom shaft is at 0.44 safety factor without a current cap that is not coded yet, and wiring is not in the CAD. The three reviews in `cad/reviews/` are older. The mechanism review's fix for the ramp (widen the outer edge to y 5.4) conflicts with `cad.md`: that spot is in the flight band (y 3.55 to 4.45), so the ramp needs a re-layout instead. `scripts/flight.py` on this concept's shot exits 1: no single speed works for the heaviest-drag ball at 68 degrees.

## 1. Measure first

Bought parts and field pieces, before printing. The CSV rows M1 to M12 give the CAD size and the pass range. Measure with calipers and a kitchen scale. Use the six am-5851 balls, and keep the smallest and largest for tests 1, 2, 3 and 5. Real balls are not in the files; the range is assumed.

## 2. Print first

- **Set A (answers tests 1 and 2):** bench stand (`base-plate-a-on-posts`, `base-plate-b-on-posts`, `bench-post-a` to `bench-post-k-on-board`, 13 parts); intake (`intake-motor-flange-output-side-with-foot`, `intake-motor-flange-far-side-with-foot`, `intake-bearing-block-inboard-with-foot`, `intake-bearing-block-outboard-with-slotted-foot`); top (`top-inboard-block-with-transfer-ramp`, `top-outboard-block-two-bearing-seats`); `lift-flight-wrap`.
- **Set B (test 3):** `lift-bearing-block-inboard-tall-with-foot`, `lift-bearing-block-outboard-with-standoff-to-the-y-side-plate`, `lift-flight-carry-1` to `-3`, `lift-flight-return-1` and `-2`, side plates and floor rails.
- **Set C (test 4):** `s1-blade-and-side-tab`, `s1-crank-arm-closed`, `s1-crank-pin-closed`, `servo-shelf-bar-under-the-body-...`.
- **Rest** (magazine, door, hood, signs): only after tests 1 to 4 pass.

Check the slicer's support preview before Set A. The top block with ramp has 119 mm² of flat underside in the air (cad.md), and that is still open.

## 3. Set-up

- Bolt the bench stand to a flat board. The board stands in for the chassis and the field tiles.
- Power: the REV-31-1302 battery into the Control Hub (REV-31-1595). Core Hex and launcher motors on the hub's motor ports. The servo on the hub's servo port, 5 V rail. Use a timed test program that cuts each motor after 5 s. The code does not yet have a current cap.
- Mocks in cardboard and tape first: a FLOWER mouth 3.55 in above the tiles with a 2.79 in lower hole (test 2), a card ramp and card flight (test 1), a card blade and crank (test 4), a card hood at 68 degrees (test 5).
- **Safety:** eye protection for everyone at the bench. Keep hands and hair clear of the grip wheel, chain, sprockets, crank and flywheel. Take the battery off before clearing a jam. Turn parts by hand only with power off.

## 4. Tests, riskiest first

Each test says what to do, how many tries, what to write down, and the pass, adjust and stop numbers. Source: `T` means the team's own threshold (assumed); other sources are named.

**T1. Top hand-over onto the ramp.** Turn the lift by hand at about 4.5 in/s (one flight passes a pencil mark every 0.9 s). Release 20 POLLEN from the top flight, first with the ramp as drawn (T1a), then with it moved (T1b). Write down: balls on the ramp, balls into the port, balls falling past. Pass: 18 or more of 20 into the port. Adjust: 12 to 17, step 1 in section 5. Stop: under 12 after the move. Source: 18 is assumed. The 2.0 in drop clearance is computed (0.6 in sprocket radius plus 1.4 in ball radius).

**T2. Grip to first flight (the roll-over).** Pull 20 POLLEN (10 smallest, 10 largest) out of the mock mouth with the grip at 72 rpm. Each one should rest on the grip top. Turn the lift until the bottom flight pushes it. Write down: balls resting on the grip, balls taken on the first pass, balls dropped, any touch between flight and grip. Pass: 18 or more taken on the first pass and no touch (0.18 in clearance, computed; check with a feeler gauge). Adjust: 12 to 17, a 2 in soft roller on the grip shaft. Stop: under 12, or any touch. Source: 18 assumed; concept unproven test 1.

**T3. Lift.** (a) 10 POLLEN up the lift at 72 rpm. Write down: balls reaching the top, any bunch (two balls touching). Pass: 10 of 10, no bunch, chain on both sprockets the whole run. Adjust: 8 or 9, or one bunch: add the chain tensioner slot. Stop: under 8 or the chain jumps. (b) Pencil-mark each flight foot and the chain, run 10 minutes, look again. Pass: none moved. Adjust: one or two moved, add a clip. Stop: three or more moved, or a flight tears. (c) Hold a fifth ball at the ramp with four on the lift and the intake on. Write down: seconds to stop, hub current when stuck, seconds to clear on reverse. Pass: stops and clears within 2 s. Adjust: a slip link before the ramp. Stop: current stays at stall more than 2 s after reverse. Source: 4.4 A stall is sourced (`inventory/motor_specs.csv`, Core Hex at 12 V); 10 and 2 s are assumed.

**T4. S1 gate.** (a) By hand with the card blade and crank, cycle the 3.6 in slide. Pass: no rub through the full slide. Adjust: rub in the last inch, change the crank or hub position. Stop: rub early. (b) Powered at 5 V, pull the blade with a 1.7 N spring scale (0.11 N·m at the 2.55 in crank). Time 90 degrees on a slow-motion video, 5 tries. Pass: all five reach 90 degrees in 0.45 s or less. Adjust: 0.45 to 0.6 s, change the pulse length in the hub software. Stop: any short of 90 degrees. Source: 0.45 s needs 33 rpm (computed); about 46 rpm under load (scaled from 6 V, assumed).

**T5. Launch (POLLEN flies).** The launcher is not in the CAD. Use the kit flywheel and a card hood at 68 degrees. Weigh and measure the six balls first (M1, M2). Take 10 shots at the setpoint of 228 in/s. Measure exit speed and angle from slow-motion video, with a 12 in grid at the hood lip. Write down: speed and angle per shot, the average, the spread, and balls landing in a mock CELL 3 ft away. Pass: average speed 220 to 230 in/s (where `flight.py` goes in for least and middle drag at both stands), average angle 65.5 to 70.5 degrees, spread within 10 in/s, and at least 6 of 10 landing. Adjust: average 212 to 219 or 231 to 240, change `speed_in_s` in `flight.json`. Stop: average outside 212 to 240, or the spread is wider than 10 in/s. Source: the speed band is from `flight.py`; the 2.5 degree angle error is from `flight_shared.json` (assumed). If the balls read as heavy-drag, `flight.py` says the miss is at every speed, and the coach must choose the hood angle.

## 5. If it fails

1. **Top hand-over:** move the ramp with `RAMP_C` (`cad/model.py` line 432) and the lane with `Y_LANE` (line 88). Keep the ramp out of the flight band, then re-run the drop check.
2. **Roll-over:** a 2 in soft roller on the grip: change `GRIP_D` (line 19) to 50.8 mm. `ROLL_BALL_XZ` (line 337) moves the ball contact to match, then re-run the sweep.
3. **Lift:** a slip link before the ramp is a new part, not a constant yet. Flight slip needs a clip, also new.
4. **S1 gate:** crank travel with `CRANK_R` (line 531) and the hub with `HUB` (line 511). Pulse length is in the hub software.
5. **Launch:** setpoint `speed_in_s` and hood angle `angle_deg` are in `flight.json`, not in `model.py`.
