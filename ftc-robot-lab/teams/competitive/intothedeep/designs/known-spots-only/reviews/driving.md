# Drive coach: known-spots-only, after changes (LEVEL 2, fixed tower)

These are opinions. Numbers come from `concept.md`, `geometry.py` (rerun) and `layout.md`; nothing was built.

## My earlier objections

| Was | Now |
|---|---|
| 1. LEVEL 3 climb | **Fixed.** Gone. LEVEL 2 is two presses with an undo. New hook worry below |
| 2. CHAMBER by eye | **Mostly fixed.** Stubs give depth and squareness, but see 1. Opponents can still lean on you |
| 3. Wall pickup by eye | **Depth fixed.** Sideways and tilt of the SPECIMEN remain (5) |
| 4. Tall tower on a tilt drive | **Fixed.** No tilt |
| 5. AUTO dead reckoning | **Partly.** Each trip re-references and 1+1 comes first; pickups still by encoders. Fair plan |

This is a much better robot. Presets, the automatic lift and back-off, and stubs at three targets are what a nervous driver needs.

## Objections now, worst first

1. **One stub length has to suit three targets** (test it). At the CHAMBER the claw is over the pipe only if the barrier face is 0.94 in beyond the pipe. That is plausible, but read off pictures to about 1 in. BASKET has its own arm angle; CHAMBER and WALL share the stubs and fixed angles, so moving the stubs for one moves the other. You would see five firm stops and five snaps that miss. Test: get pipe-to-barrier from the field drawing or a real field, then 20 hangs on a mock-up. Cheap fix: give CHAMBER its own arm angle.

2. **An open hook on a robot hanging on its side** (test it). At 88 degrees the hook mouth faces sideways, and only 3 N holds the rung in the seat. If the centre of mass is 1 in higher than assumed, the pitch is 99 degrees and gravity pulls the hook toward coming off, held by friction. There is no gate, and the latch pin locks the lift, not the rung. You would see it hang, swing, then slide off when a partner or opponent bumps it. Test: load one hook on a 1 in bar at 90 to 100 degrees and knock it. A gate or a deeper lip is the fix.

3. **The automatic moves leave little room, and buttons can surprise** (hunch). The arm swing after the CHAMBER back-off clears the pipes by 0.21 in. A back-off counted on encoders goes short if wheels slip or someone pushes, and the next preset swings the arm into the pipe. HANG is on start: a student re-pairing a gamepad (start + A) may drop and latch the lift mid-match. Back off farther, and make HANG need two buttons or wait for the last 30 s.

4. **It does not fit together yet** (confident, on the model). No free spot for the claw servo; the lift motors lack plug space; the claw and preload start below the floor, and lifting them gives 18.01 in; the stubs swing up to 0.84 in into the barrier during the hang. None is clever to solve, but these are the weeks the students will spend.

5. **The claw still needs a careful driver** (hunch). A 2.5 in opening on a 1.5 in width leaves 0.5 in each side. No wrist roll, so at the floor and the wall you steer the whole robot to the piece, and a hurried HUMAN PLAYER's crooked SPECIMEN means a re-grab. A SPECIMEN carried long-end forward reaches 0.81 past the stubs. Test with real pieces; mark a set way to hang them.

## Scorecard counts

Raw scores; the share multiplier on C5 and C6 is left to the main session. Counts are of what the concept states, not of what has been shown to work.

### C5 Reliability

Cycle: SPECIMEN from a SPIKE MARK, plus climb.

**a** "Hand-overs: each time a game piece passes from one part of the robot to another. Picking it up and the final release don't count."

- None. Floor to claw is a pickup; the zone put-down is a release; wall to claw is a new pickup; the CHAMBER is the final release. **a = 0**

**b** "One-time changes: each thing that must unfold, latch, shift or change mode once in the match for the plan to work. Count each once."

- Lift latch pin latches. **b = 1** (the hooks are fixed and have no gate; arm and lift poses repeat or are ordinary positions)

**d** "Stuck points: each place on the piece's path, or step of the climb, where `concept.md` gives no way for the driver to clear or undo it without touching the robot."

- None. Every path step has a driver fix. HANG UP and backing up reverse by hand; retraction is undone by HANG UP; the latch by CANCEL. **d = 0**

**R = 1. C5 = 5.** Counting the hooks catching the rung as a latch gives R = 2, still 5.

### C6 Driving load

Cycle used most often: SPECIMEN from a SPIKE MARK (three times).

**Commands:** "each separate button press or manual mechanism adjustment the driver or operator makes in one cycle. A software sequence started by one press counts as 1."

1. FLOOR
2. CLAW (close, on the floor)
3. SCORE (open, in the zone)
4. WALL
5. CLAW (close, at the wall)
6. CHAMBER
7. SCORE (snap)
8. SCORE (open and back off)

**Lineups:** "each time the robot must be placed by eye, with no sensor, software assist or physical locator described in the concept (pickup and scoring each count)."

1. Floor pickup at the SPIKE MARK
2. Put-down in the OBSERVATION ZONE

Wall and CHAMBER have stubs, so are not counted.

**D = 8 + 2 = 10. C6 = 1.** Counting the sideways aim at the wall as a lineup gives D = 11 and 0.

### C7 Can this team build it

"1 for each separately powered motion other than driving (motors or servos working together on one motion count once; from `concept.json`)."

1. Lift (two motors)
2. Arm
3. Claw
4. Wrist
5. Lift latch pin

"1 if parts the team prints carry the robot's own weight."

- 1: `concept.json` prints the motor mounts, and drive and lift motor mounts carry weight. The hang hooks and brackets are metal.

"1 if any part it needs is marked "needs part number"."

- 0: none is marked.

**B = 6, which scores 2.** "Hub mark (brief-12): take 1 off (not below 0) if the robot needs an Expansion Hub added to its robot controller." It does. **C7 = 1.** If the drive and lift motor mounts are metal, B = 5 and C7 = 2.

## Verdict

**Scores:** C5 = 5, C6 = 1, C7 = 1.

- **Verdict:** fix. Small fixes now: a separate CHAMBER angle, a gate on the hooks, and a layout that fits.
- **What dies first:** the CHAMBER hang on the first real field, if the barrier is not where the picture puts it.
- **What I'd steal from this:** one pair of front stubs that locates the robot at the BASKET, the wall and the CHAMBER.
