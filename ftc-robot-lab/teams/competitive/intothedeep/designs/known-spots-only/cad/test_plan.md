# Bench tests: arm, wrist and claw

Biggest question: **does the claw hold while the CLIP snaps onto the pipe?** Record in `test_results.csv`. M = modelled, not tested. A = assumed, including pass lines we chose. 1 lb of pull is 4.5 N.

Always: eye protection (CLIPS and printed parts can snap or fly). Nobody's hand within reach of the arm or jaws while powered. One person on the power switch.

## 1. Measure first

| Measure | CAD used |
|---|---|
| CLIP snap force **F**: pull a CLIP onto 1.05 in pipe with a spring scale, 10 CLIPS, keep the highest | 30 N (A) |
| CLIP on a SAMPLE's end: pipe seat ahead of and above the SAMPLE's middle; how far off centre | 35 and 74 mm (from a figure); 6 mm |
| SAMPLES: weigh and measure many; keep narrowest, widest, shortest, longest | 38.1 x 38.1 x 88.9 mm, 35 g (A) |
| Wall height and top rail; BASKET lips and opening, if you can | 12.25 and 1 in (A); 43 and 45 in (far lip A), 5.5 x 8.85 |
| Horn and carriage holes, thread depth, chain width, servo case, sensor travel | `model.py`; chain 8 mm (A) |

**F decides:** 20 N or less, carry on. 20 to 30 N: the finished robot's front wheels lift at about 21 N, so it needs its front ballast (about 31 N with it, M). Over 25 N, also plan the arm on a spare HD Hex. Over 30 N, **stop**: the robot tips before the CLIP seats (M).

## 2. Print first

1. `fit-coupon.stl`. Try shaft, bearing, screws, inserts; correct the hole sizes; rerun `python3 model.py`.
2. For test 1: claw base, jaws, lips, wrist bracket, servo frame (about 160 g, 6.6 h), plus spare jaws and lips. Buy horns REV-41-1820 and 1828 and 0.8 mm neoprene sheet (pads are printed to suit).
3. After test 1: arm hub, cheeks, tensioner, spacers (about 128 g, 4.5 h); cut the plate.

## 3. Set-up

