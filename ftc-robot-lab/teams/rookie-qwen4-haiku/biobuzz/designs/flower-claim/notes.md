# notes.md — designer reasoning for flower-claim, v2.1 (reviewers never see this)

## How I got here

The play is fixed: Play 3 `flower-claim` [S strategies.md line 194]. Everything else was mine to
choose. Three jobs were hard, in this order:

1. **Delivery** — get exactly two NECTARs into one Ø4.0 bore, one at a time, bottom-most first.
2. **Reach** — put the head over a 21.5-in-high opening from a chassis that must fit an 18³ cube at
   rest and 18×24×29 after start [S robot-13..22].
3. **Rules choreography** — setup wants exactly 4 preload contacts on the robot [S match-39]; the
   control cap is 4 [S match-51]; a resting ball is NOT controlled [S match-98]. Those three facts
   pulled in different directions and forced the whole v2.1 sequence (drop D, offload A, capture
   two from the LZ tile).

### Delivery mechanism — three sketches

**Sketch A: index-disk feeder.** Printed vertical-index disk with ball pockets behind a side door.
Rejected on packaging arithmetic: pocket bounding diameter ≈ 9.5–10.5 in for a max ball vs bed
10.08 in [S printer.json] and the head-width budget; the pocket above the disk broke the height cap
at PLACE; a linear magazine needed 13–14.75 in inside an ~8.5-in head. Also one more servo axis for
no gain.

**Sketch B: open-top funnel hopper + front throat slot + servo tongue gate + rear crescent nest.**
This was v1's answer, and the kill round killed it — mostly on my own packaging re-math after the
review. The open-top hopper needed ~9.8 in of head width plus a nest behind the queue, which fought
the STOW cube (16.5 high inside 18³), the deck clearance at the drop pose, and one-at-a-time had to
be *timed* (gate + dump tilt) instead of geometric. Timing is exactly what a rookie team cannot tune
in practice time [brief-03]. Superseded, not patched.

**Sketch C: flat lane + stop wall + twin sliding panels + blade pusher. CHOSEN (v2.1).** No queue,
no nest, no tilt. A printed floor plate 8.57 × 8.40 in carries a flat lane; the aperture is
3.82 × 3.90 in (bore-relative), which is geometrically one-at-a-time: 3.82 < two min POLLEN = 5.30
[C]. The stop-wall inner face sits at bore-relative +1.82, giving a **constant 0.07 in margin to the
FLOWER backstop plane (1.89) for every ball size, min to max** [C] — this constant is the single
best number in the design and came from choosing the wall position last, after ball-size extremes
were fixed. Twin sliding panels (one servo, both leaves) close the aperture into a continuous floor
so carried balls ride on panels; the blade pushes the outer ball forward in one stroke (0.32 air +
3.71 push = 4.04 in vs a 5.0-in printed rail envelope [C/A]). Release order is set by where each
ball ends up, not by any timer: first-in = bottom-most [S manual p.87], so N1 (seated against the
stop wall) drops first, N2 second onto it.

Rejected within C: a single trapdoor (a ball can bridge one edge and hang — two independent leaves
each fail safe to CLOSED); a spring-return gate (spring force unknown, and robot-165/166 make gas
springs fine but servo-driven panels are cheaper and controllable); panels used AS the pusher
(would need > 3.82 in of travel through the ball face — the blade is a separate axis for that).

### The arm — two sketches

**Sketch A: shoulder + elbow planar 2-link, L1 = L2 = 11.5, forked wrist. CHOSEN.** PLACE worst-case
reach R = 21.34 vs cap 23.0 → margin 1.66 [C]; all bends ≥ 30° (no near-straight singularity) [C].
Elbow-up branch forced everywhere: branch −1 puts the elbow below the tiles in STOW/SCOOP [C] — the
script checks this explicitly. Pivot height 7.25 was itself a fix: an earlier pivot 6.75 with
L = 11.0 gave PLACE margin 0.59 and the script failed it. The script, not my eye, decides.

