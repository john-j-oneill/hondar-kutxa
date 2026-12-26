# driving review — flower-claim v2.5 (stage 3 kill round, team rookie, recheck after the registration and stops round)

drive-coach. Read: `concept.md` (v2.5, including "Changes after review (v2.4 → v2.5)" and "What's unproven"), `layout.md`
(v2.5, including its changes and its hard-stop section), the earlier driving review in this folder (only to check its
objections), the game facts cited below, `brief.jsonl`, `scorecard.md` (C4 only). Not read: notes.md, other reviews, other
concepts, git history, memory, inventory. These are opinions; the labels say how much I would stake on each.

**In one breath:** the driver places one NECTAR on the LOADING ZONE tile; the robot reverses onto it and seats it against a
2.1 in wall; it runs past the dropped POLLEN; it drives its head forward until the fins and prongs stop on one FLOWER's
backstop; after the last 60 s the panel opens and the NECTAR drops through. One element, one trip, no retry.

**Better than the last round:** the rules question is answered on paper. Match-65 allows a concave shape that wraps a
FLOWER for alignment, and the fins and prongs are that shape. The ball is held sideways by lane rails (±0.15 in). Shoulder
and elbow now have a stop each at their scoring ends.

## Objections, worst first

**1. The seat is the one hand-eye step left, and it has 0.10 in of prong clearance and no lead-in chamfer. — confident on
the layout; hunch on the rookie.**
The prongs stand 0.10 in outside the backstop's ends, and the concept says the 45° lead-in chamfer that would widen the
capture "is not in the layout". The designer's own seat rates depend on that chamfer, and they are untested, so I do not
score them. What the driver faces: from 12 in out, the head must come in square enough to slide between the backstop's
ends, and the success is not visible until the head stops. A seat off to one side lands the NECTAR on the ring, and the
match scores 0 for the placement. Match-57 adds a timing question: the driver must hold the seat until the last 60 s, and
the concept asks the coach whether a seat before then counts as an attempt to enter.
*When:* every match, at the seat and during the hold. *From the station:* a head against a flower wall is visible; whether
the head is square to the mouth is not, and the hold looks like "still aiming."
*Test it (under an hour):* print a plate with a Ø4.0 ring and backstop face, and the prongs as drawn. A non-designer pushes
the head in from 12 in at sideways errors 0, ±0.1, ±0.25 in; ten pushes each; count clean seats. Then ask the coach about
match-57 and the hold before the chamfer is drawn.

**2. The route past D, at the cap of four elements, is unchanged. The AUTO bounce is unchanged. — confident on the
geometry; hunch on the outcome.**
After the capture the controlled elements are A, B, C and N1: four, at the cap [match-51]. The chassis corner is 0.8 in from
D at (−56, 6) and the yaw sweep is not sampled. A touch that herds D is a fifth element [match-98]: a verbal warning if
momentary, a major foul if strategic [match-51]. D's staging drop is a robot act in AUTO, 4.45 in onto the tiles and 0.51 in
clear of the front face. A bounce toward the robot reopens control, and a ball under the chassis cannot be cleared from the
station.
*When:* every match, after the capture and in AUTO. *From the station:* 0.8 in judged by eye; a touch makes no sound or light;
a ball under the chassis is not visible.
*Test it:* tape the route at layout scale, a 2.8 in ball at D's spot, ten runs with four weights on the carry; count touches.
Then ten drops of a worst-size ball from 4.45 in onto a taped band; record bounce distance and any contact with the front face.

**3. Nothing holds the shoulder at PLACE, and a power cut at STOW lets the arm fall to the SCOOP stop. New detail, same
risk. — hunch → test it.**
The elbow tab now stops the elbow at PLACE. The shoulder has no stop at PLACE, so there it is held by the motor under
current. The concept sizes that hold at 8.28 N·m at SCOOP (share 0.65), but it does not show the PLACE hold or the power-off
hold. STOW is held by the motors in an OpMode; a power cut lets the arm fall to the SCOOP stop, which is outside the start box.
*When:* PLACE, a low battery, or a power cut at any point. *From the station:* an arm that drops reads as a missed release; a
trap that twitches reads as a lost ball.
*Test it:* hang weights at PLACE and at STOW with power off, watch for drift. Then run the push and release on a battery near
10 % charge and log arm and trap motion. Also a power cut at STOW on the bench with the SCOOP stop fitted.

**4. At SCOOP the elbow has no mechanical limit: software alone keeps the forearm inside the 24 in envelope, and it can
swing outside the rear. New. — hunch → test it.**
The concept says 0.5° of elbow over-travel at SCOOP breaks the 24 in limit, and that no robot-mounted stop reaches the
forearm's over-travel. So the only limit is in code that a rookie writes. A driver who commands the arm into SCOOP past its
envelope cannot see the forearm outside the rear, and the field around the robot is where the tiles and the balls are.
*When:* every SCOOP, and any manual arm jog. *From the station:* the forearm is behind the chassis, out of the driver's view
from the front, and the balls and LOADING ZONE tape are where it can hit.
*Test it:* jog the elbow from SCOOP in software to its limit on the bench, with a printed forearm and a marker at the 24 in
line; log where the forearm stops, and check that the code's limit holds with the power on and off.

