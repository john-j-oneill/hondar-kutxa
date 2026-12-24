# CAD: intake (roller, cheeks, chain drive, funnel, roller cover)

**Print only from robot/cad/print/.** `model.py`. 36 printed parts, 604 g (PETG 388, TPU 216), 27 h (PrusaSlicer, rough). Full check: 0 problems, against the fix-round launcher and drive.

## Changed from interfaces.md

| What | Now |
|---|---|
| Core | An 8 x 8 x 1 aluminium square tube (to buy) over the 5 hex shaft, 301 long. Still 13 dia |
| Finger discs | 3 fingers each, snap on the tube through a slit; turn each 90 degrees from the last |
| Lip | A flat TPU strip screwed under the floor; nose at Y 131, Z 3 |
| Roller cover (new) | Two PETG pieces. Right: one slope (Y 103, Z 245.6) to (215, 214), X -25..161, slotted. Left: a ridge over the motor and its plugs, up to Z 260.5, X -161..-25 |
| Motor screws | (191, 233.9), (183, 247.8), (167, 247.8), (159, 233.9): all clear with the chain on |
| Cheek screws | 6 a side, Z 80 and **Z 98** (the drive draws the inserts) |
| Guard screw | (148, 227) moved to (146, 215) |
| Brace screws | M3x10, not M3x12 |

## Assembly order

1. Inserts: cheeks (from outside), cover tabs, floor halves (from below). Tap the brace's 4 end holes M3. Slide 3 extrusion nuts into its top slot (X -90, -12, 90).
2. **Funnel before the launcher, lip on.** Lip on the two floor halves (6 x M3x8): one part 298 wide. Fix it to the drive's inner plates (4 x M3x6) before the drive sides are joined to the launcher; it cannot go in afterwards.
3. After the launcher: cheeks on the plates, **before the front wheels** (12 x M3x10, thread locker or lock washers). Brace between them (4 x M3x10).
4. Motor: 25 mm stub in, **tighten its set screw**, then 4 x M3x10 into the left cheek, motor low in the slots. Label it 4:1 + 5:1: same build as the drive and ramp motors.
5. Roller: right hub on the shaft, tube into it, left hub. Snap on 20 discs and 4 spacers (spacers in the four slots the ramp's first roller uses). Press bearings into the blocks from the inner side, blocks on the shaft, short left, long right. Collar at 170, hub tight against the right bearing (M3x6 set screw), collar tight against its end.
6. Blocks into the slots from the front (4 x M3x8). Sprockets, 44 link chain, push the motor up and tighten, chain on. Guard (2 x M3x8); its end face keeps both sprockets on.
7. Cover, last: each piece down onto the brace (right 2, left 1 x M3x8, through the holes in its top) and one M3x10 through the cheek from outside.

**Roller out (about 3 min, assumed):** guard, master link, 4 block screws, pull forward. The cover stays on. **One disc:** pry it off and snap the next on. **Cover off (needed for the lid and the motor):** 2 or 3 screws a piece.

## Balls on top (dropped on the joined CAD, fingers held still)

Without the cover the same script finds the review's traps (23 and 14 deep). With it, **no ball rests on the intake**. Left on the robot: the launcher's hood top, about (0, -156, 313), holds a POLLEN 9 deep (launcher's parts); a 2 mm dimple at (92, 82). NECTAR: none.

## "Full" and a 5th ball: for the programmer

Reverse the intake only; the ramp stays stopped. All estimates (ball at 0.6 m/s after 0.1 s to start): a 0.25 s reverse pushes a ball at the mouth about **90 mm** forward; 0.4 s about 180. The fingers lose a POLLEN once its centre passes Y 214 (NECTAR: 252). The 4th POLLEN sits about Y 105, a 5th about Y 170. So **0.25 s** throws out a 5th and leaves the 4th near Y 195, still under the roller: accept 3 if it drops off. A third NECTAR needs about 0.3 s. Don't run the intake forward again while full. Test with 8 balls and set the time.

## Screws (41) and inserts (15, plus 16 in the drive's plates)

M3x6 4, M3x8 15, M3x10 22 (no M3x12). Set screw M3x6 1. 3 extrusion nuts.

## Shaft, fingers, funnel

- Bare hex stays bent from about 33 N mid span; with the tube, 175 to 250 N (computed, yields assumed). **Carry a built spare roller.**
- Fingers 67.5 long, 3.0 to 2.4 thick. All forces are estimates (TPU 26 MPa assumed): POLLEN pick-up 0.4 to 0.8 N against 0.2 needed; at 10 MPa thicken to 3.6. NECTAR gives up to 2 at the core. Discs will wear.
- Two POLLEN side by side could arch at Y 102; fingers overlap them by about 37. Test.

**Spares:** 20 discs, 4 spacers, 2 end hubs, 2 bearing blocks, lip, guard, both cover pieces.

**To measure or buy:** square tube (8.0 outside, 6.0 inside), chain width, motor set screw angle, motor plug length (25 assumed under the left cover), ball mass and give, TPU stiffness. Print one disc first.

## Review findings

| Finding | Done | Still open |
|---|---|---|
| Rules 2: balls rest on the fingers | Cover, with the dip beside the motor closed; drop test above | Real balls on the built robot. The cover hides part of the roller from the drivers; only the right piece is slotted |
| Rules 4: 4th and 5th ball | Reverse times above | No hard stop; bench test |
| Assembly 3: motor screw under the chain | Upper four face holes; a straight key checked at both slot ends | None |
| Structures 6: side hit on a cheek | Second row at Z 98; outward arm 28 instead of 10 | Pull test. The row needs the drive's 6 new inserts |
| Assembly 6: hidden frame screws | The Z 98 row is reachable with wheels on; the Z 80 screws at Y 150 and 190 are not | Thread locker or lock washers |
| Assembly 7: screw lengths | M3x12 gone | M3x6 stays (funnel tabs) |
| Joining: funnel order, tapped brace ends | In the order above | None |
| Guessed masses | Brace, chain, sprockets, short bearing given `mass_g` (brace from its volume; chain from the drive's figure; sprockets assumed) | Weigh them |

**Worries:** the lid cannot lift without taking the cover off, so balls stuck under it take about a minute longer. The left cover stands 260 high, the tallest thing at the front. Cover flex and rattle are untested.