**Sketch B: linear slide / telescoping boom.** Rejected: a 20+ in stroke needs either a multi-stage
printed telescope (whippy, heavy, slow to print) or a bought linear actuator (nothing cheap and
legal in our library; the 4+4 budget [brief-05/06] is already spent on motors/servos). The 2-link
folds into the deck cradle for STOW — structure alone fits the cube, so we never lean on the
robot-17 preload exemption.

### Placement scheme and the coordinate-frame mess

Placement Scheme B (throat centre over bore centre) beat Scheme A (lip-plane release) in v1 — A
released ~1.95 in field-side of the bore, a perch/miss risk on a 4.0-in opening. That survived into
v2.1 unchanged: at PLACE the aperture is parked over the bore and balls fall ~17–20 in straight
down [C].

The trap I nearly fell into again while redrawing the sketch: `geometry_output.txt` carries figures
in **two different frames**. The chain/stroke figures (lines 36–39) are **head-local** (wrist =
origin); the aperture/stop-wall figures (lines 14–15) are **bore-relative** = head-local − APOFF
2.0. That is why the aperture centre is head-local +1.91 but bore-relative −0.09: a 0.09-in
bookkeeping quirk that is *load-bearing* — it is what makes the stop-wall constant 0.07 in to the
backstop plane work out. Do not "fix" APOFF without re-deriving the whole chain. Every coordinate
in sketch.svg is anchored bore/world, never off a head-local figure directly; I re-derived each one
(px = 90 + (wx+86)·10 side view; sx/sy = 10 px/in top view) and checked them against the script's
constants before writing the file.

### Envelope honesty

The declared `max_in` height is **26.0 = head-wall crown 25.8 at PLACE + 0.2 — structure only.**
Carried NECTAR tops sit ~27.4–27.55 [C], which crosses the declared line but stays under the 29-in
post-start envelope [S robot-20/21/22]. Both facts are printed on the sketch (two dashed reference
lines at true heights) and in concept.md, so nobody reads 26.0 as a claim that cargo fits under it.
`max_in` length 23.0 is the SCOOP pose, not drawn; PLACE extent nose-to-rear is 18.66 [C].

### Why the left FLOWER

Start footprint touches the perimeter wall in column A [S match-35/34]; the red LZ tile
X [−72,−61] × Y [+24.5,+47.5] is in the same column; the left FLOWER bore (−69,−24) is the deepest
point of column A. Start → capture → park → score all stay inside one column: no seam crossing, no
opponent half, drive leg start → bore 34.1 in = 1× `drive_s` + `place_s` [C/S]. This is geometry
arithmetic, not preference; if T405 measurements move the pipe stand-off much, re-check the other
three flowers before locking it.

## Match model status (both exit 0)

- Main `match_model.json`: flat **7.0**. AUTO spends leave_s 8/5/3 of 30 s; driver 36/23/13 of
  120 s with margins 22/33/41 s at low/mid/high [C/S].
- Alt `match_model_alt_bottom_bonus.json`: flat **12.0** — the lone-NECTAR bottom-bonus case [S
  score-41/54] if the middle-ring-hole assumption (gaps #3) turns out wrong and only one NECTAR can
  ever rest in the volume.
- Swing scenarios all 0.0 (we never touch a CELL, GARDEN or PARK).

Rejected alternatives, with numbers: PARK topping after the trip (low totals exactly 60 s — zero
margin; dropped-list #1 keeps it to plays 2/4); two trips (same, plus it splits the top-most-NECTAR
guarantee); v1's priced staging drive leg (replaced by in-place staging, local `stage_s` 6/4/2 s, 0
points); anything entering a flower before the chime (score-36 penalty note vs the G410
contradiction recorded at gaps.md line 114 — we honour score-36 strictly until Q&A resolves it).
`collect_s` dropped explicitly: we never pull from a flower bottom; NECTAR arrives by human hand-off
on the LZ tile [S match-90].

## Reviewer-response map (what the kill round asked for, where it went)

