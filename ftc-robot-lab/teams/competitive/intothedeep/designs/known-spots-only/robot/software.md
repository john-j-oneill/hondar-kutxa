# known-spots-only: what the program must do

Nothing here has run on a robot. Poses are from the CAD; times are computed from assumed speeds.

**OpModes:** `TeleOp`, `AUTO 1+0`, `AUTO 1+1`, `AUTO 1+2`. No default: drivers pick and INIT one every match (INIT TeleOp if no AUTO). Same code for red and blue (field turns 180).

## Devices (set every direction and servo position on the bench)

| Port | Device | Positive means |
|---|---|---|
| Control Hub motor 0, 1, 2, 3 | front left, front right, rear left, rear right | robot forward |
| Expansion Hub motor 0, 1 | lift A (read its encoder), lift B (same shaft, same direction) | up |
| Expansion Hub motor 2 + encoder | arm | claw up |
| Expansion Hub servo 0, 2, 4 | claw (open/closed), wrist (A/B), latch (out/in, +/-45 deg) | |
| Expansion Hub digital 1, 3 | arm touch (arm at -46.6), lift touch (lift 0) | pressed |
| IMU | logo up, USB right: holds heading | |

Scales: lift 4.41 counts/mm, arm 3.2 counts/deg, drive 2.24 counts/mm (REV figures). No camera.

## Buttons and what follows (lift mm; arm deg, 0 level; wrist stop)

| Press | Action |
|---|---|
| A, FLOOR | arm -41, wrist A, lift 8; open claw if empty |
| B, WALL | arm -46.6, wrist B, lift 170 |
| X, CHAMBER | arm -46.6, wrist B, lift 595. Driver is backed off |
| Y, BASKET | arm +55, wrist A, lift 688. Raise first, then drive in |
| D-pad left, RE-ZERO | see Limits. Not while hanging |
| Right bumper, CLAW | toggle. Opening at FLOOR: lift 8 first, because open jaws hit the decks at 50 to 90. Closing at FLOOR: lift 85. At WALL: lift 271, back 6 in |
| Right trigger, SCORE | CHAMBER 1st: lift 506, stop, driver looks. 2nd: open, lift 595, back 6 in. BASKET: open, back 8 in, FLOOR. FLOOR: open |
| D-pad up/down | lift +/-25 |
| Left bumper, HANG UP | arm +90, lift 381 |
| Start, HANG | also resumes a hang that stopped partway (left bumper goes back up instead); otherwise only from HANG UP, ignored with A or B held: lift to 0, then latch |
| Back, CANCEL | stop all motion; press again to release latch |

Sticks drive and turn. After any back-off, start the lift before the arm swings. To hang: back up until the rear wheels meet the barrier; float the drive motors during HANG.

## Limits

- Lift: never past 690 (no top sensor). Slow within 50 of each end (assumed), except during HANG: at low power the lift would stall under the hanging robot. Cut power within 0.25 s of a stall. No power cap.
- Sticks reach a third of full speed with the lift above 150. SCORE is ignored until lift and arm have arrived.
- Arm: 60% at most, except holding at CHAMBER. At CHAMBER it must hold 30 N at the pipe; if it is still pushed 5 deg off, stop and lift. Jaws closed while lift passes 50 to 90. Never arm -46.6 with lift near 0 (claw hits the floor).
- **Lift above 150: speed changes 0.2 g at most (1.96 m/s², 4400 counts/s²)** in driving, braking, strafing, stick release and CANCEL. It tips backward near 0.3 g at BASKET.
- Start of match: assume the start pose (lift 30, arm -41); nothing moves before PLAY, except that AUTO's INIT closes the claw on the preload. If the lift sensor is pressed at INIT, zero the lift there. TeleOp after AUTO keeps the encoder zeros. To re-zero (hold D-pad left 1 s): lift to 150, arm to its sensor, arm up to -20, lift down to its sensor, then FLOOR. The arm must not stay at -46.6: that puts the claw into the TILES.
- AUTO stops itself by 30 s. No powered movement until TeleOp starts.

## AUTO

**Third SPIKE MARK: the robot cannot pick it.** It is about 4 in from the end wall and the robot is 8.4 in from centre to side. So AUTO is 1+2, not 1+3.

1. From the start pose (side wall, below the NET ZONE tape), drive to BASKET while raising. Stubs on both corner walls. Open. Back 8 in.
2. Lower to FLOOR while driving on to the mid-field SPIKE MARK (Y 48). Drive straight in (0.65 in from the next SAMPLE). Close, lift 85.
3. Drive back, raising. Stubs on walls, open, back 8 in. Repeat for the middle mark (Y 58).
4. Drive to the +Y LOW RUNG, lowering. Touch it and stop. Arm 0, wrist B, claw closed, lift 340. Drive in until the stubs stop on the barrier, then **cut the lift's power and let it settle** on the rung, at lift about 277 (computed). Never drive it down hard: that lifts the front wheels. If friction holds it up, use a small limited push. TeleOp raises the lift 40 at PLAY, before anyone drives, or the claw catches the rung.

Before each trip: if less than 10.5 s is left (use your own timings), go to step 4.

**Overlap, to win back time.** Raising: go to a point 8 in short of the walls, arm and lift moving, wait there if not up, then creep in. Never raise while seated. Lowering: back 8 in first, then lower (arm 0.2 s after lift) while driving on. Jaws close and open standing still.

| Middle case, s (23 in leg at 28 in/s with 0.2 g = 1.18; lift one way 1.35) | Stand still | Overlapped |
|---|---|---|
| Drive and raise | 2.53 | 1.99 |
| Back off, lower and drive out | 2.53 | 1.82 |
| 1+3, as modelled, with rung | 32.4 | 26.7 |
| **1+2** (turning not counted) | 24.6 | 20.2 |

`match_model_built.json` gives 29.5 s for 1+3 standing still, but its 0.82 s legs break the 0.2 g limit. Turning is in neither. Slow case (20 in/s), 1+2 overlapped: 26.6 s. The arm needs about 100 deg/s to finish inside these legs: time it.

## Drivers' rule for G410 (no skirt is fitted)

**Holding a piece: never drive over a loose SAMPLE, and never push one aside. Go round.** The second driver calls "under". If one goes under the front: stop, do not turn or strafe, back straight out until you see it, go round. Only the centre gap (82 mm) lets one pass the front motors; a crosswise one jams there. If it comes with you, set your own piece down. To reach a third SPIKE MARK SAMPLE, push it away from the wall first, **claw empty**.

## First measurements on a real field (in this order)

| Measure | Changes |
|---|---|
| Barrier outer face to LOW RUNG centre (9 mm assumed). **Before cutting hooks** | `BARRIER_OUT`, `BARRIER_Y` in the CAD; above 9.3, shorter stubs |
| CHAMBER pipe beyond the barrier face (needs 0.5 in) and height | CHAMBER arm angle (once, -35 to -61), snap lift (445 to 577) |
| BASKET centre from each wall, W; lip heights | stub half spacing = 1.414 W - 2.1 in; BASKET arm 42 to 63, lift 635 to 690 |
| Wall height and rail | WALL lifts (170, 271); stub length until prongs push the SPECIMEN 1 mm |
| SPIKE MARK places from the corner; tile grip | AUTO distances; drive counts/mm |
| RUNG height | HANG UP lift (381) |

Measure the CLIP's snap force on the bench before any of this (`../cad/test_plan.md`).
