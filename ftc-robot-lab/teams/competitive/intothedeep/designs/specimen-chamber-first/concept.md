# specimen-chamber-first: two claws, two lift slides, LEVEL 2

Marks: (s) sourced, (c) computed by `geometry.py`, (a) assumed; unmarked sizes are (a). Inches. x is back from the chassis front face, z up.

## What it does
A claw on a horizontal slide picks one own-colour SAMPLE from the floor or the SUBMERSIBLE and sets it down in the OBSERVATION ZONE to be clipped. A claw on two vertical slides takes each SPECIMEN from the field wall and hangs it on the HIGH CHAMBER. The same slides pull the robot onto the LOW RUNG (LEVEL 2), where passive tongues hold it with power off.

## Sketch
`sketch.svg`: A, chamber; B, LEVEL 2; C, top view with every motor.

## Mechanisms

| Mechanism | How it works | Dimensions | Drive |
|---|---|---|---|
| Drive | mecanum; frame from owned stock | 12.5 long, 16 wide; axles at x 1.8 and 11 | 4 motors |
| Lift | a belt slide each side at x 8; bottom switch each | 15.1 retracted, 19.2 travel (s) | 2 motors, 37.7:1 |
| Lift claw | fixed wrist, two jaws with V faces on the SAMPLE, two arms from the carriages | grip at x -2.5, height 9.1 to 28 | 1 servo |
| Intake slide | belt slide under the lift claw | stowed 11.3 (s), used to 20 | 1 motor |
| Intake claw | pitch, rotate (45 degree steps), jaws that open 2.4: one SAMPLE, never two side by side (3.0) | jaws reach the floor; raised, a held SAMPLE clears the 2 in barrier | 3 servos, colour sensor |
| Prongs | two bars at y +/-7 on one shaft: down to x -3.5 in play, upright at start and climb | 14 apart, z 1.5 | 1 servo |
| Hooks | aluminium plate on the rear of each carriage; inner corner 1.7 behind the front shank, tip 1.2 deep; on a 0.25 hole row | tip inner face at x 13.6 nominal | the lift |
| Tongues | hinged flap on a post at x 10.75; a rung from above pushes it down, it springs back, cannot rotate up | underside z 11.3, tip x 13.25 | none |

Start: lift on its bottom stop, prongs leaning back. Signs: one on each side plate above the wheels, z 3.1 to 5.6. Switch on the left side plate, rear. Webcam on the left column. Hubs upright inside the side plates, visible from above.

## Path of a game piece and jams
1. **Floor or pile to intake claw.** Miss: B lets go and returns to hover; re-aim. Wrong colour: jaws reopen by themselves.
2. **Intake claw to zone floor.** Set down, jaws open. Stuck: press Y again (re-opens and lifts).
3. **HUMAN PLAYER clips it** and hangs it on the wall, always the same way round, only while the robot is out of the zone.
4. **Wall to lift claw.** Miss: right bumper reopens; back off, repeat.
5. **Claw to HIGH CHAMBER.** Not seated: D-pad right again. Crooked: D-pad down, place it back in the zone. With power off every claw pulls open (a).

## One scoring cycle: every press
Gamepad 1 (driver): sticks drive; left bumper held = slow; X = turn to face the chamber; B = turn to face the zone wall. Gamepad 2 (operator) below.

| # | Press | Software then does by itself |
|---|---|---|
| 1 | A | lift to bottom; prongs down; intake pitches to hover, slides to 10 |
| 2 | right stick (slide), bumpers (rotate) | rotates in 45 degree steps |
| 3 | right trigger | lowers, closes, checks colour; if right, raises and retracts; if wrong, reopens and stays |
| 4 | driver: B, drive to zone; operator: Y | extends, lowers to floor, opens, raises, retracts; lift to wall height |
| 5 | driver: up to the wall until prongs touch; operator: right bumper | closes lift claw, raises 3 (CLIP clears the wall) |
| 6 | driver: X, drive to chamber; operator: D-pad up | lift to 28 |
| 7 | driver: prongs on barrier; operator: D-pad right | pulls down to 25 or current limit, opens, lifts 1. Driver backs off |

Other buttons: left trigger = intake retract (abort); D-pad down = lift to wall height. One SAMPLE or SPECIMEN is held at a time: software refuses button 5 while the intake jaws are closed.

## AUTO and end of match
**AUTO:** start touching our alliance wall, outside both zones, preload in the lift claw. Software seats it, then parks in the OBSERVATION ZONE. No presses after start.

**LEVEL 2**, from a RUNG face, about 0:20 left (a):
1. Operator holds both bumpers + D-pad up: prongs upright, intake in, lift hooks to 22 (tip at 20.8, over the 20 rung).
2. Driver backs straight until the rear wheels touch the barrier. The chassis is outside the SUBMERSIBLE ZONE.
3. Operator holds D-pad down. Software pulls while it is held: front wheels roll, rear rises, about crown 17 to 18 the rear wheel passes the barrier top and the robot swings in under the rung, nose down. At 9.6 the rung has passed the tongues and software pays out to 11.3, where the tongues carry it. Release at any point stops.