- **Mechanism #1** — v1 claimed a ~0.2-in seating corridor from remembered field numbers. Corrected
  to computed values: constant 0.07 in to the backstop plane for every ball size [C]; lateral
  clearance (3.9 − 3.75)/2 = 0.075 per side, ~0.055 after print play [C/A]. Both now flagged TIGHT
  with the drop-rig test (bench #4) instead of asserted comfortable. The double-extreme window
  (ring +1 AND backstop +1 → top 24.75 > floor plane 23.80) is a disclosed known negative with its
  0.22-in plate shield and the T405 mitigation — match-72 makes contact legal during scoring anyway.
- **Driving #1** — v1's ball queue sat over an open tongue gate: eliminated outright. There is no
  queue; closed panels make a continuous floor, the blade pushes from behind, the trap opens only at
  the drop pose and at PLACE.
- **Rules** — the match-39 vs match-51 deadlock: v2.1 keeps all 4 preloads on the robot at t0 (A, B,
  C in rack pockets, D in the lane), frees D by the staging drop (resting = not controlled [S
  match-98]) and A by the driver offload. The offload's legality is an open flag — no fact covers
  post-start handling of preloads; match-90 is the NECTAR analogue only. Coach must decide; the
  fallback (skip offload + second capture → flat 2) needs no new facts and is stated up front in
  concept.md, not buried. Control timeline peaks at exactly 4: any stray ball contacted becomes a
  5th control — flagged for the driver.
- **Signage FAIL stands** — team number is not in brief.jsonl; robot-53/60/64/68 signage and
  robot-158 naming stay unfilled until stage 5. Nothing to do now; recorded so nobody "fixes" it by
  inventing a number.
- **Bench renumbering** — v1's bench list referenced nest/throat/tongue parts that no longer exist;
  v2.1's eight items map onto the real mechanisms, head lane first (stage 4 rule: riskiest mechanism
  alone, before any arm CAD).

I deliberately did **not** re-read `reviews/` during this fix pass: the fix list was already known,
and re-reading risks anchoring on reviewer tone instead of their numbers. Reviewers will see only
concept.md and the sketch.

## Habits I noticed in myself (per CLAUDE.md)

- Front-axle drive and "motor + hard stop" joints are conventional — habits, but each survives a
  reason: front axle because PLACE CoM lands ≈ +3.8…+4.5 [C]; hard stops because robot-18 wants
  self-support and rookie practice time is short.
- The gas-spring counterbalance is also conventional; its job here is drive current at the shoulder,
  not legality (stops carry gravity at rest; a sealed COTS pre-charged spring is legal [S
  robot-166]).
- A flat tray feeder is the most habitual answer of all — "balls sit on a plate" is what everyone
  draws first. It is chosen here for computed reasons (geometric one-at-a-time, constant 0.07-in
  margin, STOW stays inside 18³), but I should stay suspicious of it: the seam gap 0.1 [A] and N2
  creep over its 0.1-in overhang are exactly the kind of small hole a tray hides.
- Drawing field elements at true heights in the sketch is a habit worth keeping — it is what caught
  the 24.75 double-extreme window.

## What worries me, worst first (with private notes)

1. **Shoulder hold.** Worst static moment at PLACE with the 1.0-kg cargo case: 5.76 N·m [C] vs
   Core HEX stall 3.2 N·m [S]. The gas-spring sizing is a guess [A]; the conditional second 30T/60T
   pair is the fallback purchase (price TBD — parts.csv is empty). Test: hang weights at PLACE on
   the bench, watch for sag.
2. **Elbow margin is only 1.02×.** 3.14 N·m motor demand after 2:1 at GEAR_EFF 0.9 [A] vs 3.2
   stall. If real balls weigh more than the 1.0-kg case, this goes under 1.0. Weigh the real balls
   FIRST in stage 4 and re-run the script; 3:1 is the fallback ratio.
3. **N-on-N stack.** Not depicted in Figure 10-5 (which shows POLLEN stacked) and rests entirely on
   gaps #3 — that the middle-ring hole blocks a low NECTAR so the second ball can rest on the first
   inside the volume. Test: printed-ring drop rig, ten drops of two NECTARs at ~116 in/s impact.
   If wrong, the trip degrades to flat 2 and the alt model's 12.0 becomes the plan (lone-NECTAR
   bottom bonus [S score-41/54]).
