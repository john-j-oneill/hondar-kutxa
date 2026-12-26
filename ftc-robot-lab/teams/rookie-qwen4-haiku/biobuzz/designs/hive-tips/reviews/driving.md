# Driving review — hive-tips (stage 3 K1 recheck, drive-coach)

Read: this concept's `concept.md` (including "Changes after review"), `layout.md`, `layout.json`, `flight.json`;
`games/biobuzz` `field.md` and `gaps.md`; fact ids in `facts/`; team `brief.jsonl`, `parts.csv`, `coach_notes.md`;
scorecard §3 C4. The earlier review in this folder was read for the status check below only.
These are opinions. Numbers come from those files. The designer's own timing, accuracy and hit-rate claims are
labelled as his and kept out of the scorecard counts.

## Earlier problems: status

1. **Feed chain is blind (was: five serial steps, no feedback). Partly fixed.** The driver station now shows
   RPM-at-setpoint and gate state, so "the gate fired and nothing came out" can be told apart from "the gate
   held". The triage ladder and the side clear door were added. Still open: nothing shows a ball hung in the chute
   or at the mouth, and the layout draws the door as a plate without showing how it opens.
2. **Post-TIP re-park (was: a blind cross-field move under contact). Partly fixed.** The route is drawn, and a
   `spot_B` pose exists. The spot is still found by eye, under contact. The route now has a clearance problem
   (objection 2).
3. **Pair drop (was: two balls at once bridge the path). Partly fixed.** The test is in unproven #7. The trigger
   is "more than one pair-jam in 5 trials", which accepts up to 2 jams in 5 (40%) before a separator. Five trials
   cannot tell a 20% rate from a 40% one. I would use 1 in 5, or run 20 trials.
4. **Collision repair (was: invisible misalignment in the printed stack). Partly fixed.** Datum lines, one fastener
   type and the side door were added. Joints are still not in CAD, so repair time is still a hunch. The top sign now
   stands on a 13.4 in, 0.6 in printed post. That is a hunch: it is the first part a bump or a lean will break.
5. **S2 jam sweep (was: cut it, it shares the 5 V rail with the gate). Not fixed.** S2 is kept, demoted behind the
   door. It is still REV-41-3334 on the hub's 5 V rail (robot-91), the same rail as S1.

## Objections (worst first)

**1. A ball hung between the FLOWER mouth and the gate is still the first thing a rookie cannot see. — confident**
One landing ball needs five things in a row: the robot parked in its window (by eye), the launcher at setpoint,
the gate passing exactly one ball, that ball seating on the flywheel, and the throw crossing the opening. The new
display tells the driver whether the gate fired and whether the wheel was at speed. It does not tell him whether a
ball is hung in the chute. From the drive station, a FIRE with a hung ball looks the same as a FIRE with a ball
that left the gate and then stuck. The rookie then runs reverse, the side door, S2 and another FIRE in whatever
order, and a second FIRE into a bridged gate makes it worse. Feed is inhibited while armed, so a full magazine
with a jam is a silent robot.
*Test it (under an hour):* on a bench with the chute and magazine, load 20 am-5851 balls in the real sequence.
Hang every 4th one at the chute mouth. Have a rookie clear each hang using only the display and the door. Time it,
and count how many clear without touching the magazine.

