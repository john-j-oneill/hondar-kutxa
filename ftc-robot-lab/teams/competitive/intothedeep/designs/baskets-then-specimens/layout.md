# Layout: baskets-then-specimens

`layout.json`: 169 parts (95 assumed sizes), 24 poses. 8 motors and 6 servos, as in `concept.json`. One check problem left. Inches; u = forward of the rear face. A clean pose is not proof the mechanism works.

## Does not fit

- **Start is 20.09 long; limit 18 (over by 2.09; concept says 17.45).** Hooks reach u -2.45; the intake slide's front reaches u 17.64. The sketch puts the 11.3 slide at u 3.5 to 14.8, and it has to run out 2.8 to put the pitch axis at u 9.7. Moving it back to start legally (rear at u 1.4 or less) runs it into the rear-right lift motor.
- The same geometry at full reach puts the slide front at u 36.4, 7.9 past the pitch axis: 38.89 overall (concept 36.3, limit 42).

## Fits only because of choices the concept didn't make

| Item | What it takes | Clearance |
|---|---|---|
| Intake slide under the arm crossbar and over the lift through-shaft | Only 1.5 of height: placeholder 1.5 section, raised 0.2. The sketch's 2.35-high slide does not fit | crossbar 0.005, shaft 0.015 |
| Lift drive, 3 x 72T gears | Sketch's two end-to-end motors can't both mesh one shaft gear. Motor A at u 4.1, z 4.7; B at u 2.2, z 3.6; shaft z 2.57 (A moved 0.1, B 1.8) | gear to crossbar 0.001; motor B to rear drive motor 0.012 |
| Front drive motors (sketch: u 10.5, chain to the wheel) | Lowered to axis z 1.6, under the intake slide | |
| Hand-over swing | Intake already at u 14.5, arm claw pointing down by mid-swing. Otherwise the claws collide | intake pitch servo touches the 40T at hand-over set |
| Arm wrist servo | Offset 0.9 to 2.6 right of centre, on a longer wrist pin, so the claw servo can pass | 0.02 |
| Lift motor plugs | Motor ends are 0.07 from the slides (arm motor 0.42); the rule of thumb is 0.5. Not solved | |

## Closest working clearances

Tray: intake jaws touch the walls; arm claw servo to SAMPLE 0.03, arm jaws to walls 0.035. CHAMBER: pads on the pipe; hook bar 0.08 at mid-raise, SAMPLE 0.23. Wall: SAMPLE 0.25, bumpers and pads touch. High basket: SAMPLE to rear lip 2.0, arm motor to front lip 1.0 (0.23 at mid-raise). Width 17.0, start height 17.4.

## Placed here (concept gives no place)

- Arm motor behind and above the pivot (u 3.2, pivot + 2), right side; ahead of the pivot it blocks the intake bracket. 40T right of the arm links.
- Hook plates and pad arms on the slides' inner faces. Webcam on top of the hubs, facing left.
- Hubs moved 0.5 outboard. Battery tray, motor mounts, intake slide post, cable guide, pawl and its servo: assumed shapes.

## Text and sketch

- Pitch axis travels u 6.9 to 28.5 (21.6); the sketch's extended slide ends at u 28.5.
- AUTO park at pivot 7.5 puts the hooks 0.125 into the LOW RUNG; they rest at 7.62.
- Hang: the model tilts 14.5 degrees until the slides lean on the LOW RUNG, front wheels 3.8 up (concept 4.1).
- The sketch's top view has the robot's left downward; followed, as it matches the text.

## Depends on assumed sizes

Intake slide section (fit above); motor diameter 1.75 (the 0.012 and front-motor height); gear, sprocket, claw, servo placement, tray and bracket shapes; touch sensors; wall height 12; basket walls and position (from the concept, not the manual). Poses are snapshots: swings were sampled between a few pairs for the hand-over only, not for every path.
