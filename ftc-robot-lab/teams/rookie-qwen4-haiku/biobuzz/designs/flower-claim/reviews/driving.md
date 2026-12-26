# driving review — flower-claim v2.4 (stage 3 kill round, team rookie, recheck after the rules, mechanism and driving round)

drive-coach. Read: `concept.md` (v2.4, including "Changes after review (v2.3 → v2.4)"), `layout.md` (v2.4), the earlier
driving review in this folder (only to check its objections), the game facts cited below, `brief.jsonl`, `scorecard.md`
(C4 only). Not read: notes.md, other reviews, other concepts, git history, memory, inventory. These are opinions; the labels
say how much I would stake on each.

**In one breath:** hand-load three POLLEN into the rack and one into the lane; in AUTO the robot drops the lane ball on the
tiles and leaves the wall; a driver places one NECTAR on the LOADING ZONE tile; the robot reverses onto it; it runs past the
dropped ball; it drives its head into one FLOWER's backstop until it seats; the panel opens and the NECTAR drops through.
One element, one trip, no retry.

**Better than before:** the placement is no longer aimed by eye. The flower's own backstop sets the aperture, and the driver
can see the seat before the release. The driver's offload, the second NECTAR and the blade are gone, so the driver's job is
one capture and one push.

## Objections, worst first

**1. The placement is now a push into the backstop: untested, possibly against a rule, with no fallback. — confident on the
dependence; hunch on skill and on the rule.**
Registration replaces last round's aim-by-eye. The designer's repeatability (0.1 in) is an assumption, untested, and a yawed
approach seats the head on a corner, which puts the NECTAR on the ring. The rules are not settled: the facts I checked do not
ban pushing a robot into a flower to set aim, but match-73 lists forcing and holding NECTAR to the pipes as likely strategic.
If the coach reads registration as forcing, the placement is back to aim-by-eye, and the one element is 0.
*When:* PLACE, every match. *From the station:* the head against the flower wall is visible, so the seat is visible; whether
the aperture sits on the bore is not.
*Test it (under an hour):* tape the Figure 9-12 ring and backstop to a board. A non-designer drives a mock head into it at yaw
0, ±2 and ±5 degrees, ten pushes each; record whether the aperture centre lands within ±0.2 in of the bore centre. Put the
match-73 question to the coach before the rig is built.

**2. The route past D, at the cap of four elements, is unchanged and unfixed. Also the AUTO bounce. — confident on the
geometry; hunch on the outcome.**
After the capture the controlled elements are A, B, C and N1: four, at the cap [match-51]. The chassis corner is 0.8 in from
D at (−56, 6), and the yaw sweep is not sampled. A touch that herds D is a fifth element [match-98]: a verbal warning if
momentary, a major foul if strategic [match-51]. The staging drop of D is a robot act in AUTO, 4.45 in onto the tiles and
0.51 in clear of the front face. A bounce toward the robot reopens control, and a ball that bounces under the chassis cannot
be cleared from the station.
*When:* every match, straight after the capture and in AUTO. *From the station:* an 0.8 in margin judged by eye; a touch makes
no sound or light; a ball under the chassis is not visible at all.
*Test it:* tape the route at layout scale, a 2.8 in ball at D's spot, ten runs with four weights on the carry; count touches.
Then ten drops of a worst-size ball from 4.45 in onto a taped band; record bounce distance and any contact with the front face.

**3. There is no stop at PLACE, so a sag or a dead battery drops the arm over the flower. New. — hunch → test it.**
The stops are drawn only at STOW. At PLACE the arm is held by the shoulder motor under current; the concept sizes that hold
at 4.47 N·m on the elbow and 8.28 N·m on the shoulder at SCOOP (shares 0.70 and 0.65). The registration push also stalls the
drive motors into the flower, and the fuse budget is 21.8 A stall against a stock 20 A fuse. The wrist and trap servos run from
the hub's 5 V rail. A sag mid-place lets the arm fall or the trap twitch over the bore. The power-off hold is not shown.
*When:* PLACE, and any match with a low battery. *From the station:* an arm that drops looks like a missed release; a twitching
trap looks like a lost ball.
*Test it:* hang weights at PLACE on the bench with power off and watch for drift. Then run the push and release on a battery
near 10 % charge and log arm and trap motion.

