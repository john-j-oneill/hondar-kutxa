# driving review — flower-claim (stage 3 kill round, team rookie)

drive-coach. Read: `concept.md`/`concept.json`, `sketch.svg`, `games/biobuzz` (field.md, gaps.md, facts),
brief.jsonl, coach_notes.md, inventory_check.md, scorecard.md (C4 only). Not read: notes.md, other concepts,
existing reviews. These are opinions; the labels say how much I would stake on each.

**In one breath:** hand-load 3 POLLEN, scoop a NECTAR off the LOADING ZONE tile after the chime (placed there
by the drive team), hold it all while the clock runs down past 1:00, then gravity-dribble all four into one
chosen FLOWER's top bore so our NECTAR sits top-most and we own it. One trip per match, no AUTO scoring.

**What is right, before the attack:** gravity-only release through a geometrically one-at-a-time throat;
hard-stop-bounded poses that hold gravity with no current (kind to rookies and to a sagging battery); strict
honour of the 1:00 gate; no AUTO dependency; an honest unproven list with cheap tests attached. The bones are
worth keeping.

**The chain.** One scoring cycle needs ~12 links in a row: human touches the LZ tile first, in order
[match-90/G427] → stage position → scoop approach speed/angle → nest capture → queue undisturbed → gate closes
behind it → wait out the window [score-36] → path to the flower → park offset and squareness → PLACE calibration
constants right (measured at T405 on the event flower) → 3 POLLEN feed one at a time into the Ø4.0 bore
[field-52] → NECTAR last, in the bore and not on the ring. The driver feels maybe four of those links. Most of
what follows lives in the gap.

## Objections — worst first

