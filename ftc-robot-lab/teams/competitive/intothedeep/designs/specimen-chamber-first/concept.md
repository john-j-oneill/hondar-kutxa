# specimen-chamber-first: front claw, low intake, one lift that also climbs

Marks: (s) sourced, (c) computed, (a) assumed; unmarked sizes are (a). Inches. x is back from the chassis front face, z up from the floor.

## What it does
A roller intake on a short horizontal slide takes own-colour SAMPLES from the floor or the SUBMERSIBLE and sets them down in the OBSERVATION ZONE for the HUMAN PLAYER to clip. A claw on a two-slide lift takes each SPECIMEN from the field wall and hangs it on the HIGH CHAMBER. The same lift climbs to LEVEL 3 in two pulls, using hooks on short links and two passive one-way tongues.

## Sketch
`sketch.svg`: A, chamber hang; B, end of climb; C, top view.

## Mechanisms

| Mechanism | How it works | Main dimensions (a) | Driven by |
|---|---|---|---|
| Drive | 75 mm mecanum, short frame from owned extrusion and channel | chassis 13 long x 15-16 wide | 4 HD Hex |
| Intake slide | 2-stage slide, under the claw and under the rear ramp line | 11.3 stowed, about 13.7 travel | 1 HD Hex, string |
| Intake head | top flap-wheel roller over a thin tray; tilts to clear the 2 in barrier; colour sensor | mouth 4.2 wide, so a SAMPLE enters either way | 2 servos (tilt, roller) |
| Lift | one 2-stage 336 mm belt slide each side, at x = 5 | 15.1 retracted, 19.2 travel (s) | 2 HD Hex, 37.7:1 (c) |
| Claw | fixed wrist, grips the SAMPLE of a SPECIMEN, on an arm from both carriages | 9 arm; grip at x = -4; height 9.7 to 28 (c) | 1 servo |
| Climb hooks | one link per carriage, pivot at x = 5, 7.6 long. Rests rearward and level on an elastic stop that can yield downward. Under load it swings up to a hard stop at 71 degrees, putting the hook at x = 7.5 | hook reaches x = 12.6 unloaded | 1 servo each (pulls a string only) |
| Tongues | hinged flap at x = 7.5, z = 14.2 on each lift column. A rung from above pushes it down; it springs back and cannot rotate up | about 2 long | none |
| Rear ramp | side plates cut from (x 7, z 13.5) to (x 13, z 4). Nothing is behind that line | 58 degrees (c) | none |

The centre of mass must be near x = 7.5. Tongue, link stop and pivot holes are drilled from the measured value.

## Path of a game piece and jams
1. **Floor or pile to intake.** Driver extends, lowers, runs the roller. Jam or wrong piece: hold reverse (automatic on wrong colour).
2. **Intake to OBSERVATION ZONE floor.** Tray touches the floor, roller reverses; the piece is set down, not dropped. Jam: reverse again, then tilt up and down while reversing.
3. **HUMAN PLAYER clips it** and hangs it on the wall. They may not reach in while the robot is in the zone, so they work between visits.
4. **Wall to claw.** Drive in with the claw at wall preset, close, lift. Miss: open, back off 3 in, re-approach.
5. **Claw to HIGH CHAMBER.** Arrive above the pipe, lift pulls down, claw opens. CLIP not seated: driver pulses the pull-down again. SPECIMEN crooked in the claw: set it in the OBSERVATION ZONE and re-stage.

With power off, pieces pull free of claw and roller (a).

## One scoring cycle
Start at the chamber just after a hang, front facing it. **Software** lowers the lift; **driver** extends the intake under the LOW CHAMBER into the SUBMERSIBLE and picks one SAMPLE. **Software** checks colour. **Driver** drives to the zone, presses eject (software lowers, reverses, retracts), drives the claw onto the waiting SPECIMEN, closes, drives to the chamber. **Software** raises to 28. **Driver** squares up using the intake, extended 2 in, as a feeler against the barrier, then presses score (pull down to 25, open).

## AUTO and end of match
**AUTO:** preload SPECIMEN in the claw (preloads may exceed the start box), drive to the chamber, hang it, park in the OBSERVATION ZONE. Encoders plus AprilTags.

