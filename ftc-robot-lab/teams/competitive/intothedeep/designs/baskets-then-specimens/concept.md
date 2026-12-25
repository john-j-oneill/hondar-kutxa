# Concept: baskets-then-specimens

S sourced, C computed (`geometry.py`, `flight.py`), A assumed. `u` = inches forward of the rear face, `z` = height.

## What it does

A forward slide claw collects SAMPLES into a small tray. A claw on a motor arm, on a vertical two-sided lift, takes them to the HIGH BASKET off the rear, and takes SPECIMENS off the wall to the HIGH CHAMBER. Hooks on the lift top pull the robot up by the 36 in RUNG for LEVEL 2.

## Mechanisms (`sketch.svg`; sizes A unless marked)

| Mechanism | How it works and main sizes | Drive |
|---|---|---|
| Drive | Mecanum, 15 long x 17 wide, open in front, corner bumpers 1.5 in behind the frame, 96 mm wheels (S) | 4 motors 4:1+4:1 |
| Intake | One belt slide right of centre (288 mm retracted, 696 travel, S), claw bracketed to the centre line; pitch axis z 6.5, 5.75 to grip, u 6.9 to 28.5 | 1 motor 3:1+3:1, chain; 3 servos |
| Tray | Printed V at u 9.7, floor z 0.75; piece lies flat, long side front to back | none |
| Lift | Two vertical 4-stage belt slides (384 mm retracted, 976 travel, S), 12.5 apart, stages about 60 mm deep fore-aft. One 5 mm hex through-shaft carries both pulleys on Sonic Hubs; two motors above it drive it by 72T gears 1:1. Bottom limit switch | 2 motors 5:1+5:1; ratchet, 1 servo |
| Arm | Crossbar ahead of the slides, pivot u 5.5, z 4.5 to 42.5. Arm (6 to wrist, 2 to grip) bolted to a 40T sprocket, chain from a motor on the crossbar. Wrist holds the claw level or points it down | 1 motor 5:1+5:1, 10:40; 2 servos |
| Pads, hooks | Carriage pads at u -1.5 with touch sensors. 1/4 in aluminium J hooks, edges rounded, on both slide tops, 12.5 above the pivot, reaching u -2.45, with touch sensors | by lift |

8 motors, 6 servos, Control Hub plus Expansion Hub. Battery low at the rear, hubs stacked front left, switch on the left side, signs on both sides outside the lift. Leads run up the lift in one guided loop.

## Path, buttons, software

Driver 1 drives. Driver 2: left stick intake reach, right stick claw yaw, and the buttons.

| Step | Press | Software by itself | Jam |
|---|---|---|---|
| Collect | Collect (A), or High collect (B, piece on a pile) | Claw pitches down (90 or 60 degrees), closes, reads colour, pitches up; opens if opponent's | Press again |
| Hand-over | Hand-over (X) | Slide returns over the barrier, sets the piece in the tray, moves to u 14.5; arm comes down, takes it, points up | Undo, repeat |
| Basket | High or Low basket (D-pad up, down); back in; Claw (right bumper) | Lift and arm to preset, claw level so the SAMPLE is upright; lowers once wheels read 4 in clear | On the rim: drive out, collect again |
| Wall | Wall (D-pad left); back in; Claw | Pickup height; on close lifts 3 in | Open, drive out, retry |
| Chamber | Chamber (Y); back in until rumble; Score (right trigger) | CLIP held above the pipe; rumble when both pads touch; Score lowers 2.2 in, opens; stows once clear | Undo lifts, drive out |
| Hang | Hang raise (both stick clicks); back in; hold Pull (both triggers) | Pull runs only while held and with both hook sensors pressed (override: D-pad right) | Release stops |
| Lower | hold Lower (both bumpers) | Motors lift slightly, pawl releases, lift pays out | |

Also: Undo (back) reverses the last step; Stow (start) returns to carry, lifting off the RUNG first. Acceleration capped with the lift above 20 in; soft limits; intake locked while the arm holds; TELEOP INIT moves nothing.

One basket cycle: aim, Collect, Hand-over, High basket, back in, Claw. One chamber cycle: Wall, back in, Claw, Chamber, back in, Score. Our SPIKE MARK SAMPLES go to the OBSERVATION ZONE from the intake claw. We are never in that zone while the HUMAN PLAYER is; they hang the SPECIMEN while we are away.

## AUTO and end

AUTO: start against our side wall outside both zones, one off-field yellow SAMPLE in the arm claw. Score it and three yellow SPIKE MARK SAMPLES. Then arm up, back to our LOW RUNG with the pivot at 9.5, lower to 7.5: the hooks rest on it (LEVEL 1). Rear face y 16.1, zone edge 13.75. Ends inside 30 s; nothing moves in the transition.