- **Power:** 12 V battery with fuse and switch, into a Control Hub (or owned Expansion Hub and phone). Centre servos before fitting horns. Claw and wrist on different port pairs.
- **Test 1:** bracket, servo and claw on the cut extrusion, wrist on the CHAMBER/WALL stop. Clamp the extrusion at a table edge, sloping 46.6 degrees down to the claw, so the claw is level.
- **Tests 2 to 5:** a braced post with two wooden rails. Screw the cross plate to a board sliding between them, with strips behind the 8 carriage holes to clear screw heads. Pin it at these heights (plate's bottom edge above floor):

| FLOOR | WALL, then lifted | CHAMBER drive-in, snapped | BASKET |
|---|---|---|---|
| 7.2 in, arm -41 | 13.6, 17.6 in, arm -46.6 | 30.3, 26.8 in, arm -46.6 | 34.0 in, arm +55 |

- Set arm angles with a phone level. Before powering, swing by hand -47 to +90 and watch cables. The touch sensor must click within 1 mm of its stop.
- **Arm power:** 60% at most, except holding at CHAMBER. Never stalled more than a few seconds.
- **Stand-ins,** from the plate's front face: pipe centre 14.1 in ahead, 25.5 up. Wall 12.25 high, rail centre 14.1 ahead. Cardboard basket 5.5 front to back, 8.85 wide: near lip 9.25 ahead at 43 up, far lip 14.75 ahead at 45 up.

## 4. Tests, riskiest first

**1. Claw holds through the snap.** (claw only)
- Squeeze check: close on the narrowest, then widest SAMPLE; pull it out along its length with the scale, 5 times each. **Pass 11 N or more** (what a 30 N CLIP needs from the two pads, M). Model expects about 12 N.
- Snap: CLIP on the SAMPLE, loop the pipe under it, pull the pipe straight up with the scale. 10 tries each, narrowest and widest, held 0 to 25 mm low, CLIP centred and 2 mm off. Write: peak force, seated or not, degrees tipped, did the SAMPLE touch the two back prongs, any bending.
- Reviewers' predictions (friction 0.5, 12 N grip per jaw): the SAMPLE starts to tip at **about 13 N** at the pipe, before the prongs touch, and holds to **about 32 N** once it rests on them. One reviewer doubted the prongs help at all (tips at about 9 N and goes). Note which you see.
- **Pass:** CLIP seats 9 of 10 (A). **Adjust:** 5 to 8. **Stop:** 4 or fewer after both changes in section 5.
- Then, with no SAMPLE, pull up on the claw 35 mm ahead of its middle to 46 N, 3 times. **Pass:** stop screw and pivot do not loosen or move (M: safety factor 1.8).

**2. Arm holds and seats the CLIP.** (whole mechanism, CHAMBER)
- Arm held by the motor, hook the scale at the pipe point and pull up to 1.2 x F (A), 2 s, 10 times. Write how far the claw gives in mm, and whether the motor slips. **Pass:** 10 mm or less (A). **Stop** with this motor: it is driven backwards (stall about 46 N, M).
- Then snap for real: set the pipe, slide the board from 30.3 down to 26.8 in, open the jaws, raise. 10 tries each, narrowest and widest SAMPLE. **Pass** 9 of 10 seated and released cleanly (A). Watch the drive shaft and chain.

**3. BASKET drop.**
- At the BASKET pose, open the jaws: 20 drops on the CAD place, narrowest and widest, then 10 each with the basket 1 in nearer and 1 in farther. Film in slow motion: it should fall straight, not be flicked. Write where its middle crosses the lips, and the gap between claw and near lip (M: 0.7 in).
- **Pass:** 19 of 20, middle within 0.75 in of the opening's centre (`flight.py`: 0.98 or better). The CAD place is about 0.45 in short of centre (0.96), so 1 in nearer should still go in; 1 in farther should mostly miss (about 2 in 10).
- **Adjust** if 0.75 to 1.5 in off: move the stand distance. **Stop and redraw** if the claw hits the lip, or no distance gives 19 of 20.

**4. Picking up, FLOOR and WALL.**
- Narrowest, widest, shortest, longest SAMPLE, 10 tries at each place. FLOOR: offset up to 13 mm either way along it and 4 mm sideways. WALL: hang loosely by the CLIP; move the stand until the back prongs push it about 1 mm, and write that distance. Then swing the arm and shake the board.
- **Pass:** 9 of 10 and none dropped (A). Hold closed 2 minutes: **adjust** if the claw servo is too hot to keep a finger on (A).

**5. Knocks and repeats.**
- Arm level, pull sideways on the claw base (not a jaw) to 45 N, then 70 N, both directions. A robot push is about 45 to 70 N (A); cheeks should take 85 to 105 N (M). **Pass:** no crack, nothing loose, springs back at 70. **Adjust** if it gives between 45 and 70. **Stop** if under 45.
- Then 100 full swings at 60%. Check screws, chain, cables, drive shaft twist, lip and jaw screws. **Pass:** nothing moved.
- Lift the unit by the board or plate only, never the arm or claw.

## 5. If it fails: change these first (`model.py`)

| Problem | First | Second |
|---|---|---|
| 1 squeeze or snap | `GRIP` 17.5 to 17.0 (watch servo heat) or TPU pads | prongs closer: `BACK_STOP` -20 to -19.3 |
| 1 wrist pull | `STOP_R` and `PLATE_R` farther out | pivot insert (`claw_base`, `wrist_bracket`) |
| 2 arm gives | HD Hex for Core Hex (`core_hex`, new mount) | chain tension (`CHAIN_OUT`) |
| 2 snags | `E_CHAMBER` (`E_SNAP + 3.5`) | prongs' 15 and 18.5 in `claw_base` |
| 3 BASKET | stand distance (software) | `BASKET_TH`; `E_BASKET` has 0.3 in left |
| 4 pickup | `AIM` (12) | `JAW_OPEN` (18.6); `WALL_AXIS_Z` |
| 5 side pull | `CHEEK_SCREWS` farther apart | thicker cheeks (`RC0, RC1, LC0, LC1`) |