**5. The elbow's load goes up, the tab takes an impact at each PLACE, the acetal pairs still fail the designer's own sum at
stall, and nothing spare is bought. — hunch.**
Elbow need is 5.06 N·m of 6.4 (share 0.79, up from 0.70). Each PLACE now meets the tab, so the gear pair takes an impact each
match. The concept's own sum has the 15 mm acetal 30T pairs failing 2 to 4 times at stall, and the vendor gives no strength.
The buy list has no spare gears; the fix between matches is a new gear.
*When:* every PLACE; any stall. *From the station:* a slow or sagging arm, or a clunk at PLACE that the driver cannot tell
from a drive problem.
*Test it:* the concept's own tests: one acetal pinion on the bench, 10 s stall against a stop, then inspect; and a tab impact
at PLACE speed, 20 times, then inspect.

**Clever for its own sake?** The guided seat (fins, prongs, rails) is the cleverest piece and the most fragile to build. It
is worth one bench rig before anything else is drawn. Minor.

## Last round's objections: status

| last round's objection | now |
|---|---|
| 1. The placement is a push into the backstop: untested, possibly against a rule, no fallback | **Partly fixed.** Match-65 covers the concave shape, and the fins and prongs make contact 0.00 in on paper. The seat is still untested and hand-eye. Objection 1. |
| 2. Route past D at the cap; AUTO bounce of D | **Not fixed.** Objection 2. |
| 3. No stop at PLACE; sag or dead battery drops the arm | **Partly fixed.** The elbow tab is new; the shoulder still has no PLACE stop; power-off holds are not shown. Objection 3. |
| 4. Acetal gears fail the designer's sum; no spares | **Not fixed, and worse at the elbow** (share 0.79 and a tab impact at each PLACE). Objection 5. |
| 5. Count at the cap unseen; panel seam wedge | **Not fixed.** The panel moved 0.09 in forward; the count is still unseen. Unproven item 9 stands. |

## C4 scorecard counts (kept separate from the opinions above)

Instrument: scorecard.md §3 C4 anchors, against the card's rookie-calibrated phase bounds, as written. Per §5 rule 1 and the
stage 2 rule, the designer's own times, speeds, seat rates, hit rates and repeatability are not used as evidence. Geometry
(clearances, stop positions, rule citations) is used. Gates G1–G6 are not mine. No total computed.

- Phases the trip performs, card budgets (mid / high): collect (one reverse capture) 10 / 6 s; drive (run to flower, seat)
  7 / 5 s; align (seat and hold) 6 / 3 s; score (open panel, back off) 10 / 6 s. Return: not performed.
  Sum: **33 s ≤ 38 s (mid); 20 s ≤ 23 s (high).** Timing clause: **PASS.** The wait for the last 60 s is not in the card's
  phases, so it is not charged; it is a timing question for the coach (match-57).
- Anchor 5: (a) timing, PASS. (b) a miss recoverable without stopping the match: **NO** (one element, no retry, silent miss).
  (c) no hand-eye skill beyond driving to a spot: **NO on evidence.** The seat is a drive into a guided mouth, which is driving
  to a spot on paper, but the 0.10 in prong clearance with no chamfer drawn leaves sideways aim beyond a rookie's eye, and the
  seat is untested. → not 5.
- Anchor 3: (a) mid bounds, PASS. (b) a rookie can run it after one demonstration: **not shown.** The capture and the drive in
  look demonstrable; the seat's sideways tolerance is 0.10 in by layout geometry, and that is the step a rookie has not yet
  been shown. → not 3.
- Anchor 0: the scoring action is one attempt per match, the card's "one-shot" wording. The guided seat keeps me above 0.
- Interpolation: above 0 (the capture is one reverse, the seat is a physical stop, the rule question is answered on paper);
  below 3 (the seat's sideways tolerance is tight and untested, and the arm's holds are not shown). **C4 = 2.5**, unchanged
  from v2.4. The placement gained, and the arm's safety moved onto software and motors, which offsets it.
  If a seat rig passes at ±0.25 in and the arm holds are shown, C4 goes to 3.

---

**C4: 2.5 / 5**
**Verdict: fix.** Keep the guided seat and the flat floor. Fix before stage 4: draw the lead-in chamfer and rig-test the seat;
put a mechanical limit on the elbow at SCOOP; show the holds at PLACE and STOW with power off; sort the route past D.
**What dies first:** the seat: a rookie drives the head into the mouth with 0.10 in of prong clearance and no chamfer drawn, a
seat off to one side drops the one NECTAR on the ring, and the seat is not visible until the head stops.
**What I'd steal from this:** let the scoring target's own backstop set the aim, with guides on the target and the ball, so
the contact is the aim and the driver can feel it before the release.
