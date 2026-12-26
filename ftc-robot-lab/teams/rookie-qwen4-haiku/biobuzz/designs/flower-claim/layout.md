# flower-claim: blocky layout (v2.2)

Files beside this note: `layout.json` (71 parts, 6 poses: start, drop, half, scoop, place, score), `clashes.json` (56 overlapping pairs), `layout/*.step`. Basis count: 45 sourced, 8 computed, 18 assumed. Robot frame, inches: x forward, y left, z up, origin on the floor under the middle of the start box. Head, arm and wrist use level-head kinematics (wrist pitch not modelled). `scripts/layout.py` exits with problems; the list below is what is left after fixing modelling errors.

## What fits

- Start (STOW) 15.9 long, 13.5 wide, 17.6 high. Inside the 18 in start cube the script checks against.
- PLACE: head floor front edge at x 11.85 clears the backstop plane 11.89 by 0.04 (concept: 0.04). Stop wall face 11.82 leaves 0.07 to the backstop plane. NECTAR N1 seated at x 9.95 (0.05 from the bore centre at 10.0) clears the stop wall by 0.07.
- Drop: POLLEN lands at x 8.41, 0.51 from the chassis front (concept: 0.51).
- Every pose is inside the rule envelope 24 x 18 x 29 (fact limits), with 28.1 high at PLACE.

## What does not fit (true faults, from `clashes.json`)

1. **STOW head sits inside the chassis.** The sketch puts the wrist at z 5.0 and the PLACE fork is 3.2 in long, so a level head at STOW has its floor at z 1.4 to 1.8. It overlaps both front drive motors (1.3 cu in each), the battery (3.8 cu in), the deck (fork, POLLEN D lane, 0.7 cu in). The text says the head nests in a deck cradle 0.05 in above the deck. That needs the wrist near z 7.6, which with the stated elbow at z 16.04 lands the wrist on the shoulder. The two cannot both hold.
2. **DROP plate is inside the deck.** The stated wrist z 7.0 puts the floor underside at 3.42, 0.6 in below the deck top (4.0). The text's 0.75 in clearance over the ball (underside 3.55) is also inside the deck. The head clears the deck only at underside 4.0, which is 1.2 in above the ball, not 0.75.
3. **HALF (shoulder moved first) sweeps through the shoulder tower, shoulder motor and rack ball B.** I did not model an elbow-first path. A hand estimate puts the wrist near x 13.9, beyond the field wall at 13.0.
4. **SCOOP** overlaps the deck, rear crossbar, battery, control hub and rack ball B (up to 1.3 cu in on the hub against the wrist servo). The concept gives no SCOOP arm angles. With the head level on the floor, floor 0.45 at the chassis rear, the forearm must cross the chassis. Its overall length is 20.1, against 22.9 in the text.
5. **PLACE and SCORE: the forearm meets the head from below.** The forearm passes through the rear block of the head plate (0.13 cu in) and N2 in the lane (0.73 cu in). The wrist servo sits over N1 and N2 (0.29 and 0.25 cu in). This is the scoring pose, so it is the most important fault.
6. **Size.** STOW length is 15.9 against 15.7 in the text; the elbow motor's front face (x 8.14) sets it. Width is 13.5, not 13.2, because the rear axle is 13.5 long and ends 0.16 past the wheel faces. PLACE height is 28.1: the wrist top is 27.0 in the sketch, against the stated maximum 26.0 and structure top 25.8. The rule envelope (29) still holds.

## Parts the concept did not place (best free spot)

- Battery, control hub and switch: inside the chassis under the deck.
- Shoulder and elbow motors on the +y side, each on a bracket. Shoulder and elbow gear pairs (two stages each): shoulder at x 1.8 on the +y side; elbow at x -0.5 on the -y side, moved there to keep STOW length.
- Wrist, trap and blade servos with 2.15 in ears (placeholder).
- Rack pocket A at (-3.6, 2.8, 5.4), beside B and C (the sketch shows only B and C).
- Two robot signs (6.5 x 2.5 in, minimum size from the concept) on the outside of the rails at y +/-6.05. The team number is not known, so these are not final.
- Chassis: 13.0 in rails (the BOM says 420 mm, 16.5 in, so they must be cut), a deck plate and a rear crossbar.
- Not modelled: flower pipes, tiles, perimeter wall, rack pocket ring, drop rig. The flower rings appear only in PLACE and SCORE.

## Text against sketch

- Head: "nested in deck cradle, 0.05 in clearance" (text) against the sketch's head at z 1.4 to 3.8 (inside the chassis). See fault 1.
- Fork: the sketch's fork apex is 1.2 in above the head at STOW and 3.2 in at PLACE, so the head is not rigid on the fork. The layout uses 3.2 in.
- Height: "max_in h 26.0 = structure, crown 25.8" (text) against the sketch's wrist at 27.0.
- Width: 13.2 in (text) against 13.5 in (rear axle, see fault 6).

## Moves and ok_with

- Rear wheels moved from the sketch's x -6.5 to -6.0 (0.5 in, the sketch position being approximate). As drawn, the wheelbase plus wheels is 16.0 long; at -6.0 it is 15.5 (symmetric 1.27 in overhang each end, as the text says).
- STOW head moved 0.2 in back from the sketch to keep it inside the start cube.
- `ok_with` is used only for real joints: pins through links, bracket bolted to link, panels sliding into pockets in the plate strips (assumed pockets, drawn only at open poses), and a servo on the forearm end. None hides a clash in `clashes.json`; the reasons are in each part.

## Results that depend on a placeholder

- Servo ears (2.15 in), servo body (sourced), links 11.5 in, head plate 0.4 in thick, backstop 4.0 in wide, middle-ring hole 4.0 in (gaps #3 assumption). Ring outside diameter 4.8 in comes from the 2.40 in radius to the opposite edge (field-66).
- Faults 3 to 5 depend on the wrist pitch, which is not modelled. A pitching wrist may change them. Not tested.

## Checked by eye

Start (corner), PLACE (side) and SCOOP (side) were rendered to `/tmp/claude-0/s/510045132956/scratchpad/qh/l3/shots/`. DROP, HALF and SCORE were not viewed. The generator is `/tmp/claude-0/s/510045132956/scratchpad/qh/l3/gen.py` (scratch, not kept). A clean script run would not prove the mechanism works; this run has faults.
