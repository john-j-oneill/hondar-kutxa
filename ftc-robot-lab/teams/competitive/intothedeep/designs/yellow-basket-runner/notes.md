# Notes (not for reviewers)

## Hardest job
I treated the LEVEL 3 climb as the hardest to design and the pile pick as the hardest to perform.

Pick, two ways:
- A: extension + top-down claw with yaw, camera chooses. Chosen: the plan needs exactly one yellow, never a second or an opponent colour.
- B: roller intake with colour reject on the same extension. Faster to acquire, but sweeps in neighbours and needs a motor or CR servo (motors are all used). Kept as the fallback to compare in the box test. The choice of a claw is partly judgment, not evidence.

Climb, ways tried (side-view script):
- latch high on the rear face: front corner drags on the tiles, or the final hang dips below the LOW RUNG.
- latch over the middle of the robot: level hang, but the LOW RUNG can't get out past the chassis.
- fixed vertical lift: the hooks can't get around to the HIGH RUNG. Hence the tilt motor.
- chosen: rear latch at 10 in, pivot 8.5 in forward, 4 in hook reach. Found by a grid search; only a small region works, which is a warning.
Scripts were in scratch space (geom.py, climb.py, grid.py, sens.py); they are side-view statics only: no friction, swing, belt stretch or 3D.

One-arm telescoping pivot (no hand-over) was considered briefly and not modelled: large pivot torque and 43 in height from REV stock.

## Model assumptions
Masses (kg, forward, up): base 4.6 (7.5, 2.5); battery 1.1 (2, 4); lift motors 1.5 (2, 3.5); intake 1.4 (8.5, 6); misc 1.0 (5, 7); slides 1.6 along lift; carriage 0.5 at top. The motors are drawn low and rear; with a shaft at 8.5 in they need chain to reach it. Not detailed.

## Worries
- Start height 17.6 and length 16.8: little room. Width with two slides, latches and mecanum inside 16 is untested; extension must fit between towers (about 9 in clear).
- concept.json max_in is [width, length, height] in use: 54 is bucket top with the lift near full travel (approx).
- The rung crosses the whole robot width behind the rear face; nothing may stick out behind between 0 and 20 in except latches.
- Stage 2 has 1.4 in clearance between LOW RUNG and lift axis at 45 deg against 1.25 needed.
- Printed load-bearing hooks: may need aluminium plate.
- Eight motors leaves none spare; Expansion Hub ding accepted. Dropping the tilt motor would save one motor but not the hub.
- Drop-through of 2 belt slides as a climber is chosen partly from habit (slides are the usual FTC lift).
- Powered holding (gap 4): handled with ratchet and tilt stop.
- Battery sag while climbing on two motors at 48 % stall: check current.
- goBILDA kit price only seen as third-party listings that disagree; left as needs price.
- If the team runs short of time: stop at step 4 of the build order (LEVEL 2, 15 points) and remove nothing.

## Web used
Slide kit specs (goBILDA/ServoCity/RobotShop listing), REV HD Hex motor spec (docs.revrobotics.com), Control Hub page. Part specs only.
