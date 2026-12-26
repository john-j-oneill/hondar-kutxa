# Driving review — hive-tips (stage 3 K1, drive-coach)

Read: this concept's `concept.md` / `concept.json`, `games/biobuzz` `field.md` + `gaps.md` (+ fact ids
verified in `facts/`), team `brief.jsonl`, `coach_notes.md`, `inventory_check.md`, scorecard §3 C4.
These are opinions. Numbers come from those files; the designer's own computed tolerances are labelled
as such and kept out of the scoring counts at the bottom.

Credit first, because it matters: every step of the piece path names its jam and a clearing path that
needs no hands on the robot (match-73 respected); the ≤4 hold (match-51) is enforced by a printed cap,
not driver discipline; FIRE is one button with software gating RPM before the gate opens — which also
makes the shot fairly immune to battery sag; the risk list is honest and each item carries a test.
That is the right instinct for rookie hands. Now the problems, worst first.

## Objections

**1. The feed chain is five serial things inside a 17-in box the driver cannot see into, and jam
triage is a guessing game. — confident**
One landing ball needs, in order: parked in window (by eye), launcher at setpoint (software), S1
dropping exactly one ball (not zero, not two), the ball seating on the flywheel, the throw crossing
the opening. Items 3 and 5 rest on hardware behaviour nobody has tested (the concept's own risks 2 and
4; gaps #5: balls vary ±0.15 in and are not perfectly round; gaps #6: how a ball leaves the FLOWER at
all is unknown). When one hangs — mouth, chute, or gate — the driver's only tools are intake reverse,
S2 sweep and another fire pulse, with no feedback saying which failure occurred. From the drive
station you see: press FIRE, nothing comes out. A rookie presses all three in sequence; a sweep into a
full column or a pulse into a bridged gate makes it worse. It compounds: feed is inhibited while a
fire is armed, so a greedy driver with a full magazine gets a silent, unresponsive robot and no
explanation. My prediction for this team's three weeks: chasing hangs in the scoop→chute→magazine-top
friction path. Fix direction (opinion): reach-through clear doors and a painted datum on the stack, so
"where is the ball" has an answer without lifting the robot.

