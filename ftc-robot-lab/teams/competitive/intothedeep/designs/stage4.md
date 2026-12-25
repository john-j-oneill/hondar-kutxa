# Stage 4: arm, wrist and claw of known-spots-only

**Ready to print and bench test, but measure one thing first: how hard a CLIP is to push onto a pipe.** Nobody has that number, and the arm motor, the wrist and the claw's grip all depend on it.

This mechanism was picked because every BASKET and CHAMBER point passes through it.

## What it is

One claw on a wrist on a 276 mm arm, carried up and down by the lift. 14 printed parts, 287 g of PETG, 11.1 hours. The arm is the team's own 15 mm extrusion on a Core Hex through 4:1 chain. See [cad.md](known-spots-only/cad/cad.md). `scripts/cad.py` finds 0 problems in 21 poses.

## What real CAD changed

| | Concept | CAD |
|---|---|---|
| Hanging a SPECIMEN | arm up, lift 9.6 in | arm down, lift 23.4, so a solid stop takes the pipe's push and not a servo |
| CLIP on the SAMPLE | underneath, where it can't hook a pipe | on the end, as in Figure 9-13 |
| Start | claw 0.4 in under the floor | clear, 17.3 in tall |
| Lift slides | 1 x 1.5 in | about 2.8 x 2.7 in at the motor end |

The longer lift is about 13 in more, roughly 1 second by its gearing. The drive to the CHAMBER takes about 1.6 s in the middle case, so the points estimate stands if the software lifts while driving.

**Basket drop,** from the CAD's release point (`scripts/flight.py`): 0.96 on the stubs, 0.98 with stubs 0.45 in shorter, 0.44 if the robot stops 1 in short. That is only the fall: it doesn't show that the jaws let go cleanly.

## What the reviewers found

All three said "fix". After one fix round and a short clean-up:

| Finding | Now |
|---|---|
| Wrist stop screw bends in normal scoring | fixed: safety factor about 2.0, was 0.5 to 0.7 |
| Arm hub cracks if the motor stalls | fixed: 1.8, was 0.9 |
| SPECIMEN tips in the claw before the CLIP snaps | better: about 32 N once it rests on the back prongs, now 1 mm behind it. Needs about 11 N of pad friction for a 30 N CLIP |
| Jaws may not touch the SAMPLE; 1 mm pickup window | fixed: about 13 mm either way |
| Side push on the claw | holds about 85 to 105 N, was 40 to 50. A hard crash still breaks it |
| Drive shaft at motor stall | 0.7 to 1.25; 1.2 to 2.1 with power capped at 60% |
| Only the motor holds the arm at the CHAMBER | open: 30 N needs about 60% of stall, 46 N stalls it |

The two reviewers disagreed about the prongs. The main session's statics showed both were right in turn: about 13 N before the SAMPLE touches them, about 32 N after. The clean-up closed that gap. No reviewer has rechecked the clean-up itself.

Friction, grip, plastic and insert strengths are all assumed.

## To do on the bench

The full plan is [test_plan.md](known-spots-only/cad/test_plan.md), with blank results in `test_results.csv`.

1. **Measure the CLIP force.** 25 N or less: carry on. 25 to 46 N: plan on an HD Hex for the arm. Over 46 N: stop.
2. Print the fit coupon, then the claw and wrist only (about 160 g, 6.6 h).
3. Grip a SAMPLE and snap a real CLIP onto a pipe.

**Also measure:** wall height and top rail, BASKET lips, horn and carriage holes, chain width.

**Buy:** two sheets of 1/8 in aluminium, servo horns REV-41-1820 and 1828, touch sensor, extension leads, chain link and breaker, 1 mm rubber sheet, contact cement, M3 and M4 hardware.

## For stage 5

- The two lift motors need their own plates: the slide kit's mount doesn't fit them. One slide is built mirrored, which goBILDA's instructions don't show.
- Open jaws hit the side decks between lift 2 and 3.5 in.
- Wall and CHAMBER stubs have to suit three targets.
- The climb hasn't been checked with the slides' real depth.

## Decided for the coach

Stage 5 starts without test results, because this run is about the process. For a real build, do test 1 first.
