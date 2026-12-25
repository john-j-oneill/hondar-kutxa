# Notes

## Earlier rounds
v1 claimed LEVEL 3 while hooking the HIGH RUNG from the tiles (score-47 forbids). v2 kept a 13 degree leaning lift, claw-to-claw hand-over and LEVEL 2.

## Review round: what I checked and agreed with
- Hand-over: confirmed. Arm grip (17, 10.5) and intake grip (17, 10.25) were the same spot, and the 180 degree flip swapped the piece's ends. A real error of mine; my check never compared the two claws. Fixing the offset would still leave two grips plus a CLIP on 3.5 in, so I removed the need: tray for SAMPLES, wall for SPECIMENS (my v2 rejected wall pickup only because the arm could not reach with the lean).
- Lift drive, slide depth, wall-plane crossing, CHAMBER push load: agreed. The lean only served the dropped LEVEL 3 path, so it is gone.
- LEVEL 2 kept (v2 reason unchanged: two-stage LEVEL 3 not designed). The drive coach's "make the hang optional" is the build order.

## Choices and rejected
- Arm on a motor, not two servos: wrist at 6 in plus a longer reach, and the 8th motor was free. Costs: no spare motor port; a chain.
- Tray versus intake claw passing directly: a tray costs one step and removes the two-claws-one-spot problem.
- CHAMBER by lowering the lift, not driving.
- AUTO LEVEL 1: arm touch no longer reaches forward past the front face; hooks reach the LOW RUNG from behind with the chassis outside.
- One intake slide, not a pair: room for the tray and claw. Side load from the offset claw is a risk (not analysed).
- Habit: mecanum, belt slides, colour sensor. Chosen partly from habit.

## Worries not in concept.md or only briefly
- 14 kg is a guess; lift motors at 57% of stall before friction is not generous. If the pull stalls, the fallback is one more reduction stage, which slows the lift.
- Expansion Hub ding (brief-12).
- Intake cantilever: claw 3.4 in off the slide axis at up to 19 in extension. Sag and yaw play affect the tray drop.
- Intake slide pulley on a 5 mm Sonic Hub: assumed to fit, as for the lift pulleys (reviewer says the kit pulley takes goBILDA's Sonic Hub).
- 72T centre distance 43 mm assumed from gear pitch; only 4 72T gears, 3 used.
- Arm motor on the moving crossbar adds mass and a long encoder cable.
- The arm has no absolute sensor: it homes by starting vertical in AUTO; after a brown-out it must be re-zeroed.
- Geometry script treats slides, motors and claws as boxes/points; the intake cable, hub plates and chain runs are not modelled. The intake motor chain run to the slide pulley is not drawn in detail.
- Climb sim is 2D with no friction; pitch 10 degrees tilts the robot, hooks must stay seated.
- G420 margin depends on picture-read RUNG position (y 14.4).
- Flight model ignores sample orientation, so the upright hold's benefit (+/-1.8 vs +/-0.8 in) is geometry only.
- Lateral basket position rests on the two-wall touch.
- Wall pickup assumes the SPECIMEN hangs on the field side of the wall with the sample below the CLIP; wall height 10 to 14 covered by pivot 4.5 to 9.5.