**1. The scoop does not close on paper, and as written it opens the only thing holding your 3 POLLEN. — confident**
Step 2 runs the LZ approach with the tongue gate open so the NECTAR can enter through the throat; but the queue
layout — and the sketch's own label, "3 POLLEN queued over gate" — parks all three POLLEN on the ramp directly
above that same throat, held by the closed gate alone. Open it nose-down and the queue's floor is gone; the
concept never says what holds them. Second: at −45° nose-down (the concept's own convention, from its dump tilt)
my read of the sketch coordinates puts the nest seat ≈4.2 in above the slot mouth [computed from sketch.svg
coordinates; assumed], needing ≈57 in/s entry speed (√2gh, g = 386 in/s²) against the concept's own no-load
bound of 23.2 in/s — a factor of ~2.5. Either the pose, the speed or the capture path differs from what is
written, and no capture speed is stated anywhere; the concept says only "rehearsal required".
*When:* post-chime, every match, the first scoring action. *From the station:* the driver may see balls left on
the tile (spill) or see nothing at all (miss) — and can do nothing about either; there is no sensor and no
procedure. *Test (<1 h, extends their planned bench-scoop):* mock head section at candidate pitches on taped
tile, queue loaded first, hand-push the mock over a ball at measured speed; count nest seats AND POLLEN leaving
the slot during approach.

**2. One capture + one park = one chance; a miss is a silent zero and no recovery is planned. — confident**
Only the alliance with the top-most qualifying NECTAR in the flower scores, and only its elements count [score-39,
score-55]. No NECTAR in → placement scores 0 and the match is LEAVE 3. The concept rejects the two-trip variant
on timing and never states what the driver does after a failed place; the fallback "pick another flower of our
colour" requires reading flower contents nobody can see from the station — and every flower starts with 4 POLLEN
[field-75], so "already holds balls" may exclude nothing.
*When:* any match where the scoop or the NECTAR drop fails — the most likely outcome for rookies on a worn field.
*From the station:* a miss looks like nothing. No ball, no sound change, no light; "still aiming" and "over" look
identical.

**3. The NECTAR must find a Ø4.0 bore at 21.5 in through a throat the driver cannot see, across a stand-off
range that contains two known interferences. — confident on the arithmetic, hunch on the skill claim**
Clean entry needs the ball centre within roughly 0.1–0.3 in of bore centre (NECTAR up to 3.75 with variation
[gaps #5, assumed]; the backstop guides only the wall side, inner face 1.89 from centre [field-67]; nothing on
the field side until the ring at 2.4 [field-66], and gap #7 says whether a ball there rolls in or bounces out is
unknown). Even 1° of yaw swings the throat ≈0.16–0.24 in laterally, depending on pivot — the NECTAR's whole
tolerance [my arithmetic from sketch reach; assumed]; 5° ≈ 0.8–1.2 in. Stand-off c ∈ [2,5] [gaps #9]: the
concept's own geometry check carries −0.45 in chamfer-wall interference at c = 2 and −0.50 in backstop-tongue at
single ±1 — "cannot be cleared" — mitigated by "driver parks slightly further out", i.e. more eyeballing, plus up
to ~0.9 in field-side release offset that leaves the NECTAR riding the ring edge. The wrist servo candidate is
dimensions-only [concept unproven #5]; if it sags under dribble impact the release geometry moves with it.
*When:* PLACE, last 60 s, every match; worst when the event flower sits at the near end of the c/rim range and
T405 calibration is chasing it. *From the station:* the driver parks by eye at a wall flower, presses a button;
the throat hides under the forearm and the head overhangs the bore; success is watched as balls appearing — or
not — behind the head. Alignment is never visible before release. I would want a positive park feature or a
wider effective target, not more calibration faith. *Test (<1 h):* printed ring + backstop to Figure 9-12 sizes
on a board; mock chassis parked with deliberate ±0.5 in / ±1–2° errors; drop NECTAR and POLLEN from release
height; count entries vs offset.

**4. Jam clearance is an invisible depth judgement against a rule limit, and one-at-a-time holds only for
perfect spheres. — hunch → test it**
A ball stuck on the tongue → "re-tilt +2..3° then back"; a NECTAR wedged in the throat → "rock the dump tilt
deeper… before contact depth". Both need head-to-flower distance the driver cannot see at 21.5–28 in behind a
forearm silhouette; rock too deep at depth is match-73 territory (forcing, shaking — likely strategic) or a head
slam on the backstop; rock at the wrong moment dumps the queue out of order. The 3.9 in slot excludes two nominal
spheres, but balls vary ±0.15 and are not perfectly round [gaps #5; field.md]; a worn or dented piece can hang on
the tongue edge. An awkward LZ placement — off-centre, or a second NECTAR from a rookie drive team — has no
defined home: the nest is single-ball with a 0.4 in lip.
*When:* mid-place, under clock, after bumps. *From the station:* the driver sees a ball at the mouth or a flower
"refusing" the queue; correct rock depth and the match-73 line are both invisible from the chair; rookies freeze
or over-rock. *Test (<1 h):* on the planned drop rig add worst-case ball sizes, a deliberate tongue hang, and two
NECTARs placed 2 in apart on the tile; practise the rock procedure by hand on the mock and time it.

**5. The load is open-top, unsensed, exactly at the control cap for the whole carry — and nothing in the buy
list backs the arm up when it breaks. — hunch**
Peak control = 4 = the cap [match-51]; no count or order sensor; ~1 minute of carry-and-wait crosses worn tile
seams and legal contact (an opponent leaning on you at PLACE is ordinary play — nothing protects LZ or flowers,
gaps #4; contact during scoring is legal [match-72]); a shifted NECTAR or a dropped ball changes nothing
observable. Low battery sags the hub's 5 V servo rail mid-place → gate/wrist jerk over the bore; hard stops hold
arm pose at rest, not mid-motion, and say nothing about gate state under sag; runtime is unverified
[inventory_check unknown 5]. In a collision, PLACE with ~21 in of reach levers the printed shoulder bracket and
elbow housing; a cracked print between matches is a re-print on the one P2S (30–60 min, my estimate), not a
bolt-tighten — and the bought list contains no spare gears or printed parts at all.
*When:* carry→place, every match; worst on a sagging battery late in a tournament day. *From the station:* the
driver cannot tell 4 balls from 3, good order from bad, until balls fall — or don't; after a hard bump they
cannot tell whether the arm is still true without walking over, which is legal between matches, not during.
*Test (<1 h):* carry rig — mock head + 4 balls driven over tape seams and bumps, 20 cycles, log count/order
after each; separately run gate/wrist servos from a part-charged pack and watch for jerk.

**Clever for its own sake?** The position-sets-release-order scheme (nest, lip, dump tilt, rock procedure) is the
cleverest thing here and the part most likely to eat three weeks. Its payoff depends on flower contention the
driver cannot read. Also note: this is the concept's risk #1 on its own list, and my objection 1 says the paper
does not yet support it — a second reader may reasonably land below my C4 score.

## C4 scorecard counts (kept separate from the opinions above)

Instrument: scorecard.md §3 C4 anchors, judged against the shared rookie-calibrated phase bounds exactly as
written; scoring rule 1 — designer-claimed speeds/times are excluded. Gates G1–G6 are not mine to score. No
total computed.

Phase-bound arithmetic (card numbers only):
- Mid-case trip: collect 10 + drive 7 + align 6 + score 10 + return 5 = **38 s**. High case: 6 + 5 + 3 + 6 + 3 = **23 s**.
- The concept runs one trip per match; it has no collect-from-flower phase (collect_s dropped — the NECTAR comes
  from the LZ hand-off) and no return phase (single visit, ends STOW on hard stops).
- Charging the phases it does perform at the card's budgets: mid 10 + 7 + 6 + 10 = **33 s ≤ 38 s**; high
  6 + 5 + 3 + 6 = **20 s ≤ 23 s**. (Charging all five phases verbatim — 38 / 23 — also passes.) Timing clause:
  **PASS** at mid and high, with margin, because it is a single-trip concept.

Anchor clauses, item by item:
- Anchor 5: (a) repeats inside high bounds — yes on timing. (b) "a miss is recoverable without stopping the
  match" — **no**: objection 2 (silent zero path via score-39; no recovery planned or priced). (c) "no phase
  needs hand-eye skill beyond driving to a spot" — **no**: scoop capture speed/angle, sub-degree park for the
  NECTAR, jam-rock depth (objections 1, 3, 4). → not 5.
- Anchor 3: (a) repeats inside mid bounds — yes. (b) "a rookie driver can run it after one demonstration" —
  **no**: the concept's own unproven list ranks nest capture first with "rehearsal required" and no success rate
  claimed; calibration constants must be measured at T405 on the event flower; the jam procedure needs judgement.
  → not 3.
- Anchor 0: "needs more speed, precision or driving skill than these rookies have" — true of the NECTAR ball
  alone (objection 3), but a real repeatable scoring action exists and its time budget fits with margin, so not a
  flat 0. (Card baseline: C4 = 0 for a robot with no scoring action at all.)
- Interpolation between 0 and 3: above 0 — the action exists, timing is generous, hard-stop poses lower the skill
  floor; below 3 — neither the one-demonstration clause nor the recoverability clause holds. **C4 = 2.** A second
  reader landing at 1.5–2.5 is inside the card's one-point tolerance.

---

**C4: 2 / 5**
**Verdict: fix** — keep the bones, fix the scoop and the miss story before stage 4 commits to the arm.
**What dies first:** the NECTAR's last inch — a Ø3.6–3.75 ball entering a Ø4.0 bore at 21.5 in through a throat
hidden under the forearm, parked by eye across a stand-off range that contains two known interference cases; on
match day it lands on the ring more often than in it.
**What I'd steal from this:** the release philosophy — gravity-only dribble through a geometrically
one-at-a-time throat, with hard-stop-bounded poses that hold gravity without current. That survives whatever
happens to the arm, the scoop and the servo choice.