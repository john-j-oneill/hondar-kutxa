# Drive coach: yellow-basket-runner (after the designer's changes)

These are opinions from judgment. This is a much better robot to drive. Docking and tipping happen in your own NET ZONE, where opponents may not touch you (G425).

## My earlier objections

| Objection | Now |
|---|---|
| LEVEL 3, five steps with no way back | **Fixed.** LEVEL 2 only, two chords, retry until a latch closes. New hang trouble in 1 |
| Claw had to land within a third of an inch | **Mostly fixed.** Robot does the centring, claw drops straight, 0.55 in per side. See 3 |
| Basket aim had nothing to look at | **Fixed.** Two corner walls and two touch switches. See 4 |
| Long front end gets hit | **Not fixed, and worse.** See 2 |

## Objections, worst first

**1. The latches the whole hang rests on have an unsupported wall.** (confident, by inspection in `layout.md`)
The concept puts about 103 N on the outer walls, but in the layout they touch only the gates: any tie to the rear face crosses the rung's path. From the station you would see the rear lift, then the latch spread or bend and the robot drop. Show how the wall is held before building. Then test the whole hang on a braced bar, switch off, shake it, and check that the extension stays in while the robot hangs nose-down on tubing alone.

**2. The extension is a fishing rod with the camera on the end.** (test it)
19 in of travel leaves 1.5 in of overlap per printed stage, carrying claw, camera and three servos. The carried piece clears the bucket wall by 0.008 in on assumed shapes. With worn sliders or one bump you see the claw droop, miss what the camera chose, or catch the bucket lip on the way home. B and D-pad may not free a racked slide. Test: one hour is enough for two stages on a rail at 1.5 in overlap with a weight on the end; measure sag and twist. Longer overlap is worth the length.

**3. Grabbing from the pile still has to work by itself.** (test it)
A needs about 0.5 in accuracy from small mecanum moves on worn tiles with a low battery. It takes the *nearest* yellow, maybe one wedged against neighbours where 2.6 in jaws cannot get down. You see the robot shuffle, close on nothing, open and wait. Start (manual) is a good fallback. Test: the concept's 50 grabs, plus a button to skip to the next piece.
Also train one rule: reach in from a RUNG face only. From a CHAMBER face the camera and raised rack meet the low pipe.

**4. The dock trusts the corner to be empty and the basket to be where it was.** (test it)
Missed and leftover SAMPLES collect in that corner. One 1.5 in piece behind a bumper holds the robot out: one switch never presses, or both press on the piece and the tip falls short. A basket 1 in off drops the hit rate to 0.77 to 0.92, and 1 in closer touches. You see the robot sit at an angle, or Y waiting. Test: dock 20 times with pieces in the corner; adjust the bumpers on the practice field at each event.

For the builders, not the driver: `layout.md` also shows the lift slides running into the rear drive motors.

## Counts (scorecard.md)

### C5 Reliability: R = a + b + d
Highest cycle: the climb (R = 3). The SAMPLE cycle is R = 1.

| Term | Items counted |
|---|---|
| **a** "Hand-overs: each time a game piece passes from one part of the robot to another. Picking it up and the final release don't count." | Climb: none (0). SAMPLE cycle: claw to bucket (1) |
| **b** "One-time changes: each thing that must unfold, latch, shift or change mode once in the match for the plan to work. Count each once." | 1. Hooks swing out. 2. Latches take the LOW RUNG (the pair counted once). b = 2 |
| **d** "Stuck points: each place on the piece's path, or step of the climb, where `concept.md` gives no way for the driver to clear or undo it without touching the robot." | 1. Hook release: nothing described if a hook stays folded. d = 1. SAMPLE path: none |

Not counted: drive back (reposition), the pull (B before a latch closes; "keep pulling" if only one does), SAMPLE pick, carry, transfer, raise and tip (all have a described way out).

**R = 0 + 2 + 1 = 3, score 4.** Judgment calls: a snag after both or one latch has closed counted as a second stuck point gives R = 4, score 3; counting each latch and hook separately gives R = 5, score 3.

### C6 Driving load: D = commands + lineups
Cycle: TELEOP SUBMERSIBLE yellow SAMPLE to HIGH BASKET.

| Term | Items counted |
|---|---|
| "**Commands:** each separate button press or manual mechanism adjustment the driver or operator makes in one cycle. A software sequence started by one press counts as 1." | 1. D-pad extend. 2. A, grab. 3. X, dock. 4. Y, high |
| "**Lineups:** each time the robot must be placed by eye, with no sensor, software assist or physical locator described in the concept (pickup and scoring each count)." | None. Pickup has software assist (camera). Scoring has software assist, sensors and the walls |

**D = 4, score 4.**

### C7 Can this team build it: B

| Scorecard line | Items counted |
|---|---|
| "1 for each separately powered motion other than driving (motors or servos working together on one motion count once; from `concept.json`)." | 1. lift and hang. 2. horizontal extension. 3. claw drop. 4. claw yaw. 5. claw grip. 6. bucket arm. 7. bucket tip and level. 8. hook release. (8) |
| "1 if parts the team prints carry the robot's own weight." | Printed "lift base and motor mounts" are in the load path of the pull (1) |
| "1 if any part it needs is marked \"needs part number\"." | None (0) |

B = 9, score 1 before the hub mark. "take 1 off (not below 0) if the robot needs an Expansion Hub added": it does (7 motors). **Score 0.** (B = 8 would also end at 0.)

C5 and C6 are before the share multiplier.

## Summary

**Scores:** C5 = 4, C6 = 4, C7 = 0

- **Verdict:** fix. Support the latch outer walls, give the extension more overlap, and clear the motor clash.
- **What dies first:** as drawn, the latches in the hang; once those are supported, the far end of the extension in the pile.
- **What I'd steal from this:** docking on both corner walls with two switches, and tipping only when both are pressed.