4. **Servo spec gate.** REV-41-3334: dimensions only in our library [S]; torque/speed/stroke
   unknown. The blade needs ≥ 4.04 in + margin or a printed crank-slider (a signal-modifying travel
   tuner would be illegal [S robot-146]). Also resolve the Core HEX part-number collision
   REV-41-1300 vs REV-14-1300 (Table 12-8) at Q&A — buying the wrong motor is an inspection risk.
5. **Reverse capture of TWO balls** in ~11.3 in ≈ 2.3 s [A] on a 19.1° wedge with rollback at 126
   in/s² [C]: friction, bounce, and the second ball shoving the first off the wall are all live.
   Capture must never stop mid-leg (rollback). Rehearsal item; worst item after #1–#3.
6. **Park accuracy.** Corridor slack 0.07 in at the backstop face, ~0.055 per side laterally after
   print play [C/A] — tight by construction. T405 on the match-day flower (backstop face/top,
   single- and double-extreme; pipe OD → park distance D = 10.0 nominal, 10.5 sensitivity still
   feasible) plus a software park offset. Contact during scoring is legal [S match-72]; we never pry
   or force [S match-73].
7. **STOW-over-D overlap (new, hand-computed).** Nominal POLLEN D spans Y [−0.21, 2.99], top z
   2.80; the STOW head's stop-wall lip band is Y [1.73, 1.98] × z [1.80, 3.80] — ≈ 0.25 × 1.0 in of
   overlap the script does NOT check (it verifies only the 0.51 chassis gap and 0.75 lift
   clearance). Rule adopted: never fold to STOW over a resting D. Fixes cost IK R 8.31 / bend ≈ 137°
   (DROP_WRIST_X → ≈ 8.0) or a wrist-z ≥ 7.0 interlock; the deeper reach pushes the head tail back
   over the deck region — same CAD question as #8. If I adopt it, re-run the script first; never
   quote hand-computed numbers without that.
8. **CAD 3D questions the 2D script cannot see.** STOW/drop head wall crown z 3.8 vs deck underside
   ~3.75 (possible 0.05 interference); forearm-vs-head clearance at STOW and drop poses; head tail
   vs cradle at deeper reach. Dry-fit these by hand before printing the arm links, then CAD.
9. **Ball masses unknown** [S gaps #5]: every moment carries a per-kg adder (~2.04 N·m/kg at the
   shoulder head lever, v1 figure — recompute for v2.1 after weighing); cases 0.0/0.6/1.0 kg [A].
   Related: worst simultaneous stall 4 × 4.4 A = 17.6 A vs the battery's 20 A inline fuse [S] —
   probably fine, bench note only.
10. **Rules residue.** (a) The A offload legality flag (coach). (b) score-39 says "ALLIANCE" for
    ownership without colour scope in the cited text — if it means either alliance's top-most
    NECTAR, an opponent could contest our flower; gaps #4 is silent; nothing mechanical changes.
    (c) score-36 vs G410 (gaps.md line 114) — honoured until Q&A. (d) Corner sweep under yaw only
    sampled at one waypoint (+0.68 worst-yaw [C]); the full route was not swept. (e) Control peaks
    exactly at the cap of 4 — a stray ball anywhere near the route is a 5th control; driver keeps
    clear of strays.

## Process notes for myself

- `scripts/check_concept.py` (source-read): checks that concept.md / sketch.svg / notes.md EXIST and
  that concept.json has all ten keys (`strategy, start_in, max_in, holds, motors, servos, path,
  bought, printed, software`), applies brief caps only for `kind=="must"` + `op=="max"`, and wants a
  `source` on every `bought` entry. **It does not parse or validate the SVG** — I validated by hand
  (`xml.dom.minidom.parse`) and by re-deriving every coordinate from the script's constants. Label
  overlap is also on me, not the script; the last sketch rewrite fixed the known collisions
  (bore-dim label vs fall line, legend title vs max_in line, envelope label vs arm polyline, LZ
  caption vs deploy band).
