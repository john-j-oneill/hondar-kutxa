# driving: residue-park (drive coach, stage 3 kill round, recheck after rev 4)

These are my opinions as a drive coach, labelled confident / hunch / test it.

## Earlier objections, as they stand now

| # (earlier review) | Status |
|---|---|
| 1. Silent miss, no DS feedback | **Partly fixed.** FIRED vs CONFIRMED counters and a DS CONFIRMED button make a miss visible after the fact. Still no armed/ready light, no launcher speed trim, and the spin-up is still a timer. See 2. |
| 2. Launch spot found by eye, gym-only marks | **Changed, not tested.** The text now uses the perimeter wall and hive seams. The five-position test is still not run. See 4. |
| 3. One-shot supply; jam clears with no DS control | **Mostly fixed.** Cycle-gate and purge buttons are assigned. The second-stage "software reverse" still has no control, and purge creates a new problem. See 3. |
| 4. Hive tips mid-sequence, no procedure | **Written, but contradicts itself.** See 1. (The rev 2 change log calls the hive objection "#5"; in the review it is #4.) |
| 5. Parked robot exposed; repair chain not designed | **Not fixed for defence.** Spare pawls (x2) are printed and the 60T gears are gone, so the chain is smaller. Carriage realignment is still a practice. See 5. |

## Objections, worst first

**1. The "hive moved" button contradicts its own procedure, and the hive is expected to move. (confident)**
`concept.json` says the button locks the launcher out for the rest of the match, with the procedure
"stop firing, drive to the zone, park and hold". `concept.md` says "stop firing, realign on the same
references, then resume or park". Both cannot be true. The concept also says its own four shots can
tip a low-threshold hive (gaps #1/#2). When: the first hive move. From the drive station: the driver
realigns, presses fire, the gate stays shut, FIRED does not move, and nothing says why.

**2. The shot chain is silent before the shot and has no lever after it. (confident)**
Before the shot: the gate opens only when spin-up dwell, the 70 deg preset and a battery threshold
are all true (ARMED gating). The concept names no armed or ready light, so a press that does nothing
gives no reason. The voltage readout is in `concept.json` only, not in `concept.md`. After the shot:
FIRED vs CONFIRMED shows that a ball missed, but the launcher has no speed or duty trim on the DS.
The only driver trim is elevation. The concept's own `flight.py` result says no single speed takes
the least-drag and most-drag cases in, so a short or long miss at the design speed cannot be tuned out
from the stand. When: a sagging battery, or a ball that differs from the one on the bench. Test it
(under an hour, optional): a driver who has not seen the plan calls each of 10 mock-CELL shots from
the seat they would use at an event; count the rests they can actually see.

**3. Purge fires a ball the counter does not count, and the well under the wheels has no clear.
(confident for purge; hunch for the well)**
Purge runs the wheels for 0.5 s with the gate closed, so a stranded ball leaves at launch speed.
`concept.json` says FIRED increments on gate open, so a purged ball is not counted, and the concept
does not say where it goes. The "brief software reverse" for a ball that still hangs has no DS
control or trigger. The wheels also run down through an open well in the deck, with guard bottoms
0.92 in above the tiles. A ball or grit that falls into the well is outside the purge's reach, and
the concept gives it no clear. When: any jam in a feed with sag. From the drive station: the counter
says four fired while a ball is gone or still stuck.

**4. The event alignment reference may not be on the field. (hunch)**
The lateral reference is the hive seam midpoints (X = -24 and 0). `gaps.md` #10 says hive panels
"may not be present at all events", and #9 says seam positions are read from pictures to +/- 2 in.
The wall face sets the launch line (the concept's text says "the wall face sets X", but the wall is
at Y -72, so it sets the forward position; fix the wording on the driver card). When: every match,
from the first. From the drive station: the robot looks parked on the spot, and shots run long or
short. Test it (under an hour): the five-position test from the earlier review, using only the wall
and seam marks taped to the gym mock hive, with a driver who has not read the plan; and check
whether the event field has panels before relying on the seams.

**5. The parked robot is unprotected, and the repair chain is still a practice. (hunch)**
Carried over from the earlier review. Nothing protects the LOADING ZONE (gaps #4), and PARK is held to
0:00 (match-109/110/111), so an opponent can pin or lean on the robot all match. The fragile parts
are the gate pawl, the magazine halves and the elevation carriage. The 60T gears are gone, but the
carriage pivot still moves in a hit, and the cantilevered flywheel motors (rev 4) have an unmeasured
bearing load. Between matches, realignment is still a re-measure of centres. When: any match against
a defensive opponent. From the drive station: nothing until the shots drift.

## C4 scorecard counts (C4 only, "Runs in rookie hands", weight 14)

Shared rookie-calibrated phase bounds, per the card: mid case collect 10 / drive 7 / align 6 /
score 10 / return 5 = **38 s per trip**; high case 6 / 5 / 3 / 6 / 3 = **23 s per trip**; TELEOP
120 s. Designer time claims are excluded.

- Collect phase: **none** (4 pre-loads hand-loaded at setup; score-10/11, match-39).
- Trips: **1** positioning cycle; the 4 shot actions sit inside its score phase.
- Mid case: 7 + 6 + 10 + 5 = **28 s <= 38 s**. Cycles that fit 120 s: floor(120 / 38) = **3**;
  needed 1.
- High case: 5 + 3 + 6 + 3 = **17 s <= 23 s**, but only if all 4 shots fit the 6 s score phase
  (<= 1.5 s per shot, including the spin-up dwell). The concept does not give the dwell (bench-set),
  and the per-shot CONFIRMED press also sits in that phase. High-case fit is **unverified**.

Anchors:

- **0** ("no repeatable scoring action..."): not met.
- **3** ("repeats inside the mid-case bounds; a rookie can run it after one demonstration"): met.
- **5** ("high-case bounds; a miss is recoverable without stopping the match; no phase needs
  hand-eye skill beyond driving to a spot"): **not met.** A miss is not recoverable (one-shot
  supply), and the launch spot still needs a seam read and the shot still needs a visual CONFIRMED.

**C4 = 3 / 5.** Unchanged. The fixes improve feedback, but the 5 anchor's recovery condition is not met.

---

- **C4 score:** 3 / 5
- **Verdict:** fix. Keep the concept. The open items are driver-layer: one hive-moved procedure, an
  armed light and a launcher trim on the DS, purge counting, and an event reference that is checked
  against the field.
- **What dies first:** the first hive move, when the lockout ends the launcher for the rest of the
  match while the driver is told to realign and resume, so the remaining shots never fire and the
  stand shows no reason.
- **What I'd steal from this:** still the whole scoring match as one parked action at one spot: four
  presses and a hold, the lowest-workload scoring shape a rookie robot can be asked for.
