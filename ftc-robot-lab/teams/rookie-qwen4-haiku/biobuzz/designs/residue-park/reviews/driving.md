# driving: residue-park (drive coach, stage 3 kill round, recheck after rev 5)

These are my opinions as a drive coach, labelled confident / hunch / test it.

## Earlier objections, as they stand now

| # (earlier review) | Status |
|---|---|
| 1. Silent miss, no DS feedback | **Mostly fixed on paper.** FIRED/CONFIRMED counters, DS READY light (green only when spin-up dwell, preset, ARMED and voltage hold) and a per-ball speed trim. But READY is a timer and a voltage check, not a measured speed, and the trim stops at +/-8 %. See 1. |
| 2. Launch spot found by eye, gym-only marks | **Wording fixed, not verified.** The perimeter wall sets the forward position. The lateral seam reference is inconsistent between the summary and the scoring cycle. See 2. |
| 3. One-shot supply; jam clears with no DS control | **Fixed on paper.** Cycle-gate and purge have controls; purged balls count as PURGED, not FIRED; the software reverse is dropped. The well stays open by design. See 4. |
| 4. Hive tips mid-sequence, no procedure | **Fixed.** One procedure in both files: HIVE MOVED locks the launcher, stop firing, drive to the zone, park and hold. |
| 5. Parked robot exposed; repair chain not designed | **Not fixed.** Nothing protects the LOADING ZONE; the rev 5 change log says so. See 3. |

## Objections, worst first

**1. The speed trim does not reach the most-drag case, and READY can be green on a slow spin. (confident)**
The concept's own flight numbers say the most-drag case (252 to 280 in/s) misses at the 236 in/s
design speed. The trim is "up to +/-8 % from the bench-tuned speed". If that bench speed is 236, the
trim reaches 217 to 255 in/s, so most of the most-drag range is still out of reach. The least-drag
case (216 to 234) is inside the trim. READY is green on a spin-up timer and a battery threshold, so a
slow spin on a sagging battery above the threshold still shows green. When: the most-drag ball, or
a sagging battery. From the drive station: a green light, then a run of shots that fall short, and
trim that stops at its limit with nothing else to try.

**2. The lateral reference is inconsistent, and it may not be on the field. (hunch)**
The rev 5 summary says the hive seams are "read only as a check", but the scoring cycle still uses
the seam midpoints (X = -24 / 0) to set lateral position (X = -12.0). Gaps #10 says hive panels "may
not be present at all events", and gaps #9 gives seam positions to +/- 2 in from pictures. If the
seams are absent, nothing sets lateral position. When: every match, from the first. From the drive
station: the robot looks parked on the spot, and shots run wide. Test it (under an hour): the
five-position test from the earlier review, with only the wall and seam marks taped on the gym mock
hive, run by a driver who has not read the plan; and check the event field setup for panels.

**3. The parked robot is unprotected, and the repair chain is still a practice. (hunch)**
Carried over. Nothing protects the LOADING ZONE (gaps #4), and PARK is held to 0:00
(match-109/110/111). The fragile parts (gate pawl, magazine halves, elevation carriage) are still
printed; the 60T gears are gone, but the carriage pivot still moves in a hit, and the flywheel motors
sit on cantilever bosses with an unmeasured bearing load. When: any match against a defensive
opponent. From the drive station: nothing until the shots drift.

**4. Trim direction is a judgment, and the well needs a walk to check. (hunch)**
CONFIRMED says whether a ball rested inside the CELL, not whether it fell short or long. The driver
must judge direction by eye before choosing a trim. A ball that drops into the well is found only by
looking under the robot after a jam, which the driver cannot do from the stand. When: the first
miss of the match. From the drive station: a miss, a trim pressed in the wrong direction, and a
second miss.

**5. The elevation has no hard stop; the window is software only. (hunch)**
R105.B is met only in software. A servo fault could carry the carriage beyond its 64.5 to 75.5 deg
window, and nothing mechanical stops it (concept, "Tilt hard stop: not placed"). When: a servo or
software fault. From the drive station: a launch that does not match the preset, or a carriage
pressed against the frame. Test it (under an hour, on the bench, carriage unloaded): command the
servo to the window ends and beyond, and check where it stops.

## C4 scorecard counts (C4 only, "Runs in rookie hands", weight 14)

Shared rookie-calibrated phase bounds per the card: mid case 10 / 7 / 6 / 10 / 5 = **38 s per trip**;
high case 6 / 5 / 3 / 6 / 3 = **23 s per trip**; TELEOP 120 s. Designer time claims are excluded.

- Collect phase: **none** (4 pre-loads hand-loaded at setup; score-10/11, match-39).
- Trips: **1** positioning cycle; the 4 shot actions and their per-ball trim presses sit inside its
  score phase.
- Mid case: 7 + 6 + 10 + 5 = **28 s <= 38 s**. Cycles that fit 120 s: floor(120 / 38) = **3**;
  needed 1.
- High case: 5 + 3 + 6 + 3 = **17 s <= 23 s**, but only if all 4 shots, with their CONFIRMED and
  trim presses, fit the 6 s score phase. The spin-up dwell is bench-set and not stated, so high-case
  fit is **unverified**.

Anchors:

- **0**: not met.
- **3** ("repeats inside the mid-case bounds; a rookie can run it after one demonstration"): met.
- **5** ("high-case bounds; a miss is recoverable without stopping the match; no phase needs
  hand-eye skill beyond driving to a spot"): **not met.** A miss still uses one of four balls, so it
  is not recoverable, and the trim only helps the next shot. The launch spot still needs a seam read
  and the shot still needs a visual CONFIRMED and a direction judgment.

**C4 = 3 / 5.** Unchanged. Rev 5 improves the feedback and fixes the hive procedure. The 5 anchor's
recovery condition is still not met.

---

- **C4 score:** 3 / 5
- **Verdict:** fix. Keep the concept. The remaining items are the trim range, the READY meaning, the
  seam reference and the parked-robot exposure.
- **What dies first:** the most-drag ball: the trim stops at +/-8 % and READY can be green on a slow
  spin, so the stand shows a ready light and a run of short shots with no way to correct them.
- **What I'd steal from this:** still the whole scoring match as one parked action at one spot: four
  presses and a hold, the lowest-workload scoring shape a rookie robot can be asked for.