**4. The acetal gears fail the designer's own sum at stall, and nothing spare is bought. — hunch.**
The concept's stated sum has the 15 mm acetal 30T pairs failing 2 to 4 times at stall, and the vendor gives no strength. A
stall into the flower or a hard PLACE push can strip a tooth. The buy list has no spare gears, and the fix is a new gear
between matches.
*When:* any stall at PLACE or SCOOP. *From the station:* a slow or sagging arm that the driver cannot distinguish from a
drive problem.
*Test it:* the concept's own test (one acetal pinion on the bench, 10 s stall against a stop, then inspect the teeth).

**5. The count is at the cap of four and nothing shows it; a dented ball can wedge a panel seam. — hunch → test it.**
The blade is gone, so the blade-wedge risk is gone. The twin panel still slides in 0.1 in seams, and a dented NECTAR or worn seam
can wedge it; the only clearance the concept gives is power-off hand removal [robot-41], which cannot happen mid-match. Nothing
shows the count or order of the four controlled elements.
*When:* the carry and the release. *From the station:* a trap that did not open looks the same as one that opened on an empty
head.
*Test it:* 20 open-close cycles of the trap with worst-size balls, one dented ball placed on a seam on purpose; log stalls and
whether a re-command clears them.

**Clever for its own sake?** Still the flat floor, which holds balls without a sensor. The sequencing is simpler now; it still
has to be right on rookie software. Minor.

## Last round's objections: status

| last round's objection | now |
|---|---|
| 1. One capture and one park: one chance, silent zero, no recovery | **Partly fixed.** One element is worth flat 2, so a miss costs less. Still no retry. Objection 1. |
| 2. NECTAR by eye into the Ø4.0 bore, behind the head, stand-off range | **Partly fixed on paper.** Registration sets aim by contact. The repeatability is untested. Objection 1. |
| 3. Route past the abandoned D, at the cap | **Not fixed.** Objection 2. |
| 4. Driver offload of A and the AUTO drop of D | **Offload removed.** The AUTO bounce is still open. Objection 2. |
| 5. Blade and panel wedge, count unseen | **Blade removed.** Panel wedge and the unseen count remain. Objection 5. |
| 6. Tall arm over the flower, margins, no spares | **Changed.** The head now touches the backstop on purpose. No PLACE stop, and still no spares. Objections 3 and 4. |

The v1 objections (tongue gate, nest, rock depth) stay resolved.

## C4 scorecard counts (kept separate from the opinions above)

Instrument: scorecard.md §3 C4 anchors, against the card's rookie-calibrated phase bounds, as written. Per §5 rule 1 and the
stage 2 rule, the designer's own times, speeds, hit rates and repeatability are not used as evidence. Gates G1–G6 are not mine.
No total computed.

- Phases the trip performs, card budgets (mid / high): collect (one reverse capture) 10 / 6 s; drive (run to flower) 7 / 5 s;
  align (drive into backstop) 6 / 3 s; score (open panel, back off) 10 / 6 s. Return: not performed.
  Sum: **33 s ≤ 38 s (mid); 20 s ≤ 23 s (high).** Timing clause: **PASS**. The AUTO drop is not in the TELEOP phases.
- Anchor 5: (a) timing, PASS. (b) a miss recoverable without stopping the match: **NO** (one element, no retry, silent miss).
  (c) no hand-eye skill beyond driving to a spot: **not shown** (the spot is now a physical backstop, which is driving to a spot
  on paper, but the seat's repeatability is the designer's untested claim, so I do not credit it). → not 5.
- Anchor 3: (a) mid bounds, PASS. (b) a rookie can run it after one demonstration: **not shown.** The capture and the
  drive-to-contact look demonstrable; the registration push is untested and its legality is open. → not 3.
- Anchor 0: the scoring action is one attempt per match, the card's "one-shot" wording. It is no longer driven by aim-by-eye,
  which is why I do not go back to 0 or 1.
- Interpolation: above 0 (the capture is one reverse, the push is contact, and a demonstrated push would pass (c) on paper);
  below 3 (the push is untested and rule-open). **C4 = 2.5**, up from 2.
  If the coach reads registration as forcing, the placement returns to aim-by-eye and C4 goes back to 2 or lower. If a rig
  test passes and the coach clears it, C4 goes to 3.

---

**C4: 2.5 / 5**
**Verdict: fix.** Keep the contact-set aim and the flat floor. Fix before stage 4 commits: rule the registration question, rig-test
the seat, and sort the route past D and the PLACE sag.
**What dies first:** the registration push: the head seats untested, a yawed seat drops the one NECTAR on the ring, and the rule
question on pushing into the flower is still open.
**What I'd steal from this:** let the scoring target's own backstop set the aim; a physical stop replaces aim by eye, and the
driver can see the contact before the release.
