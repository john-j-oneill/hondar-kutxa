# BIOBUZZ — four scoring strategies, team rookie

Stage 2, step C. Written 2026-12-25. Words first: no CAD, no parts, no winner picked.

**Sources read for this file:** `teams/rookie-qwen4-haiku/brief.jsonl`, `teams/rookie-qwen4-haiku/coach_notes.md`,
`teams/rookie-qwen4-haiku/biobuzz/match_model.md`, `teams/rookie-qwen4-haiku/biobuzz/inventory_check.md`, `games/biobuzz/field.md`,
`games/biobuzz/gaps.md`, and the fact files `games/biobuzz/facts/scoring.jsonl`, `match.jsonl`, `robot.jsonl`,
`field.jsonl`.

**Fact marks.** `[sourced]` = a fact id or a named file in this workspace. `[assumed]` = an estimate carried from
`gaps.md` or from the match model. `[measured]` = read directly from a file here. Nothing below is filled in from
memory: `games/biobuzz/memory.md` records that this game is not recognised, so every number comes from the files above.

**Decisions recorded (this run was unattended, so they were decided, not asked):**

1. `teams/rookie-qwen4-haiku/biobuzz/scorecard.md` was **not opened** — the design role forbids it. The team's criteria come from
   `brief.jsonl`, `coach_notes.md` and the coach's restatement: match points only (no ranking points), any field
   scoring counts as meaningful, assume rookie drivers, and keep the assumed ranges because there is no real-field
   testing.
2. No mechanism, drivetrain or part is named anywhere in this file. Jobs are stated with field numbers only.
3. No arithmetic is done here. Point totals are quoted from `match_model.md`; anything else says **not modelled**.
4. Every play has to fit the brief's firm limits and the game's robot limits: at most 4 motors and 4 servos
   `[sourced: brief-05, brief-06 — must]`, an 18 × 18 × 18 in starting cube `[sourced: robot-13/14/15, R102]`, and after
   the start 18 × 24 in horizontal by 29 in vertical, enforced physically `[sourced: robot-20/21/22, R105/G416]`. There is
   no weight limit `[sourced: robot-19]`. Pre-loaded balls may stick out of the starting cube `[sourced: robot-17]`.
5. The biggest unknown for every play below is **gaps #1: how many balls must land in a CELL to tip a HIVE**. The manual
   says only "enough"; the range every model uses is 4 / 8 / 15 extra POLLEN for the first TIP (low / mid / high) and
   7 / 12 / 21 for each later one `[sourced: gaps.md ranges table, gap #1; assumed]`.

---

## 1. Every way to score match points

Coach: match points only, no ranking points `[sourced: coach_notes.md]`. Fouls are not a target, they are a hazard
(`[sourced: score-71/72, score-76, match-78]`).

| # | Way to score | Points | Condition and when assessed | Facts |
|---|---|---|---|---|
| 1 | LEAVE | 3 | AUTO only; no longer contacting the perimeter wall; assessed at end of AUTO | score-48, score-46, score-27, match-108 |
| 2 | PARK in AUTO | 5 | at least partially in the LOADING ZONE; assessed at end of AUTO | score-49, score-47, score-27, match-109 |
| 3 | PARK in TELEOP | 5 | at least partially in the LOADING ZONE; assessed at end of MATCH | score-50, score-47, score-28, match-109 |
| 4 | HIVE TIP | 20 each | the hive reaches its other stable state and the previously free damper touches the frame; only by launching into the upward-facing CELL; counted all match until everything is at rest | score-51 (AUTO), score-52 (TELEOP), score-31, field-48/49/50, score-32, match-67/G417, score-22 |
| 5 | POLLEN or NECTAR left in an upward CELL ("residue") | 2 each | upward-facing CELL only; assessed after everything is at rest at MATCH end | score-53, score-34, score-24 |
| 6 | Element in a FLOWER you own | 2 each | owner = alliance with the top-most qualifying NECTAR of its color; element at least partially between top and middle rings; entered only into the top; scoring may not begin until 1:00 remains | score-55, score-39, score-35, score-37, match-70/G418, field-69, score-36, match-02 |
| 7 | Bottom NECTAR Bonus | 5 | alliance holding the bottom-most scoring NECTAR of its color | score-54, score-38, score-40/41 |
| 8 | Element in a GARDEN | 1 each | at least partially in the GARDEN; points go to that GARDEN's own alliance; assessed at end of TELEOP after rest | score-56, score-43, score-44, score-26 |

