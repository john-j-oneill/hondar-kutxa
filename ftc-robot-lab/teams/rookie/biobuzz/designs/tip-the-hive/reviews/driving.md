# Driving recheck: tip-the-hive, after the fix round

Judgment calls from the files and my own arithmetic. Nothing was built or tested. I assume POLLEN can be pulled out of a FLOWER bottom.

## Still wrong, worst first

1. **The new NECTAR bar stops the robot short of a stacked FLOWER.** (test it) With a second POLLEN resting on the bottom one, the bar meets it when the flap axis is about 3.4 in. short of the ball, not 2.7. The flaps then miss the bottom ball by about 0.3 in. (0.9 if it sits on the TILES). From the station: the robot bumps the FLOWER and nothing comes out. This hangs on how far the pipes let the upper ball shift, which is not given. **Small change: delete the bar.** It gives up the NECTAR keep-out, so the driver must avoid NECTAR and reverse it out of the 3.4 in. throat. *Test:* printed FLOWER with a full stack, roller on a cart, with and without the bar.
2. **FLOWER aim is fine-grained for a tank drive.** (hunch) The funnel walls have about 0.4 in. a side past the ring, and the flap overlap is only 0.15 to 0.40 in. Flaps about 0.4 in. larger would cover a ball that drops to the TILES.
3. **Shot speed on real balls.** (test it) Not changed. The window is still about +/-4%.
4. **Gate step.** (test it) Much better, but the finger lands cleanly only if the belt steps exactly one ball; an overshoot puts ball 2 under the finger.
5. **The nose is fragile.** (hunch) The bar is the front-most part, on posts the layout draws about 0.15 in. thick (assumed). One wall hit could snap them. Thicken the posts, or delete the bar.

## Earlier findings

| Finding | Status |
|---|---|
| Ball supply and FLOWER pickup | Partly fixed: flaps now reach under the ring, but see 1. Supply still rests on it |
| Gate double feed | Partly fixed |
| Shot speed | Not fixed |
| Weak floor grip, crossed belt | Fixed: overlap 1.1 in. (was 0.3), gear pair and open belt |
| NECTAR wedging, losing count | Partly fixed: bar (flaps graze NECTAR by up to 0.16 in.); 4th ball at the nose is visible, flaps can still touch a 5th |

## Layout clashes

| Clash | Verdict |
|---|---|
| Clear plate and lip inside the flap circle | Small: trim about 1 in. off the plate's front |
| Intake motor into right side plate, 0.45 in. | Small: hole in the plate, or one cartridge and a notch (motor length is a placeholder) |
| Flaps and hub on the middle ring | Small: soft flaps bend; slimmer hub, or use the 0.1 in. touch as the stop (ring size assumed) |
| Flaps into the second POLLEN | Likely harmless, soft flaps |
| Bar into the second POLLEN | Objection 1 |

## Counts

**B = 3 (was 3).** Flaps pick up; roller to belt; belt through gate to flywheel; flywheel sends: 4 steps. No jam deduction: each listed jam can be reversed from the station, untested.

**E = 2 (was 3).** Aim room unchanged: 8.6 in. a side, about 15 degrees: 5. Driver actions are now 4: watch for the 4th ball, slow-turn mode, hold shoot, and the new "release when the CELL starts to move". Between 3 actions (score 3) and 5 (score 0) this is 1.5, rounded to 2. Lower column counts.

**F = 2 (was 2).** Drive 2.5, flap roller 1, ramp 1, gate 1, launcher 1 = 6.5 practices. The bar, lips and guard are inside those assemblies. Cutting bought rod is not counted.

## Result

**Scores: B = 3, E = 2, F = 2.**

- **Old verdict:** fix
- **New verdict:** fix (remove or rethink the NECTAR bar before building)
- **What dies first:** FLOWER pickup, because the bar runs into the upper POLLEN before the flaps reach the lower one.
- **What I'd steal:** the fixed hood lobbing into a wide target from near the drive axle.