- `geometry_output.txt` is authoritative: every [C] number in concept.md traces to it. If I change
  any [A] constant I re-run the script and re-quote; declared envelopes are rounded UP to 0.1 from
  its bboxes — never edited by hand.
- Coordinate frames: head-local vs bore-relative (APOFF 2.0) as above; the 0.09 quirk is intentional.
- Stage 4 bench order (riskiest first, per pipeline): 1) print and bench the head lane alone
  (panels, blade, stop wall) with printed rings + real balls — gated on the servo datasheet; 2) arm:
  shoulder hang-weight at PLACE (covers elbow's 1.02× too); 3) wedge-capture rehearsal; 4) drop rig
  (N-on-N ten drops, aim-error park test); 5) route rollout with D in place; 6) T405 on the
  match-day flower.
- Did not look at other concepts' folders, `scorecard.md`, `designs/scores_model.md`, shared
  `prices.csv` or `action_values.json` contents beyond the quoted values. Did not commit anything;
  the pre-existing unstaged deletions elsewhere in the repo are not mine to touch.
- concept.md has grown past the two-page convention (now ~280 lines) because it carries the
  reviewer-response corrections with numbers and the eight-item bench list. Flagging for the coach:
  either accept the length for the kill round or ask for a trim pass at stage 4 — I did not trim it
  unilaterally, since deleting corrections would undo the point of this fix pass.
- Team number unknown (not in brief.jsonl): signage and `<team>-RC/-DS` naming are stage-5 items;
  the reviewer's sign FAIL stands until then.

## Update round (v2.1 → v2.2), designer's notes

- Asked for: `airborne`, every motor/servo's spec, ratio, needs_rpm and needs_nm, and flight.json.
  Needs come from `analysis/needs.py` (it writes concept.json with `--write`). Speeds are assumed
  (2 s for a full-range move; 12 in/s top drive speed). Torques use the worst loads from
  geometry_output.txt, with 0.9 efficiency per printed stage, folded into the torque needed because
  check_concept.py does not model efficiency.
- Shoulder: the v2.1 gas spring was a sizing guess that carried nothing in the numbers. I dropped it
  and went to 4:1 (two printed 2:1 stages). That is the simpler fix, and it makes the second pair
  required, not conditional. Kept the spring out of the BOM rather than leave an unsized part.
- Elbow: 6.27 needed vs 6.4 at 2:1. It passes, but only with 0.02 to spare. Left as is, flagged.
  A 4:1 elbow would need another stage the BOM doesn't carry, and the drive has no room for it.
- Servo specs: motor_specs.csv now has REV-41-3334 torque and speed (6 V conversion of the vendor
  7.4 V figures). The v2.1 "needs datasheet" note is out of date. Its rotation range is not in the file,
  so the 231° blade travel is assumed to fit a 270° range. That is the one gate left.
- Flight: both shots are vertical drops, so the angle is −90 and the speed 0. The one shot that
  works is the PLACE drop. The shared file's `nearest_x` of 142 is exceeded by the head front
  (2.16 in past the release point, at x 143.07). I looked for a fix. The stop wall has to hold a
  seated 3.6 in ball whose far face sits about +1.8 in from the bore, so the wall reaches about +2.0 in.
  The geometry doesn't allow a shorter head with this capture, so I left the fault standing. Whether
  `nearest_x` is a rule is the coach's call. It is an assumption in the shared file.
- The stands 1 and 2 in field-side are in flight.json on purpose. They show the release window of
  about ±0.2 in: the ball edge clips the 139 in opening edge at 1 in off. They are not a plan.
- Not checked: the POLLEN staging drop onto the tiles. flight_shared.json has no tiles target, and I
  can't add one. geometry_check §5 covers its landing.
- Untested, all of it: ball masses (assumed), the 1.0 N blade force, the trap friction (μ 0.3),
  the drive μ 0.8, and the 2 s move time. Bench before stage 4 or 5 is the only test.
