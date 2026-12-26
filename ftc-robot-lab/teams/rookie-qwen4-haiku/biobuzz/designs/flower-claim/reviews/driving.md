# driving review — flower-claim v2.3 (stage 3 kill round, team rookie, recheck after the layout round)

drive-coach. Read: `concept.md` (v2.3), `layout.md`, the earlier review in this folder (only to check its objections),
the game facts cited below, `brief.jsonl`, `scorecard.md` (C4 only). Not read: notes.md, other reviews, other concepts,
git history, memory, inventory. These are opinions; the labels say how much I would stake on each.

**In one breath:** hand-load 4 POLLEN; in AUTO drop one on the tiles and leave the wall; reverse onto two NECTARs the drive
team placed; run past the dropped ball; park by eye; open a flat trap and push the second NECTAR onto the first. One trip,
no retry, and it scores only if the flower's top-most NECTAR is ours.

**Better than before:** no tongue gate, nest or tilt-rock. Closed panels make a floor that holds balls without a sensor.
The 3.82 in aperture is narrower than two minimum POLLEN (5.30 in), so one-at-a-time is geometric. Hard stops carry the arm.

## Objections, worst first

**1. The one placement is a ±0.2 in target, aimed by eye behind the head, with no second try. — confident on the window
and the single try; hunch on the skill.**
The concept says the release must land within about ±0.2 in of the bore centre. The driver parks by eye at a stand-off of
3.0 in nominal (2 to 5 in range), with the head overhanging the bore. A miss drops the NECTAR on the ring or outside it.
Only the top-most NECTAR's alliance owns the flower (score-39), so a miss scores 0 for placement. The "fallback" is flat 2,
not a retry.
*When:* PLACE, last minute, every match. *From the station:* success shows only as balls appearing behind the head, or not
at all. A miss looks like "still aiming."
*Test it (under an hour):* tape a 4.0 in ring and backstop at the Figure 9-12 offsets to a board. A student who did not
design it drives a mock chassis at it from 10 in, ten approaches, one 3.6 in ball; log where each drop lands against the bore.

**2. The forward run passes the ball it left behind, with four elements already controlled. New in v2.3. — confident on
the geometry; hunch on the outcome.**
After the capture the robot controls B and C (rack) and N1 and N2 (lane): the 4-element cap [match-51]. The route to the
flower runs past the AUTO-dropped D with 0.7 to 1.6 in of spare on the chassis box, and the concept says the corners under
yaw were not sampled. A touch that herds D is control again [match-98], which is a fifth element: momentary is a verbal
warning, strategic a major foul [match-51].
*When:* every match, straight after the capture. *From the station:* a 0.8 in margin to a ball is judged by eye, and a
touch makes no sound or light.
*Test it (under an hour):* tape the route at layout scale, put a 2.8 in ball at D's spot, a non-designer drives it with four
weights on the carry, ten runs; count touches.