Removal (R204): two people lift it about 2 and draw it away from the SUBMERSIBLE; the hooks come off upward and nothing latches in that direction.

## Geometry checks (c)

| Check | Result |
|---|---|
| Start box; largest reach | 17.1 long (limit 18); 36.1 x 16 (limit 42 x 20) |
| Lift travel needed / available | 18.9 / 19.2 |
| LEVEL 2 motion, 0.2 steps, rung-to-barrier offset nominal and +/-1, CG x +/-1.5 | pose found at every step; barrier push at most 56 N; final pitch 30 to 53 degrees |
| Final lowest point / over the barrier | 2.5 or more above the floor / 2.5 (barrier 2) |
| Rung past tongue | tongue swings 42 degrees; needs rung top under 10.1, lift pulls to 9.6 |
| Climb force | about 150 N against 331 N stall (45 %) |
| Slide moment at the carriage, hanging | up to 9.1 Nm per side; rating unknown |
| CG from the layout in C | 12.2 kg, x 6.5, z 4.4 (masses a) |
| Lift claw, pull DOWN before front wheels lift | 30 to 48 N (CG x 7.5 to 5.5) |
| Lift claw, push UP before rear lifts | 100 to 160 N |

Motors 7 of 8, servos 5 of 12, Control Hub plus Expansion Hub.

## How it is built
Priced purchases about $1,280 before Driver Hub and gamepads (prices.csv); about 900 g printed.

Order: (1) drive, hubs, signs; (2) lift and lift claw: SPECIMENS can be scored from here; (3) prongs and AUTO; (4) intake slide and claw; (5) measure rung-to-barrier distance, drill the hook holes, fit tongues. Spares: belts, hooks, tongues.

## Unproven, worst first
1. **CLIP force against about 38 N of pull-down.** The manual gives neither force nor CLIP shape. *Test first:* spring scale, real CLIP, 1.05 in pipe. If more: stage mouth-up and seat from below (needs the CLIP's shape to allow it), or add a jaw that squeezes under the pipe (one servo).
2. **Slides taking the hang** (9 Nm per side) and staying level. *Test:* hang 1.5 times robot weight on the hooks on a bench.
3. **Picking from the pile with a claw.** Slower to aim than a roller. *Test:* 60 printed pieces in a 42.75 x 27.5 box, 20 timed picks of one colour from one side.
4. **Rung position against the barrier** (picture-read). The hook throat allows about -0.45 / +0.25 once set. Farther than 0.9 past nominal, the chassis must be shortened to keep 18. *Test:* official CAD or a field.
5. **Wall pickup by eye sideways** (prongs set distance, software heading); wall height unknown. *Test:* 30 grips on pieces students hang.
6. **The climb path itself** is a quasi-static model: swing and impact are not in it. *Test:* plywood side profile with the hooks, a 20 in pipe and a 2 in block.

## Changes after review

| Finding | What was done |
|---|---|
| Driving 1: climb too long; mechanism 1: HIGH hook hits rung | LEVEL 3 dropped for LEVEL 2. Links, ramp, two servos removed. The review's figures put mid-case totals about equal |
| Mechanism 2: LOW hook short, barrier load | Rigid hooks over the rung, lift vertical, front wheels roll; whole path computed |
| Mechanism 5: link stop travel | Gone with the links |
| Mechanism 3: claw tips before seating | Confirmed (30 to 48 N). Stands as risk 1 with two fallbacks. Driving forward to seat is worse: about 20 N before tipping |
| Mechanism 4: packaging and CG | Top view with every motor, hub and battery; CG recomputed from it (6.5) |
| Driving 2: flat tray in a pile; rules 1: second SAMPLE | Roller and tray replaced by a claw whose jaws cannot span two |
| Driving 3: soft narrow feeler; rules G410 roller while feeling | Two wide servo prongs replace the feeler. No chamber protection exists: software holds the preset, driver re-squares |
| Driving 4: wall pickup by eye | V jaws, prongs for distance, heading hold, same staging every time. Sideways stays by eye: risk 5 |
| Driving 5: lift is also climber | Stands (no spare motor port without more weight and parts); bottom switches, spares, shorter gentler pull |
| Driving C6: unstated retract and raise | Every press and automatic step listed |
| Rules 2: start length | 17.1 with jaws and hook tip counted |
| Rules 3, R204: removal | Lift 2 and pull away; no latch to release |
| Rules 4, G420: climb start | Barrier stops the wheels; chassis outside by the barrier's width; risk 4 covers position |
| Rules: signs, switch, webcam, hubs, G403 | Placed above; no actuator commanded at TeleOp INIT |
| Rules: wire, sharp edges, G419/G432 | 18 AWG listed for power; 22 AWG servo and 28 AWG signal leads come with the parts (a); hook edges filed; player works only between visits, in AUTO the player stays out while we park |
