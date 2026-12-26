# driving — residue-park (drive coach, stage 3 kill round)

The shape of this match is right for rookies: one wall departure, one parked scoring spot, four
button presses, one drive to the zone, hold. No collecting, no multi-trip loop, nothing to align
twice. That is the least driver work I have seen asked of a rookie scoring plan, and the time fit
has room (the concept's own 56 s pessimistic total is a designer claim — noted, not used).

The problem is that the whole scoring chain is open loop and silent. Six things must work in series
per ball — seat in magazine, gravity feed, gate timed at speed, flywheels at ~220 in/s muzzle,
trajectory inside the design band, ball *stays* in the tilted CELL (gaps #8) — and two of those six
are on the concept's own unproven list. Nothing here is clever for its own sake; every mechanism
serves firing four balls or parking. The fixes below are driver-layer, not rebuilds, which is why
my verdict is fix, not kill.

## Objections, worst first

**1. Zero driver-station feedback on an open-loop shot chain; a sagging battery makes shots miss
silently. — confident.** Spin-up is a fixed dwell timer, the gate is servo-timed, and the shot
counter counts attempts, never balls that entered the CELL. On a low or sagging 12 V slim pack
(drive load + flywheel + two servos on one battery) the wheels take longer to reach speed; the
dwell opens the gate anyway; the ball leaves under the ~220 in/s requirement and falls short of the
53.5 in mouth (field-39). When: match two onward, any match with a tired battery or drive bogs on
worn tiles before the shot. From the drive station: nothing — no speed light, no score confirmation,
no voltage readout. The driver fires all four "shots", drives off to park for LEAVE+PARK = 8
(score-48/50), and never knows why the residue is zero. The flywheel feasibility unknown is already
on the concept's list; this objection is what makes it silent instead of loud.

**2. The alignment reference exists only in the gym — at the event the launch spot is found by eye
with no fixed target. — test it.** The plan is "hive-centreline geometry from the launch spot with
driver marks on the gym floor" (concept.json). At an event there are no gym marks; the only tags
move with the hive (gaps #11); tile seams sit at Y = −48 and the wall at Y = −72 (field.md), so the
launch spot near Y ≈ −64 has nothing visible beside it. The rookie must land within the designer's
claimed ±2 in aim band from ~4.5 ft with no feedback (objection 1). When: every match, starting the
first. From the drive station: the robot looks parked on the spot; shots run consistently long or
short; the driver burns the one-shot supply trimming blind. Test (< 1 h, reuse the bench mock CELL):
place the robot at five positions within ±12 in of the launch spot using only field-visible
references (wall, seams, hive) and have a driver who has not seen the plan pick the right one. If
they cannot, design an event reference (e.g. seam-based) before committing to the spot.

**3. One-shot supply makes every miss and jam permanent — and two of the three jam-clears are
drive-station controls the concept never assigns. — confident.** There is no intake and no refill;
G418 permits removing POLLEN only from a FLOWER bottom (match-71), so a dropped preload cannot be
recovered mid-match either. Clears: channel bridge = hand, pre-match (fine); ball hanging at the
pawl = "cycle gate servo with motors disabled"; ball between wheels = "brief motor reverse" — both
are driver actions listed as software but given no control. When: any match where feed sags. From
the drive station: no jam indication; the counter says four fired while the magazine may hold two;
the driver cannot tell. Cheap to fix (DS buttons, shot counters) but it must be designed now.

**4. If the hive tips mid-sequence the plan is void and the driver has no procedure. — hunch.**
Gaps #1's high case puts the first-TIP threshold at 4 POLLEN — this concept's own four shots could
tip the up CELL; the mouth then flips or moves (gaps #2) and shots 3–4 go at a target that no longer
exists, with G417 legality of firing at a down-facing CELL unresolved (gaps #4). When: any match
where the threshold lands low. From the drive station: the driver watches the hive change state
mid-sequence while the shot counter keeps counting; nothing says stop or re-aim. A one-line rule —
"if the hive moves, stop firing and park" — costs nothing and should be written into the plan.

**5. The parked robot is an unprotected printed target and the repair chain is not designed for it.
— hunch.** Gaps #4: nothing protects the LOADING ZONE, and PARK is held until 0:00
(match-109/110/111), so an opponent can lean on or pin the robot through the whole hold; a skid
steer holding position against a lean is throttle work a rookie will lose ground with. The fragile
chain is printed — gate pawl (25 g), magazine halves, elevation carriage — and the 60T gear centres
are assumed [A], so any hard hit shifts them and silently changes rim gap and shot velocity. When:
any match against a defensive opponent. From the drive station: nothing until shots drift. Between
matches: pawl swap is minutes if it is screwed on and a spare exists; carriage/gear realignment
(re-measure CENTRES, re-run the script) is most of a practice. The concept names no spares and no
quick-release.

## C4 scorecard counts (C4 only — "Runs in rookie hands", weight 14)

Shared rookie-calibrated phase bounds, per the card's C4 anchors: mid case collect 10 / drive 7 /
align 6 / score 10 / return 5 = **38 s per trip**; high case 6 / 5 / 3 / 6 / 3 = **23 s per trip**;
TELEOP 120 s, "repeat 2–5 cycles". Designer's own time claims are excluded (card: shared values only).

Counts for this concept:

- Collect phase: **none** — 4 pre-loads hand-loaded at setup (score-10/11; match-39 contact rule).
- Trips needed: **1** positioning cycle; the 4 shot actions ride inside its score phase.
- Mid-case charge on the phases that exist: drive 7 + align 6 + score 10 + return 5 = **28 s ≤ 38 s** ✓.
- Cycles that fit 120 s at mid case: floor(120 / 38) = **3**; needed 1 → margin of 2 trips.
- High-case charge: 5 + 3 + 6 + 3 = **17 s ≤ 23 s**, but only if all 4 shots fit the 6 s score phase
  (≤ 1.5 s per shot including spin-up dwell). Dwell is bench-tuned and unknown → high-case fit
  **unverified**.

Anchors, item by item:

- **0** ("no repeatable scoring action, or needs more speed/precision/driving skill than these
  rookies have"): not met. The action repeats every match with the same procedure; driving is to a
  spot and to a zone.
- **3** ("repeats inside the mid-case cycle bounds; a rookie driver can run it after one
  demonstration"): met. 28 s ≤ 38 s on shared values; procedure = depart, drive to spot, select
  preset, fire ×4, drive to zone, hold — demonstrable in one practice.
- **5** ("repeats inside the high-case bounds; a miss is recoverable without stopping the match; no
  phase needs hand-eye skill beyond driving to a spot"): **not met.** A miss is not recoverable
  (one-shot supply; missed balls are left on the tiles), and finding the launch spot at an event has
  no fixed reference (gaps #11; the concept's marks are gym-floor only).

**C4 = 3 / 5.** It sits at the middle anchor: comfortable time fit and a one-demo procedure, held
down from 4–5 by unrecoverable misses, the missing event reference, and the silent open-loop chain.

---

- **C4 score:** 3 / 5
- **Verdict:** fix — keep the concept; every objection above is driver-layer (DS feedback, an event
  alignment reference, jam-clear controls, a hive-moved procedure, spares), not a mechanism rebuild.
- **What dies first:** match two, low battery — the fixed dwell opens the gate before the flywheels
  are at speed, ball one falls short of the 53.5 in mouth, and nothing on the drive station says so.
- **What I'd steal from this:** the decision to compress an entire scoring match into one parked
  action at one spot — no collect, no loop, four button presses and a hold — the lowest-workload
  scoring shape a rookie robot can be asked for.

*These findings are my opinions as a drive coach, labelled confident / hunch / test it; the C4 counts
above follow the frozen scorecard's tables exactly.*
