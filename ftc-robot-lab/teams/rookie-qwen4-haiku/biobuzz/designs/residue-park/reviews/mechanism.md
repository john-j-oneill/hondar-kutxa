# residue-park — mechanism review (stage 3 recheck, rev 5, rookie / biobuzz)

Checks redone by me: `/tmp/claude-0/s/510045132956/scratchpad/qh/r2b/check.py` (geometry, speeds, droop, torque, servo rule) and `flight.py` on `flight.json` (rev 5) with `teams/rookie-qwen4-haiku/biobuzz/flight_shared.json` (outputs in `.../r2b/flight_out.txt` and `.../r2b/flight_rev5.txt`). Tags: **[S]** sourced, **[C]** computed here, **[A]** assumed.

**Missing number, looked up first:** the output-shaft bearing radial load rating of the REV-41-1600 HD Hex. It is not in `inventory/`. The design fails if the rating is below about 11 N peak per wheel, or if the output boss deflects more than 0.38 in (the rev 5 side clearance) under that load.

## Ball path, magazine to exit (rev 5 geometry)

1. **Magazine:** the channel tilt is 52.5–63.5° over the trim window [C]. Four balls stack in 11.8 of 12.4 in [C]. Gravity moves the stack if the floor friction is below tan 52.5° = 1.30, which it is [C].
2. **Relief and pawl:** the bottom 2.4 in has no walls. The pawl centre is 1.1 in *behind* the nip ball centre (layout), so the pawl can stop backward motion only.
3. **Nip:** the ball rests on the front-top of both rims. Its contacts are about 0.36 in *behind* its centre [C], so gravity pushes it forward off the rims. Nothing in front of it is in the layout (finding 1).
4. **Wheels:** tangent gap +0.016 in, rim gap 0.456 in < 2.65 in minimum ball, so a second ball cannot pass [C].
5. **Exit:** 70° elevation through a 3.4 in throat, clearance 0.23 in per side for a 2.95 in ball [C].
6. **Flight:** 236 in/s at 70°; `flight.py` rev 5 trims 231 / 236 / 241 in/s.

## Findings (worst first)

1. **Nothing stops the nip ball from rolling forward (new, found by tracing the ball).** The only stop, the pawl, is behind the ball, so it cannot hold a ball that is pushed forward by gravity from the magazine [C]. The layout draws the pawl box overlapping the ball, so the real tip shape is undefined [S: layout.json]. If the gate is closed with the wheels stopped, the first ball can roll off the front of the rims onto the front deck. *Smallest fix:* a stop in front of the nip, below the ball centre, or a pawl that hooks from the front. *Cheapest test:* wheels off, channel at 52.5°, one ball in the nip with the gate closed, release by hand, 10 times.

2. **Unweighed ball mass sets a fixed speed offset.** Rim rings raise effective mass to 0.09 kg per wheel [A rings 0.04 kg each]. Rim-speed drop per shot is m/(4M) to m/(2M) of rim speed [C]: 8 g → 2–4%, 15 g → 4–8%, 30 g → 8–17%. One mass per ball type, so this is an offset, not scatter. If the mass is measured to ±5 g the offset error is ±1.4–2.8% [C], inside the ±4% window. *Fixed on paper; the test is weighing 20 balls.*

3. **No single speed takes every drag case (standing).** At 70°, 231 in/s (trim −2%) takes the least- and middle-drag cases; 236 takes middle only; 241 (+2%) takes middle only. The most-drag case (252–280) is missed by every trim [S: flight.py rev 5]. Calibrate once on the bench; per-shot trim will not fix it.

4. **Exit speed assumed equal to rim speed (no slip).** 236 in/s needs 1272 rpm at 100% exit efficiency [C]. Spin-up torque stays covered down to about 72% efficiency at zero ball load [C, assumed 85% gear efficiency]. Rings add unbalance: 1 g of unbalance at 1272 rpm gives about 0.8 N radial load [C]. Not a kill; the bench measures efficiency.

## Earlier findings, status now

- **Rev 4 #1 ball mass moves the speed:** partly fixed (rings). Conditional on weighing (finding 2).
- **Rev 4 #2 no single speed for every drag case:** standing (finding 3).
- **Rev 4 #3 side clearance 0.13 in under shot load:** fixed on paper, 0.38 in (layout). Plate-to-deck and pivot-bearing overlaps checked: no overlap in z [C]. Output-boss deflection still untested.
- **Rev 4 #4 exit efficiency:** left, bench.
- **Rev 3 and earlier findings** (rim speed on Core Hex, carriage geometry, recoil creep, servo specs): as in the previous version of this review; still fixed.

**Verdict:** fix

**Most likely failure:** the first ball rolls off the front of the rims at setup or after a jam clear, because nothing stops it in front and the pawl only stops it from behind.

**Cheapest test that would settle it:** wheels off, channel at 52.5°, one ball in the nip with the gate closed: release it by hand 10 times and see whether it rolls forward. Then weigh 20 balls and check the spread is within ±5 g.
