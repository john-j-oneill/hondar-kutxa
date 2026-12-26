# Driving review — hive-tips (stage 3 K1 recheck 2, drive-coach)

Read: this concept's `concept.md` (including "Changes after review" and the Path and unproven lists), `layout.md`,
`layout.json`, `flight.json`; `games/biobuzz` `field.md` and `gaps.md`; fact ids in `facts/`; team `brief.jsonl`,
`parts.csv`, `coach_notes.md`; scorecard §3 C4. The earlier review in this folder was read for the status check only.
These are opinions. Numbers come from those files. The designer's own timing, accuracy and hit-rate claims are
labelled as his and kept out of the scorecard counts.

## Earlier problems: status

1. **Feed chain blind. Not fixed.** The chute is now a 55° chain lift with flights. The display shows RPM-at-setpoint
   and gate state, but not the lift. A ball or flight held on the lift or ramp is invisible (concept: "no sensor").
2. **Post-TIP re-park. Not fixed.** Same route and the same by-eye spot. See objection 4.
3. **Pair drop. Fixed on paper.** Unproven #9 now says "use 1 in 5, or run 20 trials".
4. **Collision repair. Partly fixed.** The door is removable, with two fasteners, one type and datum lines. Joints
   are still not in CAD. The top sign still stands on a 13.4 in printed post (hunch: first part a bump breaks).
5. **S2 jam sweep. Fixed by removal, at a cost.** S2 is gone, so the shared 5 V rail is gone too. But the sweep was
   the only in-match tool that reached a jam without the door off. Lift jams now need two fasteners removed.