End: rear to our RUNGS, Hang raise (hooks z 37.5), back until rumble, Pull until the pawl holds (hooks z 29.5). Robot is 4.1 in up, leaning on the LOW RUNG. To back out before leaving the tiles: release, Hang raise, drive off. With power off after the match: two people lift it (14 kg A) about 1 in off the hooks. No LEVEL 3 (score-47 needs a second hook system).

## Geometry checks (C)

- Start 17 wide x 17.45 long x 17.4 high: arm vertical, intake claw held by its servo at 60 degrees (grip u 12.6). Longest 36.3 of 42.
- Every move between presets, sampled along the whole path, with and without a SAMPLE, against layout boxes, intake, walls, basket, pipe and RUNGS: no hits. Boxes do not overlap.
- Basket: grip over the opening centre at z 46.7, SAMPLE z 44.9 to 48.4 (lips 43 and about 45), fore-aft room +/-1.8 in. Nothing crosses the wall plane (hooks 1.4 in inside).
- Drops (`flight.py`, no orientation or bounce): baskets 0.98 with bumpers on both walls, 0.40 to 0.72 if 1 in short; OBSERVATION ZONE 0.99 to 1.00.
- Hang, 2D, no friction: no jam for centre of mass +/-1.5 in fore-aft, +15% mass, hook +/-0.35 in. Lift motors 1.31 of 2.30 Nm each. Pawl 88 N. Slide-base bending 16 Nm (both), 27 worst case; CHAMBER 6 Nm.
- Arm: 7.8 Nm stall, gravity needs 0.55, 51 N at the CLIP. Lift up, braking while reversing tips it above 0.27 g.

## Build

Printed (PETG where loaded): jaws, brackets, arm links, tray, crossbar ends, lift base brackets (also braced by extrusion at two points), motor mounts, ratchet and pawl on a metal hub, panels, bumpers, a spare wrist and claw. Bought: `concept.json`, about 1,500 USD with Control Hub. Owned: motors, servos, Expansion Hub, kit metal, gears.
Order: drive; lift, arm, preloads; CHAMBER from the wall; intake and tray; AUTO; hang last.

## Unproven, worst first

| What | Cheap test |
|---|---|
| CLIP has no drawing: one grip must suit wall and pipe, and a downward stroke must seat it | Real CLIP and pipe, printed jaws by hand, spring scale |
| Piece lands square in the tray after a knocked or sagging slide | Card tray, printed claws, 50 tries, 5 degrees off |
| Hang: slides have no bending rating; both hooks must catch | One slide on a board with 7 kg; two pipes, 20 approaches |
| Fit: slide stack, pulley on 5 mm hub, gear centres, cable loop | Vendor CAD assembly |
| Basket position read from a picture; slide play moves the claw 0.3 to 1 in | Cardboard basket in a corner, 30 drops, calibrate with lift raised |
| Collecting one piece from the pile by eye | 60 blocks in a taped box |

## Changes after review

| Finding | What was done |
|---|---|
| Mech 1, Drive 1: hand-over | Claw-to-claw removed; tray. SPECIMENS are never handed over |
| Mech 2: lift drive does not fit | Through-shaft, Sonic Hubs, gears; ratchet on a metal hub |
| Mech 3, Drive 5: basket margin, homing | Pivot to 42.5, SAMPLE upright (1.9 in over the lip, was 0.8), limit switch, belt check each match. 1 in short is still poor: stands |
| Mech 4, Drive 4: CHAMBER load, line-up | Lift presses down, no driving push; two sensing pads on the pipe |
| Mech 5: slide depth, intake travel | Redrawn 60 mm deep, vertical; 27.4 in belt slide (18.8 used) |
| Mech 6: electronics, wiring | Layout checked, servo extensions listed. Sensor and arm motor cables need part numbers: open |
| Drive 2: pickup by eye, exposed wrist | High collect, spare wrist set. Aiming by eye stands (no live camera view) |
| Drive 3: hang | Hook sensors, hold-to-run, back-out, lower, built last. Slide bending still needs the test |
| Rules 1 (R101, R102, G303) | Start pose stated: gravity, slide friction and INIT servo hold it; outside both zones |
| Rules 2 (G413) | Lift now vertical; nothing crosses the wall plane |
| Rules 3 (OBSERVATION ZONE) | Stated above. Whether an extension alone counts is not in the manual: stands |
| Rules 4 (G420) | Rear face 16.1 (was 15.4). If the RUNG is at 13.4: face 15.2, bumpers 13.7, 0.05 inside; measure the RUNG and shorten them |
| R606, R609, R611-R616, R401-R403 | Battery, switch, signs placed; isolated frame, 18 AWG, visible hubs |
| R202, R204, R104, R502, G403, G405, G411 | Rounded hooks; lift off to unhook; soft limits; servo settled legal; INIT moves nothing; rejection automatic |

