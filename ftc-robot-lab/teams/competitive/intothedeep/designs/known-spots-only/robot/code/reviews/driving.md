# known-spots-only: drive coach, code

Opinions from reading the code; nothing run. Worst first.

**1. A hang that stops partway cannot be restarted (confident).** Rear wheels catch on the barrier, or the battery sags, and the lift is slow for 0.2 s: `LIFT STALL`, power off. Or a thumb hits Back. Pose stays `HANGING`, and `hang`, `hangUp` and every pose button ignore it (`Superstructure.hang`, `hanging()`). After a stall, Back does not even power the lift again (`Lift.holdHere` skips STALLED). From the station: a robot half up, deaf to everything but the latch, and 15 points gone with time left. `concept.md` promises "HANG UP again" to undo; the code ignores it. Fix: let Start resume and left bumper go back up while the latch is out.

**2. It coasts into the things it scores on (confident).** With the lift above 150 (WALL, CHAMBER, BASKET, HANG UP), stick release is held to 0.2 g. From full stick (about 45 in/s) that is 0.6 s and **13 in** of rolling; from half stick, 3 in. There is no slow button and no stick curve, so a nervous 12-year-old has only a steady thumb. You will see hard arrivals at the wall and pipe, and overshoot on the way to the climb. Fix: a lower top speed (about a third) whenever the lift is up, with the same 0.2 g.

**3. Heading hold may fight the squaring-up (test it).** The plan is to push the stubs against walls and the barrier. Arrive 5 degrees crooked and one stub touches first; the robot should pivot flat, but TeleOp holds the old heading with velocity-controlled wheels. You would see it stay crooked, one stub off, and the SAMPLE hit the rim. After a turn it may also swing back when the stick is released. Test (30 min): drive into a wall at 5 and 10 degrees, ten times each, hold on and off. If it matters, drop the hold while in BASKET, CHAMBER and WALL.

**4. One slip of a thumb wrecks a cycle (confident).**
- D-pad **left** is RE-ZERO, beside the up/down used for fine lift. At CHAMBER or BASKET it pulls the lift to 150 at once, onto the pipe or rim. Make it a one-second hold.
- A double tap of SCORE at the CHAMBER opens the claw before the snap finishes (`score` never checks that the lift arrived). It also opens after a stalled snap. After a D-pad retry, the next SCORE opens instead of snapping again.
- Right bumper (claw) sits over right trigger (SCORE): wrong finger drops the SPECIMEN.
- After CANCEL or `ARM STALL` the sticks are dead until both are let go. A worn stick drifting past 0.05 keeps them dead. Nothing rumbles, so the driver learns of any warning only by looking down.

**5. A little arm sag may keep the lift off the floor (test it).** The arm has no gravity term. If it rests more than 1 degree under -41, the floor interlock holds the lift at 70: A gives a high claw, then `LIFT TIMEOUT`, and AUTO's FETCH (needs 15) goes `STUCK`. The pretend arm has no weight, so tests cannot show this. Test (10 min): with the real claw holding a SAMPLE, on a low battery, press A and read `arm`. -43 or lower is the failure.

**AUTO.** 1+0 is worth running. 1+1 after 20 clean runs. I would not run 1+2 until it is timed with turns. `IN` treats a 2 s timeout as "in the corner": with a partner in the way it opens the claw anyway and resets its position to a place it is not, then drives to the mark from there. There is also no delayed start for a partner who wants the same space.

**What still works.** A lift or arm stall leaves driving alive and the next pose button retries, which is good. A dead lift sensor costs the re-zero and the latch; a drifted encoder then has no cure.

- **Verdict:** fix
- **What dies first:** the first hang that stalls or gets a stray Back, because no button can finish it.
- **What I'd steal from this:** one button per pose, with the jaw and floor interlocks in software so no press order can crunch the claw.
