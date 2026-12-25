# Driving review: specimen-chamber-first

These are a drive coach's opinions; the counts at the end follow `scorecard.md`.

## Objections, worst first

**1. The two-pull climb is too long a chain for what it adds. (hunch; point figures are from the concept's own two model files)**
Back up, pull, pay out, raise, servos, pull, slide off the ramp, pay out. It needs the centre of mass within 1.65 in, two separately driven sides staying level, and a SUBMERSIBLE that holds still (gap 3). On a low battery, or after a hit has bent one link or hole row, one hook catches and the other does not: from the station the robot hangs crooked, and there is no time or described move to retry from a 0:25 start. Middle case is 107.4 with LEVEL 3 and 107.1 with LEVEL 2 (58.3 against 53.8 low, 177.4 against 165.0 high), because of the time the climb takes. The students would spend three weeks drilling holes, rebalancing and retuning this. Ship the LOW RUNG tongues first and treat HIGH as an extra.

**2. The busiest cycle digs in the SUBMERSIBLE, straight ahead, with a flat tray. (test it)**
From the chamber pose the intake reaches under the LOW CHAMBER for one own-colour SAMPLE among mostly neutrals and opponents. A piece on edge, leaning or two deep does not feed a top roller. The driver then nudges or strafes with a long string slide out, raking pieces (gap 9, G410) and bending the slide. You see the intake spinning on top of a pile and the driver tilting up and down.
*Test, under an hour:* 60 printed pieces in a 42.75 x 27.5 box, a hand-held roller and tray, 20 timed picks of one colour from one side only.

**3. Lining up for the hang leans on a soft, narrow feeler, and nothing protects the spot. (hunch)**
Using the barrier is right, but one 4 in wide intake head on a string slide gives distance and little squareness, gives way when pushed, and takes every bump. CHAMBERS have no protected zone: a legal shove from the side during the pull-down is limited mainly by the pin count (G423) and tipping or damage rules (G421, G422); G427 covers the ASCENT ZONES, not this face. The CLIP ends up half seated or the SPECIMEN pulls out of the claw. Try two fixed prongs off the frame, about 5 in ahead and wide apart (13 + 5 = 18 in, so no start-box margin), and let software hold the lift preset.

**4. The wall pickup is fully by eye, with a fixed wrist, on a piece a person hung. (test it)**
The HUMAN PLAYER may hang it in any orientation (field p55), wall height is unknown (gap 7), and where the claw bites sets where the CLIP lands on the pipe. A nervous driver 2 in off closes on air or grabs it askew, and finds out at the chamber. The player also cannot reach in while the robot is in the zone.
*Test:* cardboard claw on a stick, a board at wall height, students hanging pieces at normal speed; count bad grips in 30 tries, then push each onto a 1.05 in pipe.

**5. The scoring lift is also the climber. (hunch)**
A skipped belt tooth, bent carriage or twisted column from a climb or collision takes SPECIMEN scoring with it. Motor encoders cannot see a belt skip, and no lift homing switch is described. The claw sits crooked and every preset is off. Add a bottom switch each side, and carry pre-fitted belts, links and tongues.

## Counts (scorecard.md)

**C5 Reliability** (SPECIMEN cycle plus climb)

| Term | Items | Count |
|---|---|---|
| a, hand-overs | Intake to zone floor to HUMAN PLAYER to claw: the piece leaves the robot and is picked up again, so none is part to part | 0 |
| b, one-time changes | Links set up for the HIGH RUNG by the servos; tongues latching LOW; tongues latching HIGH | 3 |
| d, stuck points | Climb step 2 (one-way tongues take the LOW RUNG); step 3 (no move given for a link that snags or misses); step 4 (ramp slide-off and HIGH tongues, no undo). Each path step has a clearing move | 3 |

R = 6, so **C5 = 2**.

**C6 Driving load** (SUBMERSIBLE cycle, 4 per match in the middle case, the most used)

| Commands | Count |
|---|---|
| Extend intake, lower head, run roller, retract | 4 |
| Eject to zone, close claw, raise to 28 | 3 |
| Extend feeler 2 in, score | 2 |
| Lineups by eye: SAMPLE pickup, wall pickup (the chamber has the feeler) | 2 |

D = 11, so **C6 = 0**. "Retract" and "raise" are my reading: the concept names no automatic trigger for either. If both are automatic, D = 9 and C6 = 1.

**C7 Can this team build it**
Powered motions: lift, intake slide, hook pull, intake tilt, roller, claw = 6. Printed saddles and tongue pads carry the robot: 1. Parts marked "needs part number": 1. B = 8, score 1. Needs an added Expansion Hub: minus 1. **C7 = 0**.

## Result

**C5 = 2, C6 = 0, C7 = 0** (before the C5 and C6 share)

- **Verdict:** fix
- **What dies first:** The HIGH RUNG half of the climb, which will eat the build time and then leave the robot on the LOW RUNG.
- **What I'd steal from this:** The passive one-way tongues that hold the robot on a RUNG with the power off.
