# Mechanism review: yellow-basket-runner (after the changes)

**S** sourced, **C** computed, **A** assumed. Positions from `layout.json`.

**Earlier findings.** Tilt torque and teeth: **fixed**, tilt removed (lift 45 % of stall; new 45T pair about 37 MPa, C). HIGH RUNG hooks: **gone**. Latches: outer wall, metal pivot and clearance **fixed** (hang 2.8 in up, reproduced), but the wall now needs a support (3). Claw: **fixed** in form (vertical drop, 2.6 in jaws, camera); picking from a pile is still unproven. `flight.py`: 0.99 docked, 0.80 to 0.87 with the basket 1 in off, 0 problems; it does not model the bucket.

## Findings, worst first. None needs a change of concept.

1. **The bucket cannot pour (missed in my first review).** It has 1.85 in walls all round and tips 55 deg, rear wall downhill. That wall still rises 35 deg outward: the SAMPLE slides into the corner and stays, its centre of mass 1.3 in short of going over (C; the sketch is the same). No basket scores as drawn. *Ordinary detail:* a gravity flap for the rear wall, or a lip under 0.2 in, checked for holding the piece through the swing; or tip well past 90 deg and redo `flight.json`.

2. **The level/tip linkage has a dead point.** One pushrod (`left tip link`, 6.7 in) keeps the bucket level while the arm swings 188 to 252 deg. A single parallel-crank link turns collinear every 180 deg; there the bucket can flip. *Ordinary detail:* a second link phased 90 deg, or a 1:1 chain to the bucket axle (10T sprockets are owned).

3. **The latch outer walls, carrying 103 N, hang on nothing** (layout 2). The rung sweeps the channel from top to bottom. A fixed floor would trap it, because the hook bars stop it leaving upward. *Ordinary detail:* a quick-release pin tying the walls just below the seated rung, with room to overtravel so the gate (0.05 in above the rung, C) can shut; pull it after the match.

4. **The bottom of the lift does not fit.** (a) Slides overlap the rear drive motors (layout 1). Moving the rear axle 0.65 in rearward clears it (C: wheel still inside the rear face), leaves the hang alone and helps tipping; raising the slides would leave 0.1 in of start height. (b) Not flagged by the layout: the coaxial lift motors have 0.44 in between faces, but their two 6 mm bosses and a 15 mm gear need 1.06 in (S). Spread that far, the motor ends come 0.12 in from the slides, with power and encoder plugs pointing into them. *Ordinary detail:* mount both motors pointing the same way, side by side on the one shaft gear. The slide stack's cross-section is **not sourced** (1.0 x 1.5 A): get it first, as a thicker stack reopens this area.

5. **The SAMPLE barely fits the bucket.** Turned crosswise, 3.5 in in a 3.76 in bucket leaves 0.13 in a side, while the camera grab allows 0.5 in error, which nothing corrects along the piece. It also clears the front wall by 0.008 in on the way in (layout). Expect it to land on a wall. *Ordinary detail:* walls 0.3 in lower and a flared mouth up to about 5.5 in, notched around the fork legs.

6. **Extension overlap is 1.5 in at 19 in of travel**, pulled by one cord off-centre: droop (about 0.2 to 0.35 in for 0.25 to 0.5 mm play, A) and racking are likely. Its tubing must also hold about 7 N (A) with power off at 71 deg nose-down: if it runs out, the camera reaches the floor and the hang is lost. *Ordinary detail:* longer front stage or less travel (reach is then less than 10 in), tubing preload twice that load, and a pull test.

**Layout 3 (CHAMBER face):** camera and rack hit the low pipe. Picking only from RUNG faces avoids it; reaching from a CHAMBER face means reworking the camera mast and rack, still within the concept.

Still unproven: the belt slides side-loaded about 7 Nm each during the pull (no rating).

**Verdict:** fix

**Most likely failure:** As drawn, the SAMPLE stays in the bucket; once that is fixed, the weak step is getting a grabbed piece cleanly into the bucket.

**Cheapest test that would settle it:** A cardboard bucket with the flap: drop a 3.5 x 1.5 x 1.5 block in 30 times with up to 0.5 in offset, carry it through the swing and tip it 55 deg. An hour's work.