**Also fixed on paper:** the switch is at Z 7.5 in, 3.5 in above the assumed 4 in wall (was at the wall's height).
The 4 in mock-wall test (unproven #12) is still needed.

## Objections (worst first)

**1. The controlled count can go over 4, the driver cannot see it, and the intake keeps feeding a full magazine. — confident**
The column holds 4 by length, but the lift holds up to 3 more on its flights and 1 on the ramp while the intake runs.
Software has no count, so with the magazine full the driver can keep pressing intake and the robot takes in more.
Match-51 (G407): a momentary 5 quickly reversed is likely not strategic, but repeated control of 5 or more is likely
strategic (match-53), with a major foul and yellow card. From the drive station you see nothing: the gate is
closed, the FIRE light works, and the robot looks normal while it is holding 6 balls. A rookie does not know the
count matters, so the foul comes from the normal grip-pull routine, not from a deliberate act. The change from the
earlier design is that feed is no longer the thing that limits the count.
*Test it (under an hour):* fill the magazine with am-5851 balls, keep the intake on for 30 s, count how many balls
the robot holds at the end. Then ask the Q&A whether "controlled" covers balls on a lift flight.

**2. A stall on the lift is blind, the shared motor stops the pickup too, and the fix is two fasteners. — confident**
The lift and the grip wheel share one intake motor (10T to 15T chain). A flight that jams on the lift stalls the grip
wheel as well. The driver sees the grip stop, not the lift, and the display does not show the lift. The triage order
is now: stop firing, reverse, remove the side door, hand-clear with the door off. "Remove" means two fasteners in a
match, with a 17 in robot on a field wall. The earlier reach-through is gone. What you would see: the robot stops
picking up, the driver presses reverse, the grip runs backwards, and nothing changes on the lift.
*Test it (under an hour):* on the bench, jam a flight on purpose at s = 6 in and time how long a rookie takes to
remove the door and clear it with a driver's hand. Accept only under 60 s.

**3. The FLOWER entry: the worst-case mouth cannot pass a 2.8 in ball, and the lift's wrap may catch the middle ring. — hunch**
The retrieval opening is 3.55 in nominal and 2.55 in worst case (field-01). A 2.8 in ball does not pass a 2.55 mouth
(mechanism 6, unproven #2). The lift's bottom wrap reaches Z 4.2 in at X 6.9 (computed), above the nominal 3.55 in
cubby top. If the robot drives in and the wrap meets the middle ring, the robot can stick in the FLOWER. Match-72
allows driving in and touching contents, but shaking the FLOWER is likely strategic (match-73). The escape is
reverse, and the driver does not see which part is caught. The concept's answer is to measure the real FLOWER at T405.
That is right, and it is still unanswered.
*Test it (under an hour):* print a mock FLOWER from the field sizes (middle ring at its nominal height, opening
at 2.55 in). Make 20 nose-in approaches and count wraps that catch and how many need reverse to free.

**4. The post-TIP corridor clears the hive frame by about 1.5 in, and the two turns cost time the card does not count. — confident on the margin; hunch on the time**
Unchanged. After each TIP the robot re-parks on the other wall through the X≈−35 corridor. The robot is 17.6 in
wide along X, so its side sits near X≈−26.2, against the frame edge at −24.7 (computed). That is 1.5 in at nominal,
inside the ±1 in tolerance on both (field-01/02). The layout checks six poses, not the sweep between them.
The designer puts the two 180° turns at 2.6 s per trip (assumed ×2). The card's counts use the shared bounds only,
so the counts below do not move. On the designer's figure, a mid trip is 40.6 s, not 38 s.
*Test it (under an hour):* tape the 17.6 × 17.0 in footprint on the tile and drive the corridor three times, counting
touches. Then time ten 180° turns with 4 balls loaded and a 37 in leg.

**5. The roll-over from the grip wheel onto the first flight is untested, and an off-centre ball leaves the robot with nothing to catch it. — test it**
Hand-over 2 is the first point where the robot must move a ball from one part to another: a 1-in wheel rolls a
2.95 in ball over its top onto a flight at 55° with about 1.5 in of climb (unproven #1). An off-centre ball, or a
ball that arrives just after a flight passes, rolls back off the grip wheel and out of the mouth. The layout does
not model the roll-over. From the drive station: a ball that does not start up the lift and a grip that keeps
running look the same as a ball on the lift.
*Test it (under an hour):* from a mock FLOWER, pull 20 POLLEN and count how many reach the first flight. Include
10 pulled off-centre.

## C4 scorecard counts (separate from the opinions above)

Per scorecard §3 C4 and §5 rules 1–2: tables used exactly as written. The designer's speed, turn-time, accuracy and
hit-rate claims never enter. The lift's extra held balls are not counted either: they are a rules risk (objection 1),
not a phase.

**Phase bounds (card, verbatim).** Mid case: collect 10 s + drive 7 s + align 6 s + score 10 s + return 5 s =
**38 s per trip**. High case: 6 + 5 + 3 + 6 + 3 = **23 s per trip**.

**Cycle arithmetic.** TELEOP budget (card): 120 s.
- 120 ÷ 38 = 3.16 → **3 trips fit at mid-case bounds**; 120 ÷ 23 = 5.2 → **5 trips fit at high-case bounds**.
- Loads per TIP, from the gaps.md shared ranges verbatim (first TIP: 4–15 POLLEN over the 3 staged NECTAR; later
  TIPs: 7–21 from empty) against the shared hold of 4 (match-51) and pre-load of 4 (field-78, match-39): mid
  first TIP = 8 balls → 2 fire cycles (pre-load + one collect); later TIP mid = 12 → 3 cycles. Low ends: 15 → 4
  cycles; 21 → 6 cycles.
- Comparison: 2–3 cycles (mid) ≤ 3 trips at mid bounds, so the action repeats inside the mid-case bounds **on the
  card's figures**. The low ends (4–6 cycles) exceed what fits even at high case (max 5). Noted for the model run.

**Anchor clauses.**
- 3(a) "repeats inside the mid-case bounds": met on the card's figures, strained by the untested roll-over (objection
  5) and the cross-field re-park (objection 4).
- 3(b) "a rookie driver can run it after one demonstration": the fire half is met (one button, software-gated). The
  recovery half is weaker than in the first review: the sweep is gone, the lift is blind, and the door takes two
  fasteners. Not met.
- Anchor 5: not met. High-case bounds rest on an untested collect phase, and a feed stall has no guarantee.
  "No phase needs hand-eye skill beyond driving to a spot" is met (align = park to a wall by eye).

**C4 = 2.5 / 5.** Down from 3.0. The shared-bounds count still reads as 3(a) met, but the recovery half of 3(b)
has got worse: the one in-match tool that reached a jam is gone, and the replacement is blind and needs fasteners.
A kinder reader would give 3.0 for the simpler fire half; I hold 2.5.

---

**C4 score:** 2.5 / 5
**Verdict:** fix
**What dies first:** the first stalled flight on the lift, a ball or flight that stops the chain and the grip together,
which the driver cannot see and can clear only by removing two fasteners in a match.
**What I'd steal from this:** the positive drive on the lift, so a ball is never free on the lift between flights
and walls. The printed cap that makes the ≤4 hold physical is still the best idea in it, but it no longer limits
the count alone (objection 1).