**2. After every TIP the launch spot moves to the opposite side of the field, blind, under contact —
and the concept staffs it with one sentence. — confident**
The up CELL swaps sides at every TIP (gaps #2; the concept's own step 6 commits to re-parking on the
other side). That is a ~9 ft crossing wall-to-wall (walls at Y = ±72, field-03/04), around or under a
hive whose frame-base clearance is unverified (gaps #10: don't assume you can cross it), through
post-TIP ball scatter nobody can predict (gaps #2), while an opponent may lean on the robot — nothing
protects a robot lining up a shot and blocking is ordinary play (gaps #4). Then the driver must find
the tail-to-wall spot by eye and re-aim. On paper, 2 in off or 5° off sits inside the designer's
computed aim budget (±14° lateral; ~1% speed shift per 3 in of distance — designer numbers from a
point-mass model, unproven per their own risk 2 and gaps #8), and from the drive station a miss looks
like a ball landing beside the hive: re-aim and go. The unstaffed case is the rookie who does not find
the spot after the TIP celebration, or gets shoved off it mid-volley. This is the highest-stakes ten
seconds of the match and it has the least design behind it.

**3. Two pieces arriving at once bridge the one-ball path — and the FLOWER may deliver them that way.
— test it**
The scoop is one grip wheel and one ramp: a single-ball machine. gaps #6 does not say whether the next
POLLEN drops by itself or can jam; if two come at once, or one arrives off-centre in a compliant
funnel whose width is still unknown (gaps #6), they bridge at the mouth or hang in the chute — exactly
where there is no sightline and no button that reliably clears. **Test (<1 h, bench):** with am-5851 /
am-5852 balls, run 20 cycles dropping pairs and off-centre singles at the real funnel and chute angles;
count hangs and which of the three recovery buttons clears each. If pairs jam more than ~1 in 5, the
mouth needs a separator, not a sweep.

**4. A collision lands on exactly the printed parts whose misalignment is invisible and match-ending.
— hunch**
The tall stack — chute, magazine walls, cap, hood — is all printed, split across bed-sized sections,
and none of it is visible from the drive station. A cracked chute stops feed entirely; a bumped hood
walks the fixed 68° throw off with no feedback (shots land short or wide and the driver re-aims at a
spot that was never wrong); a shifted column misaligns the gate. A cracked or lost cap also puts the
physical ≤4 hold back at the mercy of the driver — match-51 is a verbal warning escalating to major
foul and yellow card if strategic, so it is a foul risk, not an instant DQ. Joints are not in CAD yet,
so repair time is a hunch until stage 4. What I would require: every feed-stack joint reachable with
one fastener type and a datum line, so a five-minute between-match fix has something to check against.

**5. S2 the jam sweep is cleverness for its own sake — sharing an unverified power rail with the part
that must not fail. — hunch**
The sweep exists to clear jams the driver cannot see, on a servo (REV-41-3334) with no datasheet in the
workspace, running from the hub's 5 V rail (robot-91; inventory_check unknown 1) — the same rail that
feeds S1, the essential gate. An arm stalling under ball load is a brownout candidate that takes the
gate down with it, and an arm-plus-two-balls wedge is itself an invisible jam. The concept's own
fallback (delete S2, clear by hand) is honest, but "by hand" means touching the robot, which stops the
match. My verdict (opinion): cut S2 and spend its servo slot and print on a reach-through clear door.

Standing questions, answered: jams — mapped per step but blind to clear (1, 3); 2 in / 5° off — inside
the designer's unproven budget, recoverable by re-aim if still parked right (2); two pieces at once —
objection 3; collision repair — objection 4; things that must work in a row per landing ball — five
(objection 1); three weeks of fixing — the feed chain; clever for its own sake — S2 only.

## C4 scorecard counts (separate from the opinions above)

Per scorecard §3 C4 and §5 rules 1–2: tables used exactly as written; the designer's own speed or
accuracy claims never enter. Structural facts cited to files only.

**Phase bounds (card, verbatim).** Mid case: collect 10 s + drive 7 s + align 6 s + score 10 s +
return 5 s = **38 s per trip**. High case: 6 + 5 + 3 + 6 + 3 = **23 s per trip**.

**Cycle arithmetic.** TELEOP budget (card): 120 s.
- 120 ÷ 38 = 3.16 → **3 trips fit at mid-case bounds**; 120 ÷ 23 = 5.2 → **5 trips fit at high-case
  bounds**.
- Loads needed per TIP, from the gaps.md shared ranges verbatim (first TIP: 4–15 POLLEN over the 3
  staged NECTAR; later TIPs: 7–21 from empty) against the shared hold of 4 (match-51) and pre-load of
  4 (field-78, match-39): mid case first TIP = 8 balls → 2 fire cycles (pre-load + one collect); later
  TIP mid = 12 → 3 cycles. Low ends: 15 → 4 cycles; 21 → 6 cycles.
- Comparison: 2–3 cycles (mid) ≤ 3 trips at mid bounds → the action repeats inside the mid-case cycle
  bounds **on paper**. The low ends of gaps #1 (4–6 cycles) exceed what fits even at high case
  (max 5); noted only — that arithmetic belongs to C1/C2's model run, not to this card item.

**Anchor clauses.**
- Anchor 3(a) "repeats inside the mid-case bounds": met on paper; strained in two places — the
  collect phase runs four balls one-at-a-time through an untested single-wheel chute (gaps #5/#6), and
  this concept's post-TIP "return" is a cross-field move to a new wall (gaps #2), a different animal
  from the 5 s return budget.
- Anchor 3(b) "a rookie driver can run it after one demonstration": met for the fire half (one button,
  software-gated); not met for the recovery half — jam triage is blind and the re-park route is chosen
  blind under contact (objections 1–2).
- Anchor 5 clauses: high-case bounds unproven (collect phase rests on untested behaviour); "a miss is
  recoverable without stopping the match" — a missed shot yes (cycle again, gaps #8), a feed hang no
  guarantee (blind triage; an S1/S2 rail problem on the unverified 5 V stops scoring and needs hands);
  "no phase needs hand-eye skill beyond driving to a spot" — met (align = park to a wall by eye).

**C4 = 3.0 / 5.** Home is anchor 3: a repeatable action inside the mid-case bounds on paper, with the
one-demonstration clause only half met. A harsher reader lands 2.5 on clause 3(b); a kinder one 3.5 on
the simplicity of the fire half — within the card's one-point agreement band. No total computed.

---

**C4 score:** 3.0 / 5
**Verdict:** fix
**What dies first:** the first blind hang in the feed chain — a ball stuck between the FLOWER mouth and
the gate that the driver cannot see and can only guess at clearing, with the match's points riding on it.
**What I'd steal from this:** the rule made physical — a printed cap that makes the ≤4 hold geometry
instead of driver discipline, so match-51 stops being something a rookie has to think about.