Supporting facts used throughout: AUTO is 30 s, then an 8 s transition with no powered movement, then 2 minutes of
TELEOP `[sourced: score-02/03/04, match-03/04/05, match-45/G403, score-29]`. A robot may control at most 4 scoring
elements at once, and "control" includes intentionally pushing (herding) `[sourced: match-51/G407, match-98]`;
inadvertent bulldozing is not control `[sourced: match-52]`, and repeatedly going over the limit is likely strategic even
with a keep-4-and-discard sort `[sourced: match-53]`. Supply: 40 POLLEN total = 4 pre-loaded per robot, 4 in each of the
4 FLOWERS, 4 in each GARDEN `[sourced: score-05/06/07/08/09/10, field-72/75/76/77/78]`; 3 NECTAR start in each upward
CELL and 5 sit in each ALLIANCE AREA `[sourced: score-16/17, match-12/13]`. At setup the robot must touch the perimeter
wall, must be in contact with exactly its 4 pre-loads, may not be in the LOADING ZONE and may not contact a FLOWER or its
scoring volume `[sourced: match-35/36/37/39, score-11]`.

### Combinations that were considered

The game only offers the eight ways above, so the sensible combinations are: LEAVE alone; LEAVE + PARK (AUTO or TELEOP);
LEAVE + TIP cycles; LEAVE + residue; LEAVE + residue + TELEOP PARK; LEAVE + FLOWER ownership (+ Bottom Bonus);
LEAVE + GARDEN herding; and pairs of those (tips + flower, tips + garden, flower + garden). Each combination was then
tested against the rules, the brief, and the "no partner or opponent help" filter. What survived is in section 2. What
did not is listed one line each at the end.

---

## 2. The four plays

They differ on all three axes the coach asked for: **what** they score (TIP vs residue+park vs FLOWER vs GARDEN),
**where** they get it (the CELL at 53.5 in, the LOADING ZONE, a FLOWER top at 21.5 in, a 2 in deep strip at a corner), and
**what happens when gaps #1 goes the wrong way**. Plays 2, 3 and 4 do not need the TIP threshold at all; play 1 is built
around it and keeps a fallback if it fails.

Point totals: only play 1 has a modelled total, quoted from `match_model.md`. The others are **not modelled** — the match
model deliberately leaves them out, and inventing numbers for them here would break the no-arithmetic rule.

---

### Play 1 — folder `hive-tips`

**The play.** In AUTO the robot drives off the perimeter wall in the first seconds and stays out of it, which is the only
scoring it plans for itself there. All of TELEOP is repeated trips: take up to 4 POLLEN out of the bottom of a FLOWER,
carry them to a launch spot about 4 ft beyond the upward-facing CELL opening, aim at that opening and shoot; when enough
balls have landed the hive tips and the spot moves to the other side, so the robot re-aims and keeps going until the clock
forces it to stop launching early enough for everything to be at rest before 0:00.

**What it must be able to do** (jobs and numbers, no mechanisms):

- Take in **4 POLLEN at once** from the bottom opening of a FLOWER: **3.55 in tall × 3.57 in deep**, opening toward the
  field, with only about **0.3 in** of clearance under the middle ring `[sourced: field-55/56/63/64, field-69; assumed
  clearance from gaps #6, computed there from nominals]`.
- Never hold more than **4** elements at a time `[sourced: match-51/G407, match-98]`.
- Shoot through an opening **20 in wide × 14 in tall**, tilted **30°**, whose lower edge is **53.5 in** above the tiles
  (upper edge 65.6 in) and which leans outward and 30° up `[sourced: field-42/43/45/46, field-39/40, field-37]`.
- Shoot from about **4 ft** beyond the opening's lower edge, aligned with the hive centre at **X = −12.75 in**; the two
  launch spots are **(−12.75, −67)** before the first TIP and **(−12.75, +67)** after it, because the up CELL swaps sides
  at every TIP `[sourced: match_model.md distance table, computed from field.md; gaps #2 for the swap]`.
