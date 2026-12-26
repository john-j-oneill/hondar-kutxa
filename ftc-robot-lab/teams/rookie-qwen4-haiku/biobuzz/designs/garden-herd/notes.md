# notes.md — designer reasoning for garden-herd (not for reviewers)

## Strategy reading and what I am / am not doing

strategies.md play 4 ("garden-herd") is priced by the shared action `herd_to_garden`: seconds `herd_s` 30/20/12,
points `garden_share*max_control*garden_pts` with `garden_share` 0.4/0.7/0.9 — one full pass of 4 controlled balls is
the priced unit. My concept does that pass as a *drop* instead of a push, so the 4 balls never count as "controlled
while herding" in the ambiguous sense (match-98 counts herding/support as control; carrying 4 preloads is exactly
max_control=4 per match-51, and dropped balls stop being controlled). The shared values are quoted by name everywhere;
no custom numbers replace them. `auto_leave_pts`/`leave_s` drive the AUTO leave; `teleop_park_pts` exists but PARK is
skipped by strategy choice — noted in concept.md in case the coach revisits it.

I recognised nothing about this game from training that I used as analysis; every field/rule number comes from
games/biobuzz (field.md, facts/*.jsonl, gaps.md) and teams/rookie files. Where I relied on FTC habit I say so below.

## The two sketches for the hardest job (and a third considered)

Hardest job: hold 4 balls through driving + the no-power transition, place all 4 into a 2 in deep band along the wall
without displacing the alliance's 4 staged balls, and still drive out afterwards.

- **A (chosen): lane magazine + gravity drop.** One ball per lane removes all lane-crossing jam physics; gravity does
  the feeding; one servo is the only moving part on the game piece. The alignment problem (X-parking ±0.63 in worst)
  is the price, and it is exactly what strategies.md's own cheapest test measures — good sign the number matters.
- **B (rejected as primary): plow/herd blade.** Cheapest, but: pushed-ball share is the assumed 0.4–0.9 range; direction
  of a shove is uncontrollable; GARDEN points go to the garden's own alliance (score-44) so a bad shove gifts the
  opponent; can knock the staged 4 out of the band (score-45, gardens unprotected). Kept only as the recovery nudge via
  the low bumper strip.
- **C (rejected): vertical tower dispenser.** Solves X-alignment (one drop point) but needs impact-fed indexing — ball
  drops onto a closing flap with unknown restitution/mass (gaps #5) — and a ~15 in tower inside an 18 in start cube
  leaves no margin for the magazine feed geometry. More unproven physics than A.

Also considered and rejected: **TELEOP PARK** as a second scoring mode — out of scope for this strategy, and the park
zone is far from the garden corner, so it would consume drive time without shared-value pricing here. If the coach
revisits it, `teleop_park_pts` is already in the shared values.

## Design revisions made during this concept (why the numbers look the way they do)

1. **Low lip → high lip.** The first pass had the chute floor edge ~0.75 in above tile, overhanging 3.0 in. Geometry
   check showed the contradiction: a lip that low and deep enough for good band overlap occupies the same space as
   already-placed balls (tops ≤2.95 in), so reversing out of the garden would scrape its own placed balls out of the
   band. Fix: lip underside at Z=3.2 (clears worst ball top by 0.25 in, computed sec 5b), mouth at Y=-70.4 (1.6 in from
   wall face), overhang reduced to 1.6 in. Cost: free fall is now ~3.2 in instead of 0.75 in — scatter unmeasured
   (risk 3), which is why the drop test is on the list.
2. **Bottom-hinged detent flap → top-hinged hanging flap.** With a low lip I had a detent that the servo had to hold
   against ball load. With the high lip the flap hangs from a top hinge onto a stop ledge: ball load (0.1–0.4 kg·cm for
   assumed masses, parametric sec 7) presses it *into* the stop, so it stays closed with zero power — which also makes
   the gate trivially safe in the no-power transition (match-45). The servo only ever swings it up-back to open. This
   removed a "servo stalls while held" failure mode entirely.
3. **Corrected staged-row math.** An earlier note claimed the worst staged end at -59.6 using 4×3.1 in; the sourced
   diameter is 2.8 (field-70) with an *assumed* ±0.15 tolerance (gaps #5), so worst end is -60.2 (4×2.95) and the open
   centre window is 11.0 in worst / 11.6 nominal — not 10.45/11.8. All docs now quote the corrected values from
   geometry.py sec 2/4.
4. **Length 17.0 → 15.6.** Chassis 14.0 + overhang 1.6 = 15.6 overall; the old 17.0 was a leftover from the 3.0 in
   overhang variant. Envelope is now 13.0 x 15.6 x 9.5 in, checked against both cubes (sec 1).

## Habits I notice in my own choices (per the rules, flagged honestly)

- **2WD + two swivel casters** is the default FTC drive layout. I chose it because brief-12 says don't drop needed
  motors and brief-05 caps at 4: two drive motors + one servo leaves budget for a future 3rd/4th motor if the coach
  wants omnidirectional park precision later. Not because 2WD is inherently right for this robot — a 4WD variant would
  improve the parking tolerance, which is the binding risk, and that is a legitimate upgrade path within the motor cap.
- **Gravity chute dispensers** are a common FTC scoring habit. Justified here specifically because score-11 lets the 4
  preloads start on the robot: an intake motor would buy nothing for this strategy, and brief-12 forbids dropping motors
  the robot needs — it doesn't need one. If the coach later wants mid-match resupply from the LOADING ZONE, that
  changes and an intake becomes worth a motor.
- **Bumper-strip nudge** is habit too (every FTC bot has bumpers); here it doubles as the legal recovery mechanism, so
  it earns its print.

## What worries me, worst first (matches concept.md risk list; cheap tests there)

1. Parking tolerance ±0.63 in worst for rookies without vision — the design lives or dies on this; strategies.md's own
   20-trial taped test is the right first spend of practice time.
2. Staged-row variance (score-14): if the real line is longer than 4×d_max, the window shrinks; measure at the venue
   before committing to 4-at-once drops.
3. Drop scatter from the 3.2 in fall: restitution and sideways spread unknown (gaps #5/#8 family). The 1.8 in backward
   bounce room is computed for a *purely backward* bounce; a bouncing ball could also hop the 2 in band or roll along
   it — unmeasured.
4. Feed on the 12° printed floor: PLA-on-PLA friction and the unknown POLLEN hole pattern (gaps #5) could stall a ball.
   A stalled lane degrades to 3 of 4 — acceptable, but should be measured, not assumed.
5. Flap closure under bumps: gravity-onto-stop assumes balls never lift it; carry-over-obstacles test covers it.
6. Servo legality/voltage (robot-86/87 at 6 V vs hub 5 V rail, robot-91/92): datasheet before purchase; if no legal
   servo exists at 6 V, the gate needs a redesign — this is the one place a single fact could invalidate the mechanism.
7. Garden position "~" in field.md (tile-seam defined, field-21): tape at venue, keep drop target adjustable.

Also noted: POLLEN mass is unknown (gaps #5) so the gate load is parametric (0.05/0.10/0.20 kg → 0.1–0.4 kg·cm); the
hang-onto-stop design makes the exact value non-critical, which is why I did not block on it.

## Things deliberately left out

- No CAD yet (stage 2); part boxes in concept.json are print-bed checks only, masses assumed.
- No speeds, success rates or points claimed anywhere — the match model does that.
- No vendor prices or part numbers invented: every bought line says "needs price"/"needs part number" per
  inventory_check.md discipline; only am-5851 (practice balls) and REV-31-1595 (hub) are sourced facts.
- The flower-claim / hive-tips / residue-park folders and any scorecard/reviews were not read, per instructions.