**2. The post-TIP corridor clears the hive frame by about 1.5 in, and nothing checks the drive between poses. — confident on the margin; test it on the clearance**
After each TIP the robot re-parks on the other wall through the X≈−35 corridor. Parked, the robot is 17.6 in wide
along X and 17.0 in long along Y (layout.md). At X≈−35 its side sits near X≈−26.2, and the frame edge is at −24.7
(field.md, computed). That is 1.5 in at nominal, inside the ±1 in tolerance on both (field-01/02). Under the frame
(gaps #10) is not known. `layout.py` checks six poses, not the sweep between them, so the two 180° pivots, the
36.75 in leg and the corridor are never checked for swept clearance. What you would see: a bump on the frame
mid-route, a robot that arrives at spot B crooked, and a driver re-aiming at a spot that is no longer where it was.
*Test it (under an hour):* tape the 17.6 × 17.0 in footprint on the field tile. Set a straight edge at the real frame
edge height if it can be measured at T405, or at the frame edge as drawn. Drive the corridor three times at rookie
speed and count touches.

**3. The turns cost time that the card's counts leave out, and the designer's own numbers make it worse. — hunch**
Each collect-and-launch trip now has two 180° pivots. The designer puts them at 2.6 s per trip (assumed, ×2 for
rookie steering). The card's counts use the shared bounds only, so the scorecard counts below do not move. On the
designer's own figure, a mid-case trip is 38 + 2.6 = 40.6 s. A later TIP at mid case needs three trips, which is
121.8 s against 120 s. The designer's flight table gives hit rates of 0.59 at mid error and drag for tail-to-wall
(`concept.md`, Geometry checks). If that holds, a trip lands about 2.4 balls, and the first TIP's 8 balls needs about
3.4 trips, not 2. That rate is the designer's assumption, so it stays out of the counts.
*Test it (under an hour):* time ten 180° pivots on the real tile with 4 balls loaded and a 37 in leg. Then launch 20
balls from the set spot into a mock CELL at the true opening size and count landings.

**4. The main switch moved to the rear panel, which is the face that touches the audience wall at park. — hunch**
The K2 round moved the switch to the rear panel to meet robot-126 (accessible, away from pinch points). The rear is
the tail, and the tail touches the audience wall at park. The layout puts the switch at Z 3.2–4.4 in. The wall is
assumed to be 4 in tall (gaps #12). So at park the switch sits at the wall's height, and the team's only way to
cut power is around the wall. What you would see: the Control Hub dark or hung on the drive station and no way to
cycle power at the wall. The trade is fine off the field, and the risk is mostly in a mid-match reset.
*Test it (under 15 minutes):* with a 4 in mock wall at the tail, try to reach and flip the switch with a bare hand
and a 2 in screwdriver.

**5. The jam sweep shares an unverified 5 V rail with the gate that must not fail. — hunch**
S2 is still on the hub's 5 V rail (robot-91) with no datasheet in the workspace (inventory_check unknown 1). An arm
stalling under two balls is a brownout candidate that takes S1, the gate, down with it. The concept's own fallback
is "delete S2", and an arm-plus-balls wedge is itself an invisible jam. My opinion is unchanged: cut S2, and spend
its servo slot on the clear door.
*Test it (under an hour):* on the bench, run S1 and S2 together on the hub rail with S2 stalled on two balls, and
watch S1 for a dropout or a reset.

## C4 scorecard counts (separate from the opinions above)

Per scorecard §3 C4 and §5 rules 1–2: the card's tables are used exactly as written. The designer's speed,
turn-time and accuracy claims never enter. The K2 and layout rounds leave these counts unchanged.

**Phase bounds (card, verbatim).** Mid case: collect 10 s + drive 7 s + align 6 s + score 10 s + return 5 s =
**38 s per trip**. High case: 6 + 5 + 3 + 6 + 3 = **23 s per trip**.

**Cycle arithmetic.** TELEOP budget (card): 120 s.
- 120 ÷ 38 = 3.16 → **3 trips fit at mid-case bounds**; 120 ÷ 23 = 5.2 → **5 trips fit at high-case bounds**.
- Loads per TIP, from the gaps.md shared ranges verbatim (first TIP: 4–15 POLLEN over the 3 staged NECTAR; later
  TIPs: 7–21 from empty) against the shared hold of 4 (match-51) and pre-load of 4 (field-78, match-39): mid
  first TIP = 8 balls → 2 fire cycles (pre-load + one collect); later TIP mid = 12 → 3 cycles. Low ends: 15 → 4
  cycles; 21 → 6 cycles.
- Comparison: 2–3 cycles (mid) ≤ 3 trips at mid bounds, so the action repeats inside the mid-case bounds **on the
  card's figures**. The low ends (4–6 cycles) exceed what fits even at high case (max 5). Noted for the model run,
  not counted here.

**Anchor clauses.**
- 3(a) "repeats inside the mid-case bounds": met on the card's figures. Strained in two places: the collect phase
  runs four balls one at a time through an untested chute (gaps #5/#6), and the post-TIP re-park is a cross-field
  move to a new wall (gaps #2), not the 5 s return budget.
- 3(b) "a rookie driver can run it after one demonstration": met for the fire half (one button, software-gated).
  Half met for recovery: the display and triage order help, but the chute hang is still blind (objection 1).
- Anchor 5: not met. High-case bounds rest on an untested collect phase, and a feed hang has no guarantee.
  "No phase needs hand-eye skill beyond driving to a spot" is met (align = park to a wall by eye).

**C4 = 3.0 / 5.** Unchanged from the first review. The new display, triage order and side door make recovery more
legible, which would move a kinder reader to 3.5. The blind chute hang and the unverified door keep clause 3(b)
at half, so I hold 3.0.

---

**C4 score:** 3.0 / 5
**Verdict:** fix
**What dies first:** the first blind hang in the feed chain, a ball stuck between the FLOWER mouth and the gate that
the driver cannot see and can only guess at clearing, with the match's points riding on it.
**What I'd steal from this:** the rule made physical, a printed cap that makes the ≤4 hold geometry instead of
driver discipline, so match-51 stops being something a rookie has to think about.
