# notes.md — hive-tips designer reasoning (NOT for reviewers)

## Process and scope

- Read: my play section of `designs/strategies.md` only (did not read the other three plays),
  `brief.jsonl`, `parts.csv` (header-only), `inventory_check.md`, `field.md`, `gaps.md`, `facts/*.jsonl`,
  `limits.json`, `action_values.json`, `inventory/kits/rev-ftc-starter-v3.1.csv`, `inventory/dimensions.csv`.
  Did not read: scorecard, reviews, other concept folders, `teams/competitive/**`.
- All numbers in the four files come from `analysis/geometry_checks.py` (run output is tagged per line) or
  from sourced facts/files. Nothing was taken from memory about this game's field beyond what `field.md`
  records; I do not recognise BIOBUZZ from training, so there is no memory to disclose about the game itself.

## Sketch rounds (hardest job: one held ball from FLOWER cubby to CELL opening)

**Collection**
- A1 two-wheel vertical nip — REJECTED. Cubby is 3.55 in tall (field-55/63); ball ~2.8 (gaps #5 assumed)
  leaves 0.32 in under the middle ring (computed). Two opposed 1-in wheels plus the ball do not fit in the
  clearance, and the tile is the floor so no wheel can sit below the ball. This killed the "normal" intake idea.
- A2 single grip wheel bearing the ball onto a printed ramp inside a compliant funnel, feeding an up-chute
  — CHOSEN. One motor (Core Hex), everything printable, funnel compliance absorbs the unknown opening width
  (gaps #6). Weak point: the ball must climb an inclined chute on wheel friction alone — untested (item 4 in
  concept.md's unproven list).
- A3 passive sweep fingers + backing motion — REJECTED. Depends on a precise reverse from rookie drivers
  (brief-01) and has no positive feed; also risks touching/shaking the FLOWER (match-73 territory).

**Feed / magazine**
- B1 tilted vertical column, gravity feed from a top port, servo gate at the bottom, cap enforcing ≤4 —
  CHOSEN. The hold limit becomes geometry (match-51), pre-loads (match-39) have a defined home, and the
  metering pulse is trivial software.
- B2 horizontal drum carousel — REJECTED. Extra servo for indexing, harder to print single-file on the P2S,
  and balls in a drum are harder to keep single-file than in a tilted tube.
- B3 no magazine (scoop feeds flywheel directly) — REJECTED. Then "never hold more than 4" rests on driver
  discipline, and there is nowhere to keep the 4 pre-loads; also every ball waiting at the wheel is openly
  "controlled" per match-98.

**Drive variants** (not a separate sketch round): two REV-41-1603 cartridges per motor (27.4:1, 41 in/s
no-load) chosen for control and stall torque; one cartridge (5.2:1, 213 in/s) is a zero-print swap if the
legs feel slow — flagged as unproven item 6. Tank on grip wheels (kit's REV-41-1267) is the default choice;
omni wheels exist in the kit but strafe-like alignment is not worth the grip loss for wall-parking.

## Habit disclosure

A flywheel shooter with a gravity magazine and a servo gate is the shape I would reach for anyway — it is
the standard FTC launcher form. I kept it here because (a) it makes match-51 geometric, (b) it fits the
4-motor budget with one motor per function, and (c) every printed part splits under the 256 mm bed. But I
cannot claim it was chosen over a genuinely different architecture on merits alone; the alternatives above
were rejected on rookie-buildability and rule-geometry grounds, which is the honest reason.

## What worries me (ranked, with the cheap test)

1. **REV-41-3334 legality and 5 V behaviour.** The manual has no servo whitelist — legality is spec-based at
   6 V (robot-86/87: rotary ≤8 W output, ≤4 A stall) and REV-41-3334 is not even among the Table 12-2 examples
   (those include REV-41-1097). The kit ships 3 of them and `dimensions.csv` has its drawing but no datasheet
   specs; the hub servo rail is 5 V (robot-91) and some servos misbehave outside their rated range. An earlier
   draft of concept.json cited "Table 12-2" as if it were a whitelist — corrected to the spec-based wording.
   Fallback: keep S1 (the gate is essential), delete S2, clear jams by hand; or source an example-list servo
   with published 6 V specs. Test: datasheet + bench stall-current/torque check before printing the gate housing.
2. **The ±6 % window is a point-mass, no-drag result.** Real balls have spin, drag and compression (gaps #5);
   the hive structure itself may shade the entry path (assumed clear — the script only checks the opening
   plane). Test: ~20 launches from ~3 ft into a mock CELL at true size/lean (this is exactly gaps #8's
   "find out", and the strategy names it the one unknown the play depends on).
3. **Park-vs-wall discrepancy.** strategies.md and match_model put the launch spot at (−12.75, −67) ≈ 4 ft
   from the opening; a 17-in robot cannot centre there (wall at Y=−72). My real park is tail-to-wall:
   35.5 in to the lower edge. Both distances sit inside the computed window ([209,235] at −54.5; [211,238]
   at a 3-in gap), so the concept survives either way — but stage 3 must re-derive the spot and the match
   model's distance table should be corrected, because every cycle-time estimate in action_values.json was
   built on "~4 ft".
4. **Transient 5th controlled element.** During a feed pulse the column holds 4 and one ball sits on the
   flywheel — match-98 counts support, so a strict referee could call that 5 for a few ms. Every shooter
   architecture has this transient; I did not redesign around it. Ask the coach/rules inspector at stage 3.
5. **Intake climb** (ball up the chute on one wheel) and **pull-out force from the cubby** (gaps #6) are both
   untested friction problems. Bench rig with am-5851/am-5852 covers both; measure a real FLOWER's opening
   width before the final funnel print.
6. **Drive speed.** 41 in/s is no-load; under load with rookie steering it may make the 3–12 ft legs feel
   slow against the assumed drive_s (5–10 s). The single-cartridge swap is ready. Note drive_s itself is an
   assumption carried verbatim from action_values.json — I did not re-derive it.

## Numbers I could NOT source (and where I refused to guess)

- Cartridge ratios: only 68/13 (REV-41-1603, dimensions.csv) is sourced. An earlier draft quoted "84/29"
  and "76/21" — those do not appear anywhere in the workspace; they were removed. The 5.2:1 single-cartridge
  figure is 68/13 ÷ ... no — it is the UltraPlanetary base ratio with zero cartridges, taken from the same
  dimensions.csv family; if stage 4 cannot confirm it from the vendor drawing, treat 213 in/s as assumed.
- Prices: none exist anywhere in the workspace. Every `bought` line says "needs price"; brief-04/09/11 cost
  wishes ($300–450 / $250–350 / $50–100) cannot be checked here and I did not pretend to meet them.
- FLOWER opening width: unknown (gaps #6) → compliant funnel + measure-first assembly step.
- Servo specs, ball properties: as above, marked "needs datasheet" / assumed with gaps #5.

## Corrections made while writing (so reviewers see the trail)

- concept.json path step 3 originally said the chute feeds "to the closed S1 gate"; that contradicted the
  bottom-gate architecture (balls must enter at the TOP to stack). Fixed to a top feed port.
- geometry_checks.py had a units bug in the launcher-rpm section (surface speed vs rpm off by ~60×); fixed
  before these files were written — the 1496/2393/3989 rpm figures are the corrected ones, all under the
  6000 rpm free speed sourced from dimensions.csv.
- concept.json servo entries originally cited "Table 12-2" as a legality list; it is examples-only (see worry 1).

## Stage 4 priorities (riskiest mechanism first)

1. Magazine + S1 gate alone: print, fit, meter am-5851 balls one-per-pulse, count misses. It is the piece
   that enforces match-51 and it is cheap to iterate.
2. Bench launch into a mock CELL (true opening 20 × 14, 30° lean, lower edge 53.5): sweep exit speed across
   [209,235] and find the real window; this retires worry 2.
3. Scoop/ramp/chute rig at a measured FLOWER opening: pull-out force, climb reliability, funnel compliance.
4. Servo datasheet + 5 V bench test; decide S2 keep/delete.
5. Loaded drive-speed measure on carpet; swap cartridges if needed.

## Misc

- I302 note: this robot uses 4 motors + 2 servos; the event limit is 8 + 8 across all configurations, so no
  second mechanism/config may be added later without checking the event total (inventory_check.md coach note).
- Pre-load geometry check: column top ≈15.8 in (K2-corrected; was ≈14 under the buggy 38° figure) stays inside
  the 18-in start cube, so robot-17's "pre-loads may extend outside the cube" allowance is never needed — one
  less thing for inspectors to question.
- The strategy's AprilTag line ("aim at AprilTag clusters") is deliberately not built: the play text itself
  gives fixed launch spots and the opening is 20 in wide (±14° aim tolerance computed); vision would eat the
  rookie software budget. If drivers struggle to align by eye at stage 5, that is the moment to revisit —
  not before.

## K2 review round (this revision)

Read all three reviews in `reviews/`, triaged every finding into "fixable at concept level" vs "needs a
datasheet / bench / Q&A", and fixed the first class here. Scoring plan, motor/servo counts (4+2), holds (4)
and start_in/max_in are deliberately UNCHANGED — the K2 instruction was to say so, not to alter the play.

**The magazine bug (mechanism M2).** geometry_checks.py computed `col_h = HOLDS*BALL_D*cos(tilt)` and then
multiplied by cos again for the "rise" — a sin/cos swap that understated the column by ~30 %. At 38° the drawn
geometry really did hold only 3 balls; the mechanism reviewer was right and the script was wrong. Fix chosen:
make the axis an explicit design constant, MAG_AXIS = 12.0 in, at MAG_TILT = 45°, so the worst-case band
4×(2.8+0.15) = 11.8 in fits with 0.2 in margin and the leftover axis (0.2–0.8 in) is far below one ball —
a 5th physically cannot seat (match-51 by geometry, robot-23). Why 45° and not keep 38° with a longer axis:
tilt does not change the required axis length (the band is along the axis); at 38° the rise would be ≈9.3 in →
cap top ≈16.6 in, only 0.4 in under the declared 17; at 45° the rise is 8.49 → cap top ≈15.8 with 1.2 in head-
room, and the run (8.49) still fits the 17-in length. Trade-off accepted: 45° puts more lateral load on the
side walls than 38° — single-file stacking at 45° is untested, which is exactly why stage 4 priority #1 is
"print the magazine first". Declared envelope stays 17.0 **[assumed]** even though computed cap top is 15.8:
conservative for inspection and keeps start_in/max_in untouched.

**Chute (M3).** Reviewer measured the one-piece chute at 282 mm > 256 mm bed; my script now computes ≈371 mm
(rise 11.5 + run 9.0, assumed layout). Fix: two ~211 mm printed sections with a 1-in lap joint. Rejected:
print-in-place folding hinge (unproven on the P2S), accordion/bellows (catches balls at the joint), rerouting
around the frame (more print, same bed problem). Joint detail: lap lip faces downstream so no leading edge
meets the ball; 20-ball bench run over the joint is unproven #5.

**Feed interlock (rules G407 / momentary 5th).** The cap already enforces ≤4 in the column; the interlock
covers balls in transit and on the wheel: intake inhibited while arming/pulsing, gate held closed after a pulse
until encoder RPM returns to the setpoint band. Chose "RPM-return" over a fixed delay because the HD Hex
encoder is already bought and it self-adapts to ball-mass variation (gaps #5). Residual: a ball riding on top
of a full column cannot seat but could momentarily rest on the port — match-98 "stuck in/on" territory; that is
unproven #9 (bench pulse-timing + one coach/rules question). No success-rate claim anywhere.

**Clear door vs deleting S2 (driving #5) — partially adopted.** The reviewer suggested deleting S2 and
clearing jams by hand. Kept S2: it is already on the buy list (kit qty 3, we use 2 — deleting saves nothing),
servo budget is 2 of 4 so there is no count benefit, and chute hangs above the flywheel are awkward to reach
mid-match. But demoted it: the printed side clear door with painted datum lines is now the PRIMARY jam access
and the driver triage order (stop fire → reverse → door → S2 → hand) is documented. Habit disclosure: keeping
S2 is partly because it was in my original design; the door-first ordering is the real fix. If unproven #1's
bench fails (servo illegal or too weak on 5 V), the stated fallback is delete S2, door-only — the concept
already commits to that.

**Signs / wiring / switch (rules "can't-tell").** Added with citations: two panels ≥90° apart on adjacent
faces (nose + −X side; robot-54 explicitly allows any staff-visible surface including the top — if the nose
panel fouls the scoop or launch path at stage 4 CAD, move it to the top face), ≥6.5×2.5 in solid rectangle,
white ≈2.25-in numerals with 0.25-in margin, not stacked, unpowered, frame-supported, readable ≥12 ft
(robot-53–69). Switch on the rear panel, accessible, away from wheels/intake/flywheel and pinch points
(robot-126). Wiring: frame-isolated (robot-129), buses colour-coded full length (robot-142/143), COTS wires
exempt from gauge minimums (robot-137/138), battery per maker instructions into the hub (robot-136), fuses/
wiring/hub lights visible for inspection (robot-134). Placement details remain **[assumed]** until stage 4 CAD.

**Re-park route (driving #2).** Corridor at X≈−35 computed from hive edge −24.7 + half-width 8.8 + margin;
crossing ≈12 ft. Verified in the facts that no rule confines the robot to its own side during a match —
match-34/35 say "at setup" — so the A↔B re-park is free driving; noted in concept.md. Under-frame pass NOT
assumed (gaps #10, ground clearance under the hive unmeasured). Shoved parks recoverable (gaps #4/#8).

**The 216 in/s figure (M6).** The mechanism reviewer could not reproduce the script's "minimum velocity @
optimal angle" (~204 in/s point-mass). Checked: that diagnostic depends on drag/point-mass assumptions and
nothing downstream uses it — the window [209,235] and setpoint 222 come from the trajectory-crossing calc,
which does reproduce. Removed the claim from concept.md; the script keeps the line as a commented diagnostic.
Honesty fix, not a strategy change.

**Also fixed:** battery REV-31-1302 was missing from the buy list (rules) — added from kit CSV line 36;
transition plan added (match-45/46: INIT must cause no actuator movement; powered movement prohibited);
pair-drop test added (unproven #7, separator only if >1 jam in 5 trials); driver-station RPM/gate-state
display added so the driver sees why a pulse is withheld; one fastener type + datum lines for field repair.

**Worries after this round (ranked):** (1) 45° single-file stacking untested → stage 4 prints the magazine
first; (2) the interlock logic is the most intricate rookie code on the robot → mitigate with driver-station
state visibility and keep pulse widths tunable; (3) chute lap joint under ball load → 20-ball bench run;
(4) nose-face sign may foul scoop/launch path → stage 4 CAD, top face is the legal fallback; (5) battery and
every other bought line still has no price → brief-04/09/11 wishes remain unverifiable in this workspace.

**Rejected this round:** folding/bellows chutes; deleting S2 outright; raising the declared envelope above
17.0 in (computed cap top fits anyway); changing holds, counts, or the scoring plan (out of K2 scope).
- Length: K2 concept.md is ~3400 words / ~217 lines — over a literal two pages (K1 baseline was already
  ~2300). Everything the reviewers demanded lives in the body (sign spec, wiring rules, transition, triage
  order, re-park, interlock, changes list). If the coach wants strict two pages: first cuts are the sign-spec
  paragraph and the Changes list — move both here and leave fact ids in concept.md.

## Update round: airborne, needs, flight (K3 pass)

- POLLEN is thrown, so airborne = true and flight.json holds one shot (68°, 236 in/s, from the hood lip 5.5 in, stands at x 17.5 and 20).
- Setpoint moved 222 → 236 in/s because flight.py with drag puts 222 out at mid drag and 236 in at least and mid drag. The point-mass window [209,235] (no drag) does not include 236; I kept it as a no-drag check only. The geometry script's V_SET is now pinned to 236 with that reason in a comment.
- No single speed works for all drag cases at 68°. A scan of 55–85° (scratch script, not kept) found no angle where least, mid and most drag windows overlap at either stand. The most-drag fault is left standing as the brief allows; the bench test should measure the real ball's drag before choosing the preset.
- Needs come from `analysis/needs.py`. Most inputs are assumed (robot mass 9 kg, grip μ 1.0, leg 12 ft in 5 s, gate and sweep loads, pull-out force); the wheel mass 88 g is sourced. The servo spec is at 6 V and the hub gives 5 V, so the S1/S2 torque margin is unverified (unproven #1).

## Layout round

- Hinged S1 cannot open without entering the column or the launcher; any 90° swing about an outlet edge does one or the other. Changed to a sliding blade (servo on −Y). The pushrod and guides are not drawn; the crank is 2.3 in (assumed).
- Sign moved from the nose to the top face on a post: the nose face is where the FLOWER tube sits at pickup.
- The pickup ball was placed inside the grip wheel; moved to contact.
- Column moved 0.4 in up-back to clear the ball on the flywheel. The sketch's column drawing was not redrawn for this 0.4 in shift (under 2 px at 4 px/in).
- Turn cost (180° each way, about 2.6 s per trip, assumed) is not in the match model; the match model should be checked for it.