- Reach collection sources **3–12 ft** from whichever spot is in use (FLOWER centres are ~(+24,−69), (−69,−24),
  (−24,+69), (+69,+24)) `[sourced: match_model.md; FLOWER centres approximate ±1–2 in, gaps #9]`.
- Aim at AprilTag clusters of four **3.25 in** squares on the underside of a CELL floor, tilted 30°, swapping between
  rough heights **49.9 in (up)** and **34.2 in (down)** `[sourced: field-81/82/83/84, field-37; heights computed in
  field.md; movement is gaps #11]`.
- Fit the sizing limits: 18 in cube at the start `[sourced: robot-13/14/15]`, 18 × 24 in horizontal and 29 in vertical
  after `[sourced: robot-20/21/22]`, and keep anything that must pass under the hive frame at **28 in or less** because
  the down CELL's lowest point is only **30.6 in** `[sourced: field-38; assumed limit from gaps #10]`.
- Stop launching early enough that TIPS and residue are assessed with everything at rest `[sourced: score-22, score-24]`.

**What it skips, and why that is fine.** It skips FLOWERS as a scoring target (they are supply only), skips the GARDEN and
skips PARK. That is fine because the alliance keeps its free 4 GARDEN points untouched, and the only points it gives up
are the alliance's free 6 CELL points when a TIP happens — booked in `match_model.md` as `cell_free_given_up`. A rookie
robot cannot run two scoring jobs inside 120 s of TELEOP `[sourced: match_model.md]`.

**When gaps #1 goes the wrong way.** This is the play that bets on it, so it is written to survive losing the bet: if the
threshold sits at the pessimistic end (15 for the first TIP) the robot simply never tips and its score is carried by
residue instead. `match_model.md` gives the three outcomes of this exact plan as **11 / 19 / 57 points (low / mid /
high)**, against a floor of **8 points in every case** for a drive-only robot; and it notes that at the pessimistic
threshold a single TIP earns fewer points than leaving the same balls in the CELL, so the plan must be allowed to stop
rather than forcing a TIP.

**What would sink it.** (a) The landing share being far below the modelled range, or the threshold above 15 — then no TIP
happens at all. (b) POLLEN not coming out of FLOWER bottoms: that is the whole 16-ball supply outside the pre-loads
`[sourced: gaps #6; assumed pull-out force, coach's decision for every concept alike]`. (c) Not knowing where balls go
after a TIP or whether they stay in a tilted CELL `[sourced: gaps #2, gaps #8]`.