**Climb**, started at about 0:25 (a), from a RUNG face:
1. Lift to carriage pivot z = 21.5. Links rest rearward. Back up until the rear wheels touch the barrier: hooks are over the LOW RUNG, chassis outside the SUBMERSIBLE ZONE.
2. Pull down to 6.2. Links swing up to their stops; the robot swings under the rung. The LOW RUNG pushes past the tongues from above. Pay out 0.8 so the tongues carry the robot (bottom about 5.8, off the floor).
3. Raise. Hooks lift off the LOW RUNG; unloaded links fall rearward to rest. Links passing the rung are pushed down and spring back. At 24.5, servos pull the links up: each hook arcs from behind, over the HIGH RUNG.
4. Pull down. The ramp pushes the robot about 6 in away so the LOW RUNG slides off the back. The HIGH RUNG passes the tongues. Pay out 0.8 and rest on them, power not needed.

If step 3 or 4 fails, the robot stays on the LOW RUNG tongues (LEVEL 2).

## Geometry checks (all computed by script from assumed layout; field heights sourced)

| Check | Result |
|---|---|
| Start box | 16 wide, 17 long (13 chassis + 4 claw), 16.5 tall; limit 18 |
| Largest reach | 29.7 long x 16 wide; limit 42 x 20 |
| Claw at chamber (pipe top 26) | 28 approach, 25 pull-down |
| Claw at wall (wall 10-14, a) | 9.7 up; 10-14 is inside range |
| Intake reach past the front face | about 16.7; SUBMERSIBLE half-length 21.4 (s) |
| Carriage travel needed / available | 18.3 / 19.2 |
| LOW RUNG pull | hook 1.5 above rung; end of pull leaves bottom at 5.8 |
| HIGH RUNG | rung 30.2 in robot frame, hook goes to 31.7 |
| LEVEL 3 bottom | 21.8, so 1.8 above LOW RUNG top; tilt up to 12 degrees allowed |
| Centre-of-mass error tolerated (x) | 1.65 (CG height 6.4, a). Current mass list gives x = 7.1 at 11 kg (a) |
| Lift force, 12 kg robot (a) | about 200 N needed against 331 N stall: 60 %, about 5 A per motor (c) |
| Servos | 2.5 W mechanical (c), 2.1 A stall (s): within 8 W and 4 A |

Power: 7 of 8 motors, 5 of 12 servos. Control Hub plus Expansion Hub.

## How it is built
Bought: mecanum set ($160, s), two slide kits ($149.99 each, s), Control Hub ($350-375 listed, s), intake slide, colour sensor, webcam, aluminium for hooks (need prices). Owned: motors, servos, extrusion, wheels for the intake, Expansion Hub. Printed: side plates, intake head, claw, saddles, mounts.


Order: (1) drive base and hubs; (2) lift slides and claw: the team can score SPECIMENS from here; (3) AUTO; (4) intake slide and head; (5) weigh and balance, then tongues and links, LOW RUNG first; (6) HIGH RUNG.

## Unproven, worst first
1. **The two-pull climb.** Nothing has checked the swing, the ramp slide-off, the links yielding, or the robot's pitch while it swings. *Test:* two pipes at 20 and 36, a plywood side-profile robot with 12 kg, links and tongues, pulled by hand winch; then repeat with a real SUBMERSIBLE's uprights in place.
2. **Slides carrying the robot** (about 100 N and 4 Nm per side at the carriage; belt and carriage ratings not checked). *Test:* hang 1.5 times robot weight from one side on a bench.
3. **CLIP force and alignment** (manual silent). *Test:* spring scale on a real CLIP and 1.05 in pipe; claw mock-up with a fixed wrist.
4. **Field measurements:** rung position against barrier face, pipe offset, wall height (picture-read or missing). The hook reach of 12.6 depends on them. *Test:* measure a field or official CAD; hole row on the link.
5. **Intake on a pile** with a top roller and tray. *Test:* 60 printed pieces in a 42.75 x 27.5 box.
6. **HUMAN PLAYER clipping time.** *Test:* stopwatch with real pieces.