**3. Two steps happen where the driver has no clear rule backing. New in v2.3. — confident on the design; hunch on the bounce.**
(a) In AUTO, D falls 4.45 in onto the tiles, 0.51 in clear of the front face. A bounce toward the robot reopens control
(the concept's own unproven item 6). A ball that bounces under the chassis cannot be cleared from the station, only by
lifting the robot. (b) The staging offload has the driver hand-place preload A beside the robot; the concept itself says no
fact covers it. If it happens in AUTO, match-42 bars drive-team interaction with the robot from countdown to the end of AUTO,
except start, stop or safety (MAJOR FOUL if strategic). The earlier review praised "no AUTO dependency"; v2.3 adds one.
*When:* AUTO, every match. *From the station:* nothing shows under the chassis, and a bounce is not visible.
*Test it:* taped landing band at the DROP pose; ten drops of a worst-size ball from 4.45 in; record bounce distance and any
contact with the front face. Ask the coach to read match-42 against the offload before stage 4.

**4. A wedge in a sliding panel or the blade has no clearance mid-match, and the count is never seen. Partly new. —
hunch → test it.**
The twin panels slide in 0.1 in seams; the blade rides a 5.0 in rail for a 4.04 in push. A dented NECTAR or a worn seam can
wedge a panel or the blade, and the servo stalls with no slip. The only clearance the concept gives is power-off hand removal
[robot-41], which cannot happen mid-match. Nothing shows the count or order of the four controlled elements.
*When:* the carry, and the blade push. *From the station:* a servo that did not move, and no way to tell whether balls are
on the panel, under it, or still in the lane.
*Test it:* on the bench, 20 open-close-push cycles of trap and blade with worst-size balls, plus one dented ball placed on a
seam on purpose; log stalls and whether a re-command clears them.

**5. At PLACE the tall arm sits over the flower with 0.04 to 0.07 in margins, and nothing spare is bought. — hunch.**
The robot stands 28.08 in high at PLACE with the head overhanging the bore. The concept's own backstop margins are 0.04 to
0.07 in and it flags that the double-extreme backstop may touch the head. Contact during scoring is legal [match-72], but
damaging the arena is a verbal warning [match-49]. A bumped arm reads from the station as a sag or a jerk. The shoulder and
wrist brackets are not drawn, and the buy list has no spare gears or printed parts, so a cracked print is a reprint on the
one P2S.
*When:* PLACE, every match. *From the station:* a bumped arm looks like a servo that is slow to settle.
*Test it:* on a rig, mount the head at the PLACE pose beside a printed backstop; push the head into it with a hand-held
spring scale, increasing, and record which part moves first.

**Clever for its own sake?** The sequencing (trap open only at the drop pose and at PLACE, one blade stroke, a drop-pose
guard) is simple to state and will take the software team time to get right with rookies. Minor.

## Earlier objections (from the v1 review in this folder): status

| earlier objection | now |
|---|---|
| 1. Tongue-gate scoop opens the queue; nest seat speed | **Fixed by replacement.** No gate, nest or queue; the capture is a slow reverse onto a wedge. Its residue is objections 2 and 4. |
| 2. One capture and one park: one chance, silent zero, no recovery | **Still standing.** No recovery is planned, and the fallback is flat 2, not a second try. Objection 1. |
| 3. NECTAR into the Ø4.0 bore by eye; stand-off range; interference | **Still standing, and larger:** the head overhangs the bore with 0.04 to 0.07 in margins. The concept now states its own windows, which helps the coach, not the driver. Objections 1 and 5. |
| 4. Jam clearance is invisible; rock depth decides it | **Mostly gone.** No tilt-rock. A new jam, a wedge in the panel or blade, takes its place. Objection 4. |
| 5. Open top, unsensed at the cap, no spares | **Partly fixed.** Closed panels stop balls falling out. Count is still unseen and still at the cap, and there are still no spares. Objections 4 and 5. |

## C4 scorecard counts (kept separate from the opinions above)

Instrument: scorecard.md §3 C4 anchors, against the card's rookie-calibrated phase bounds, as written. Per §5 rule 1 and
the stage 2 rule, the designer's own times, speeds and hit rates are not used as evidence. Gates G1–G6 are not mine to score.
No total computed.

- Phases the trip performs, at the card's budgets (mid / high): collect (reverse capture) 10 / 6 s; drive (run to flower)
  7 / 5 s; align (park) 6 / 3 s; score (open, push) 10 / 6 s. Return: not performed (one trip, ends STOW).
  Sum: **33 s ≤ 38 s (mid); 20 s ≤ 23 s (high).** The AUTO drop and staging are not in the TELEOP phases and are not charged;
  the offload's timing is unknown (objection 3). Timing clause: **PASS**.
- Anchor 5: (a) timing, PASS. (b) a miss recoverable without stopping the match: **NO** (objection 1, no retry, score-39).
  (c) no hand-eye skill beyond driving to a spot: **NO** (objection 1, ±0.2 in release aimed by eye). → not 5.
- Anchor 3: (a) mid bounds, PASS. (b) a rookie can run it after one demonstration: **NO for the placement** (objection 1).
  The capture and carry alone would pass as driving; the placement does not. → not 3.
- Anchor 0: the concept has one attempt per match, which is the card's "one-shot" wording. A reader who takes that as the
  whole action could put C4 at 1. I do not: the capture and carry are repeatable driving, and the concept has no other route
  to rate against 0.
- Interpolation: above 0 (capture and carry are feasible); below 3 (the placement fails clause b). **C4 = 2.** Unchanged from
  the v1 review: the capture got simpler, and the route and the placement carry more than before.

---

**C4: 2 / 5**
**Verdict: fix.** Keep the closed-panel floor and the geometric one-at-a-time. Fix the placement (test or change it) and the
route past D before stage 4 commits to the arm.
**What dies first:** the one placement: a ±0.2 in release aimed by eye behind the head, with no second try, so on match day it
probably lands on the ring more often than in it.
**What I'd steal from this:** a flat floor of closed panels over a 3.82 in aperture that is narrower than two minimum POLLEN;
the balls are held and metered by geometry, with no sensor and no timing.