**Cheapest tests, early and without a field.** Buy the real balls first (am-5851 / am-5852), weigh, measure and drop-test
several of each `[sourced: gaps #5 "Find out"]`; print a FLOWER test rig from the Figure 9-12 sizes (lower ring hole
**2.79 in** against a **2.8 in** ball, **0.3 in** under the middle ring) and pull a full stack of 4 `[sourced: field-58/60,
field-65; gaps #6]`; run launch trials from ~4 ft into a mock CELL built to the 20 × 14 in opening at 30° and count what
lands `[sourced: field-42/43, field-37; gaps #8 "Find out"]`. Counting balls on a real hive (gaps #1) needs a hive we do
not have — `coach_notes.md` says there is no real-field testing — so this play must keep its residue fallback rather than
assume a threshold.

**Fact ids.** Rules: match-51/G407, match-52, match-67/G417, match-45/G403, match-35/37/39, match-98. Points and timing:
score-48/46/27 (LEAVE 3), score-51/52 (TIP 20), score-53/34/24 (residue 2), score-22, score-02/03/04. Field: field-39/40,
field-42/43, field-37, field-38, field-55/56, field-58/60, field-65, field-69, field-81–84. Brief: brief-02, brief-05/06.
Model: `match_model.md` (11 / 19 / 57; floor 8).

---

### Play 2 — folder `residue-park`

("Residue" is the match model's name for POLLEN or NECTAR left in an upward CELL at MATCH end, worth 2 each
`[sourced: score-53, score-34, score-24]`.)

**The play.** In AUTO it drives off the wall and stops; in TELEOP it puts the balls it starts with into the alliance's
upward-facing CELL and takes no FLOWER trips at all, so nothing in the plan depends on how many balls tip a hive. It then
finishes the match at least partially inside the LOADING ZONE and holds position there until 0:00.

**What it must be able to do:**

- Shoot **4** balls through an opening **20 in wide × 14 in tall** with its lower edge **53.5 in** above the tiles, from
  about **4 ft** `[sourced: field-39/42/43; launch distance from match_model.md]`.
- Start with exactly **4** pre-loaded POLLEN in contact with the robot and hold at most **4** at once `[sourced:
  match-39/G304, score-10/11, match-51/G407]`.
- Drive off a perimeter wall it is touching at setup, in the first seconds of AUTO `[sourced: match-35, score-46/48]`.
- Reach a LOADING ZONE **23 in wide × 11 in deep** and stay at least partially inside it until the end of the MATCH
  `[sourced: field-15/16, score-105/106, match-110/111, score-47/50/28]`.
- Not start in that zone, and not contact a FLOWER or its scoring volume at setup `[sourced: match-37, match-36]`.
- Stay inside the sizing limits `[sourced: robot-13/14/15, robot-20/21/22]`.

**What it skips, and why that is fine.** It skips FLOWER trips — which also removes any dependence on the untested
pull-out force in gaps #6 — and skips the GARDEN and any TIP chasing. That is fine because the alliance keeps its free 4
GARDEN points and its free 6 CELL points unless a TIP happens by accident, and because this play's whole point is to need
as few untested things as possible. If the team later wants more balls it can add FLOWER trips, but then it inherits
hive-tips' supply chain and loses the independence that makes this a different strategy.

**When gaps #1 goes the wrong way.** It does not move. This play never asks how many balls tip a hive; it scores 2 per
ball that lands and stays, and if the threshold happens to sit at the optimistic end (4) the four pre-loads tip the hive
anyway and the plan scores better than planned — a windfall it never counts on `[sourced: gaps #1 range; the −6 give-up
and the side swap are booked in match_model.md]`.

**What would sink it.** Its ceiling is low and its supply is one-shot: if launches bounce out or miss, the destination of
those balls is unknown and counted nowhere, and there is no second source `[sourced: gaps #8 "don't assume a bounce-out
limit", gaps #5 for ball properties]`. Then the score falls back to LEAVE + PARK, which is exactly the 8-point floor
`match_model.md` says every concept must beat and which `brief-02` does not accept as a sufficient answer on its own.
Second risk: nothing protects the LOADING ZONE from an opponent `[sourced: gaps #4 — the manual is silent]`, and whether
the robot can reach and hold the zone in the leftover seconds is **not modelled** (`park_s` is an assumed 8 s in
`match_model.md`).

**Cheapest tests, early.** The same ball purchase and drop-test as play 1 `[sourced: gaps #5]`, then ~20 launches from
~4 ft into a mock CELL at the real opening size and lean, counting landings — that measures the only unknown this play
really depends on `[sourced: gaps #8 "Find out": launch tests into a real or mock CELL]`. In parallel, in the gym, tape a
23 × 11 in rectangle and time a rookie driver reaching it, stopping with any part inside, and holding for the last
seconds of a 2-minute run `[sourced: field-15/16; the hold time is assumed]`.

**Fact ids.** Rules: match-39/G304, match-35/36/37, match-51/G407, match-45/G403, match-108/109. Points and timing:
score-48/46/27 (LEAVE 3), score-50/47/28 (TELEOP PARK 5), score-53/34/24 (residue 2 each), score-02/04. Field: field-39,
field-42/43, field-15/16, score-105/106, match-110/111. Brief: brief-02 (this play must not become move-or-park only —
the residue is what makes it scoring), brief-05/06.

---

### Play 3 — folder `flower-claim`

**The play.** In AUTO it leaves the wall as usual. In TELEOP it carries POLLEN to one chosen FLOWER on its own half and
puts them into that FLOWER's **top** opening, then, once 1:00 remains, takes a NECTAR that an own-color drive team member
has put on the LOADING ZONE tile and places it in the same top so our NECTAR is the top-most qualifying one of our color
in that FLOWER — which makes us the owner, and every element at least partly between the top and middle rings scores 2
for us.

**What it must be able to do:**

- Place a ball into a **4.0 in diameter** opening whose top face is **21.5 in** above the tiles `[sourced: field-52/59,
  field-53/61]`.
- Clear a **1.25 in** backstop standing on the wall side of that opening, and land within about **1.89–2.40 in** of the
  opening centre (1.89 to the backstop's inner face, 1.94 to its angled segment, 2.40 to the opposite ring edge)
  `[sourced: field-54/62, field-67/68, field-66]`.
- Fit a **3.6 in** NECTAR through that opening with about **0.2 in** to a side, and a **2.8 in** POLLEN through the same
  path `[sourced: score-107/108, field-70/71; clearance assumed from nominals in gaps #7]`.
- Keep everything it holds to **4** elements `[sourced: match-51/G407, match-98]`.
- Work against a wall-mounted FLOWER without grabbing, shaking it or forcing anything out — touching the FLOWER or its
  contents during allowed scoring or removal is fine `[sourced: match-72/G418 permitted; match-64/G415 and match-73
  prohibited]`.
- If it also uses the FLOWER's staged POLLEN as supply, reach the bottom opening **3.55 in × 3.57 in** `[sourced:
  field-55/56/63/64]`; removing POLLEN from the bottom is allowed and NECTAR may never be removed `[sourced: match-71/G418]`.
- Time the last minute correctly: FLOWER scoring may not begin until 1:00 remains, marked by a chime on the field timer
  `[sourced: score-36, match-02, match-57/G410]`.

**What it skips, and why that is fine.** It skips the HIVE completely — no shooting at any CELL — and skips the GARDEN.
That is fine because the alliance keeps its free 6 CELL points (nothing tips) and its free 4 GARDEN points, and because
one rookie robot cannot run hive tipping and flower claiming in the same match `[sourced: match_model.md]`. It also skips
any dependence on gaps #1.

**When gaps #1 goes the wrong way.** Not at all: this play scores in a FLOWER, never in a CELL, so the TIP threshold is
irrelevant to it. Its own unknowns are different — gaps #3 (a low NECTAR may lock the POLLEN above it; until proven
otherwise assume it blocks) and gaps #7 (placement accuracy and capacity, assumed 5–9 balls).

**What would sink it.** (a) Ownership is contestable: the owner is whoever holds the top-most qualifying NECTAR of their
color in that FLOWER `[sourced: score-39]`, and no rule protects a FLOWER from an opponent `[sourced: gaps #4 — silent]`;
if the opponent gets a higher qualifying NECTAR of their color into our flower, the flower and everything in it scores for
them. (b) gaps #3: if a bottom NECTAR blocks the stack, the staged supply is unusable and we are limited to what we carry
in. (c) gaps #7: with about 0.2 in a side, a sloppy placement bounces off the ring or perches above the volume, and a
perched ball outside the volume does not count `[sourced: field-69; score-42 shows a NECTAR perched above a ball marked
not inside]`. (d) The drive-team hand-off must touch the LOADING ZONE tile before any robot or field element, or it is a
MINOR FOUL per NECTAR `[sourced: match-90/G427, score-105]`, and NECTAR entered before 1:00 is a MAJOR FOUL per NECTAR,
20 points to the opponent `[sourced: match-57/58/G410, score-72]`. Human totals are **not modelled**.

**Cheapest tests, early.** Print the top ring and backstop to the Figure 9-12 sizes (4.0 in opening, 1.25 in backstop,
centre-to-backstop 1.89 in) and drop real 2.8 in and 3.6 in balls by hand with deliberate aim error, counting what ends at
least partly between top and middle rings `[sourced: field-52/54/59/62/67; gaps #7 "Find out": printed top ring and
backstop with real balls]`. In the same session, drop a 3.6 in NECTAR into a printed FLOWER body and try to pull a stack
of 2.8 in POLLEN from the bottom to see whether it blocks `[sourced: gaps #3 "Find out"; field-58/60 for the 2.79 in
hole]`. Rehearse the drive-team part with no robot at all: one member puts a NECTAR on a taped LOADING ZONE tile and hands
it over, timed against a 1:00 chime `[sourced: match-90/G427, match-02]`.

**Fact ids.** Rules: match-70/G418 (top only), match-71/G418 (POLLEN from the bottom only), match-72/73, match-64/G415,
match-57/58/G410 (last 60 s for NECTAR), match-90/G427 (LOADING ZONE tile), match-91/G427 (humans never score into a
HIVE or FLOWER), match-51/G407, match-36/37. Points and timing: score-55 (element 2), score-54/38 (Bottom Bonus 5),
score-39 (owner), score-35/field-69 (scoring volume), score-37, score-36, score-21/20 and match-87/88 (NECTAR entry
allowance), score-25 (assessment), score-02/04, match-02 (1:00 chime). Field: field-52/59, field-53/61, field-54/62,
field-66/67/68, field-55/56, field-58/60, field-65, field-70/71, score-107/108. Brief: brief-02, brief-05/06.

---

### Play 4 — folder `garden-herd`

**The play.** In AUTO it leaves the wall. In TELEOP it moves POLLEN along the tiles into the GARDEN strip at the corner
nearest our own ALLIANCE AREA, keeping the alliance's staged 4 in the strip while adding to it, and stops with everything
at rest before 0:00 so the end-of-TELEOP assessment sees them inside.

**What it must be able to do:**

- Leave a ball at least partially inside a strip **23 in long × 2 in deep**, defined by two **1 in** tape strips and
  infinitely tall `[sourced: score-103/104, field-19/20/21, field-22/23]`.
- Work a **2.8 in** ball along foam tiles **0.59 in** thick on a **24 × 24 in** tile grid, inside a field **144 × 144 in**
  `[sourced: field-05/06/07/08, field-03/04]`.
- Reach that corner from a start on our own half's perimeter wall, without starting in the LOADING ZONE or contacting a
  FLOWER `[sourced: match-37, match-36]`.
- Hold at most **4** elements at once if it carries them; herding counts as control `[sourced: match-51/G407, match-98]`.
- Stay inside the sizing limits, and keep anything passing under the hive frame at 28 in or less if a route needs it
  `[sourced: robot-20/21/22; field-38; gaps #10]`.
- Stop with everything at rest: GARDEN points are assessed at the end of TELEOP once all robots and elements have come to
  rest `[sourced: score-26, score-43]`.

**What it skips, and why that is fine.** It skips the HIVE, skips FLOWERS and skips PARK. That is fine because it adds to
the alliance's free 4 GARDEN points rather than replacing them, because it needs no aiming at any height (the tallest
thing it deals with is a ball on the tiles), and because it is the one play here whose only unknown — how many pushed
balls end up scoring — is a range `gaps.md` hands to every team identically.

**When gaps #1 goes the wrong way.** Not at all. Nothing in this play touches a CELL, so the TIP threshold never enters.
Its own sensitivity is the herding share: **0.4 / 0.7 / 0.9** of balls pushed towards a GARDEN end up scoring
`[sourced: gaps.md ranges table; assumed, same range for every team]`. Totals for this play are **not modelled** — the
match model deliberately does not use that range.

**What would sink it.** (a) The share being at the low end: at 0.4 most pushed balls stop short of a strip only 2 in deep
and score nothing `[sourced: field-20, score-104; gaps range]`. (b) Herding is uncontrollable in direction: GARDEN points
go to the alliance of that GARDEN's color `[sourced: score-44]`, so a ball shoved towards the far corner scores for the
opponent. (c) It can undo free points — either alliance may remove elements from any GARDEN and none are protected
`[sourced: score-45, match-45]`, so pushing near the strip can knock our own staged 4 out of it, and those 4 are worth 1
each to our alliance `[sourced: score-08, score-56; listed as free points in match_model.md]`. (d) A robot that controls
more than 4 at once while herding is likely strategic even if it discards the extras `[sourced: match-53/G407]`.

**Cheapest tests, early.** Tape a 23 × 2 in strip on gym tiles with the real balls and push N balls from a few feet,
counting how many end at least partly inside — that measures the one assumed range this play lives on, directly
`[sourced: score-103/104; gaps ranges table]`. Then repeat with the strip's own 4 staged balls in place to see how often
a push displaces them `[sourced: score-45]`. No hive, no field, no printing needed beyond tape.

**Fact ids.** Rules: match-51/G407, match-53, match-98, match-45/G403 (transition), match-36/37, match-64/G415. Points
and timing: score-56 (GARDEN element 1), score-43 (at least partially in), score-44 (points go to that GARDEN's
alliance), score-45 (not protected), score-26 (assessment), score-48/46/27 (LEAVE 3), score-08/09 (staged 4), score-22
(rest). Field: field-19/20/21, field-22/23, score-103/104, field-03–08, field-38. Brief: brief-02, brief-05/06.

---

## 3. Dropped — one line each

Combinations and actions that were considered and rejected, with the reason:

1. **LEAVE + PARK only** (8 points in every case) — ruled out as a whole answer by `brief-02` ("score in one meaningful
   way, not just move or park"); kept only as a topping on plays 2 and 4 `[sourced: score-48/50; match_model.md simple
   plan]`.
2. **PARK in AUTO** (5) — no tested autonomous path into an 11 in deep zone, the robot may not start there, nothing
   protects the zone, and it is unmodelled `[sourced: score-49/47/27, match-37, gaps #4; match_model.md "left out"]`.
3. **Completing a TIP in AUTO with the 4 pre-loads** — the same 20 points with extra risk: an early TIP flips the up CELL
   and moves the launch spot, and rookie auto is drive-only `[sourced: score-23, gaps #2; match_model.md]`.
4. **Pushing balls into the opponent's GARDEN** — GARDEN points go to that GARDEN's own alliance, so it hands the
   opponent 1 per ball `[sourced: score-44]`.
5. **Spending our own GARDEN's staged 4 as ball supply** — destroys the alliance's free 4 points for a ball we could get
   elsewhere `[sourced: score-08/56; match_model.md "Free alliance points"]`.
6. **Removing NECTAR from a FLOWER** — only POLLEN may be removed, and only from the bottom `[sourced: match-71/G418]`.
7. **Pulling POLLEN through the side, shaking a FLOWER, or holding NECTAR against its pipes** — likely STRATEGIC
   `[sourced: match-73/G418]`.
8. **Launching at the opponent's HIVE to deny or to add** — scores nothing; launching to impede a TIP is likely strategic,
   denial is capped at 8 elements, and the manual is silent on adding to the opponent's CELL `[sourced: match-68/G417,
   match-59/G411, gaps #4]`.
9. **Catching or deflecting balls released by a tipped hive before they touch something else** — prohibited, and where
   they land is unknown anyway `[sourced: match-55/G409, gaps #2]`.
10. **Controlling the opponent's NECTAR** — prohibited `[sourced: match-54/G408]`.
11. **Entering NECTAR into a FLOWER before 1:00 remains** — MAJOR FOUL per NECTAR, 20 points to the opponent; the chime
    marks 1:00 on the field timer `[sourced: match-57/58/G410, score-72, match-02]`.
12. **Humans scoring into a HIVE or FLOWER** — never allowed; humans may only put NECTAR on the LOADING ZONE tile for the
    robot to pick up `[sourced: match-91/G427, match-90/G427]`.
13. **Blocking, pinning or denying the opponent as a plan** — scores no points, pins are capped at 3 s and denial at 8
    elements, so it is a foul risk with no reward `[sourced: match-78/G421, match-59/G411]`.
14. **Hive tipping and flower claiming in the same match** — one rookie robot cannot run both scoring jobs inside 120 s of
    TELEOP; unmodelled `[sourced: match_model.md]`.
15. **Chasing ranking points (SWARM, POLLINATOR, WIN/TIE)** — excluded by the coach, and one robot alone reaches at most
    8 of the 16 combined LEAVE + PARK points and 3 TIPs `[sourced: coach_notes.md; score-57–67; match_model.md ranking
    section]`.

---

## 4. What stage 3 should carry forward

- Every number above that is `[assumed]` comes from `gaps.md` and must stay adjustable in software; `coach_notes.md` says
  there is no real-field testing, so the assumed ranges are kept.
- Plays 2, 3 and 4 are **not modelled**. If the coach wants comparable totals, the match model has to be extended — that
  is a stage 1 job, not something to invent here.
- The cheapest first spend is the same for all four: buy the real balls (am-5851 / am-5852) and run the gym and printed-rig
  tests listed under each play. Those tests decide gaps #1's practical size, #5, #6, #7 and #8 without a field.