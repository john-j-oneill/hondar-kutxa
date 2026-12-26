# residue-park — mechanism review (stage 3 recheck, rev 4, rookie / biobuzz)

Checks redone by me: `/tmp/claude-0/s/510045132956/scratchpad/qh/r2b/check.py` (geometry, speeds, droop, torque, servo rule) and `flight.py` run on `flight.json` with `teams/rookie-qwen4-haiku/biobuzz/flight_shared.json` (output in `.../r2b/flight_out.txt`). Tags: **[S]** sourced, **[C]** computed here, **[A]** assumed.

**Missing number, looked up first:** the output-shaft bearing radial load rating of the REV-41-1600 HD Hex. It is not in `inventory/`. The design fails if the rating is below about 11 N peak per wheel, or if the output boss deflects more than 0.13 in (see finding 3).

## Findings (worst first)

1. **Ball mass moves the shot speed outside the ±4% window.** The rim carries little rotating inertia: 0.10 kg wheel [A], effective mass 0.05 kg per wheel [C]. Each ball takes its momentum from the rims, so the rim slows during the shot by about m/(4M) to m/(2M) of its speed [C]: 8 g → 4–8%, 15 g → 7.5–15%, 30 g → 15–30%. The motor recovers in about 20 ms, so the motor is not the limit. Aim for 236 in/s with a 15 g ball and an 8 g ball leaves at about 245–256 in/s, a 30 g ball at about 195–217 in/s. The mid-drag window at 70° is 226–246 in/s [flight.py]. Mass is unknown (gaps #5, "don't assume mass"), so the ±4% band is not met across the range. The recovery torque (0.004 N·m) does not cover this. *Smallest fix:* about 3× the rim inertia (about 0.15–0.3 kg per wheel for ≤8% spread at this geometry) or a weighed ball supply. Fails if the balls differ by more than about 4 g in mass at this inertia.

2. **No single speed works for every drag case.** `flight.py` at 70°: 236 in/s misses for least drag (window 216–234) and most drag (252–280) [S: flight_shared.json; C]. Best hit rate with speed tuned to each case is 0.68 at 70°, 0.53 at 64.5°, 0.48 at 75.5°. This is the same unknown as finding 1 (gaps #5). It is not a kill: bench tuning to the real ball can settle it.

3. **Flywheel side clearance under shot load (new in rev 4).** Wheel rim at lateral 3.77 in; carriage plate inner face at 3.90 in: 0.13 in (3.3 mm) [C from layout]. Each shot pushes each wheel outward in its own plane, about 0.6 of the contact force [C]. With about 0.045 N·s per wheel over about 5 ms [A contact time] that is about 6 N average and 11 N peak [C]. The rim rubs the plate if the output boss deflects more than 0.13 in under that load. *Smallest fix:* a bearing or a second support on the output side, or a 0.25 in plate gap. *Cheapest test:* load a wheel by hand at 11 N and read the rim-to-plate gap with feeler gauges.

4. **Exit speed assumed equal to rim speed (no slip).** The 236 in/s target needs 1272 rpm at 100% exit efficiency [C] (61% of the 2069 rpm free speed). Torque left at that speed is 0.100 N·m at 85% gear efficiency [A], against 0.037 N·m for spin-up [C]. The rim fails to supply the 0.037 N·m spin-up load below about 72% exit efficiency [C]. A plastic ball between two rims may fall below that. Not a kill: 1272 rpm is inside the motor's range, and the bench can measure efficiency.

## Earlier findings, status now (`reviews/mechanism.md` of the previous revision)

- **#1 rim speed ≥1187 rpm on Core Hex, droop ≤4.2%:** partly fixed. The motor is now an HD Hex with 3:1 (free 2069 rpm), so the speed is reachable. Droop is worse for another reason (finding 1).
- **#2 aiming ignores drag; light ball:** partly fixed. `flight.py` now uses the drag and mass ranges; no single speed covers them (finding 2).
- **#3 carriage geometry undefined; muzzle inside footprint:** fixed. The rigid carriage, pivot P (−0.75, 4.5), channel tilt 52.5–63.5° (above the 45° floor) and muzzle at +4.0 in forward are all defined. My gravity torque on the carriage is 0.73 N·m [C, assumed masses], under the 3.3 N·m servo output at 5 V.
- **#4 recoil creep:** fixed by numbers, not only by software. Per-shot impulse is 0.09 N·s (15 g) to 0.18 N·s (30 g) [C]. Friction over 10 ms at μ 0.8 and 6 kg [A] gives about 0.47 N·s. Brake hold stays as a second guard.
- **#5 servos spec-based only:** fixed. REV-41-3334 is in `inventory/motor_specs.csv` (1.324 N·m, 2.1 A stall at 6 V, 71.4 rpm). Rule check: power 0.25 × 1.324 × 7.48 rad/s = 2.5 W ≤ 8 W, stall 2.1 A ≤ 4 A [S: robot-86/87]. Legal.

**Verdict:** fix

**Most likely failure:** the shots land short or long by the ball's mass: a rim set for a 15 g ball sends a 30 g ball about 15–30% slow and an 8 g ball 4–8% fast, outside the ±4% window, so only a narrow mass band hits.

**Cheapest test that would settle it:** weigh 20 balls; fire 5 of the lightest and 5 of the heaviest at one fixed rim speed into a timed photo gate or 240 fps phone, 4 ft from the mock CELL, and read the exit-speed spread. If the spread exceeds 8%, add rim inertia before the bench tuning.
