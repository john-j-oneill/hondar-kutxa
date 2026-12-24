# Mechanism review: tip-nonstop, whole robot

s = mm up the ramp from the channel entrance. POLLEN 67.3 unless said. Positions **computed** from the CAD constants; finding 1's push-back also checked on the flag solid.

## Findings, worst first

**1. The gate flag swings into the ball it holds (launcher).**
- Opening tips the flag down the ramp, towards the waiting ball. Its top must push that ball back 42 to 47 mm (both sizes) before it gets underneath. The queue goes with it (4th POLLEN from s -14 to -61).
- The servo should win against soft fingers (**assumed** 1.3 Nm, about 18 N at the tip), so every feed shoves the stack back, then drives it up again.
- Closing is worse: the flag rises from the low side and carries any ball centred past about s 155 up into the wheel. The follower sits at about 126 when the beam clears, so 25 mm of extra ramp travel double-feeds.
- No pose puts a ball at the gate with the flag moving, so the clash check missed it.
- **Fix:** open the other way (`GATE_OPEN` -90), so the flag moves off the ball and down towards the wheel. Lengthen the slot through both hood halves and notch the strap (without it the flag hits all three, 0.15 to 0.6 cm3 each). Clear of the flywheel; the new slot with the hood out still needs a check.

**2. The written feed sequence stops the ramp before a POLLEN reaches the wheel (software, `launcher` cad.md).**
- "Stop the ramp when the gate beam sees a ball leave." The beam (s 160) clears with the ball centred at 193.5; it first touches the wheel at 216. That is 23 mm short (17 for a 71 mm ball), uphill at 46 degrees, with roller 1's stopped fingers in the way. NECTAR is fine.
- Today the closing flag would probably flick it in, so the shot depends on servo timing.
- **Fix, with 1:** keep the ramp running until the flywheel encoder shows the speed dip, then close and stop. Without fix 1 this double-feeds.

**3. Roller 1 barely holds a small POLLEN (launcher).**
- Between rollers 2 and 1 (s 173 to 181) no finger reaches it (2 mm clear at worst). At the gate, roller 1 overlaps it 3.1 mm (6.1 for 71 mm), with only two discs of 1.9 mm blades.
- Estimate (TPU 26 MPa **assumed**): about 0.13 N a blade, two blades at a time and in pulses, against 0.09 to 0.18 N needed to move a 25 g ball up 46 degrees. Marginal, not shown to fail. At the planned half power the ball arrives at about 0.3 m/s, only just enough to coast the gap.
- **Fix:** roller 1 finger radius 42 to 47 (2 discs). Overlap at the gate becomes 8 mm and the gap closes. The discs run between the flywheel wheels, so they stay clear.

**4. Pushing draws more than the battery fuse rating (drive).**
- 3:1 + 5:1 is really 15.1:1: 397 rpm, 2.0 m/s. At 11.2 kg the wheels slip only at about 77 to 110 N (grip 0.7 to 1.0, **assumed**). That needs 6 to 8 A a motor, **23 to 33 A** for four, before intake and flywheel, on a 20 A fuse (stall 0.105 Nm, 8.5 A from `dimensions.csv`).
- Short bursts pass; a long shoving match with a defender risks brown-out, hot motors or the fuse.
- **Fix:** 4:1 cartridges in place of the 3:1 (317 rpm, 1.6 m/s, about 19 to 26 A), or a current limit in the drive code.

## Checked, no finding
- **Floor, fingers, funnel, channel:** some finger reaches both sizes from the tiles to roller 3. Intake surface speed is about 1.7 times the ramp's; soft fingers take it up.
- **Funnel walls:** a ball slides along them unless wall friction is very high.
- **Flywheel:** one shot costs about 8 % (POLLEN) or 16 % (NECTAR) of speed, back in under 0.1 s (inertia and ball mass **assumed**). Tune a set speed for each size. The two motors must run opposite ways.
- **Camera:** the hood stays outside its view, even fully out. **Beams:** clear lines; "full" needs a time filter, as every passing ball crosses it.
- **Chains:** roller 2 has only about 2 teeth engaged and also drives roller 3; chain 2 to 3 has no tensioner. Watch both on the bench. **Intake motor:** ample torque.

**Verdict:** fix.

**Most likely failure:** the gate, which shoves the queue back on opening and feeds or double-feeds by timing on closing.

**Cheapest test that would settle it:** test 3 of the launcher's plan (cardboard floor, flag, servo), flywheel off, filmed from the side with 4 small POLLEN.
