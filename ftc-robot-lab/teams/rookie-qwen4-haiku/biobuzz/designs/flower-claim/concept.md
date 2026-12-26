# flower-claim — robot concept (v2.2, after the update round)

Strategy: Play 3, `flower-claim` [S designs/strategies.md]. Every number below is reproduced by
`analysis/geometry_check.py` → `analysis/geometry_output.txt`. Tags: **[S]** sourced fact (with
source), **[C]** computed by the script from sourced/assumed inputs, **[A]** design assumption.
Declared envelopes: `start_in` [13.2, 15.7, 16.5] in, `max_in` [13.2, 23.0, 26.0] in [C].

## What it does (three sentences)

At setup the robot touches exactly 4 preload POLLEN on its own side — three in printed rack pockets
on the deck and one in a flat cargo-lane head under closed twin sliding panels [S score-10/11,
match-39, field-78] — then, during AUTO staging, drops that lane ball straight ahead onto tiles (it
is no longer controlled once it rests there [S match-98]) and leaves the wall [S strategies.md play
3]. After the chime an own-colour driver places two NECTARs on the LOADING ZONE tile [S match-90];
the robot reverses ~11.3 in and double-scoops them into the lane against a stop wall, arcs around
the abandoned ball, and parks 10.0 in field-side of one chosen FLOWER bore on our own half. It
opens the trap so the first NECTAR falls in bottom-most, blade-pushes the second onto it, and both
rest at least partly between the top ring (21.5 in [S field-53/61]) and the middle ring [S
score-35, field-69] — flat 4 points in an owned FLOWER [S score-39/55]; it never puts anything into
any flower before the last 60 s and never shoots at a CELL, uses a GARDEN or claims PARK.

## The sketch

See `sketch.svg` — side elevation and top view at one scale (10 px/in), white background. Side view:
PLACE pose over the left FLOWER at true heights (top ring face 21.5 in [S field-53/61], backstop top
22.75 in [S field-54/62], middle-ring annulus at 3.95 nom / 5.37 fig-read), the Ø4.0 bore
dimensioned, the carried chain [wall][N1][N2][blade] under CLOSED panels, the landed N-on-N stack
and a dashed piece path bore → stack; envelope reference lines at 29 in post-start [S
robot-20/21/22] and at declared max_in h 26.0 [C] (structure only — cargo tops ~27.5 cross that
line but stay under 29); STOW inset at the same scale inside the green-dashed 18³ start cube [S
robot-13/14/15]. Top view: start footprint touching the perimeter wall, LOADING ZONE tile,
reverse-capture and forward-run route with 0.80 in min chassis-to-D clearance [C], abandoned D
resting behind the route (touching = re-herd = control again [S match-98]), and the park pose with
the aperture parked over the bore [C]. Chassis
12.0 × 13.0 in, deck top z = 4.0 [A]; overall width 13.2 [A]; shoulder pivot (0, 7.25), links
L1 = L2 = 11.5 [A] → reach cap 23.0 [C]. Both declared envelopes fit: start box inside 18³ [C],
max box inside 18 × 24 × 29 [S robot-20/21/22]; envelopes are the stable gameplay poses the rules
measure [S robot-25, robot-18 — self-supported, no force on the sizing tool].

## Mechanisms

**Drive (2 motors).** Two Core HEX [S REV-41-1300; legal robot-77] drive the front axle; 90 mm
wheels [S REV-41-1354] with 5-hex through-bores slide straight on [C from S]. Rear axle passive:
one 400 mm hex shaft [S REV-41-1362] trimmed to ~13.5 in (cutting COTS legal [S robot-46]) in
flanged bushings. Front axle moved from v1's robot-x +4.0 to **+6.0 [A]** because the PLACE CoM
lands ≈ +3.8…+4.5 [C] — v1's axle line put the CoM ahead of it. No-load rim bound 23.2 in/s [C,
no claim]; worst simultaneous stall 4 × 4.4 A = 17.6 A vs the battery's 20 A inline fuse [S
REV-31-1302 drawing] — bench note only.

**Shoulder (1 motor + two printed 2:1 stages + printed hard stops).** Core HEX output 3.2 N·m at
125 rpm after its 72:1 gearbox [S REV-41-1300], then two 30T:60T stages (module 0.75, 33.75 mm centres)
give **4:1**: 12.8 N·m and 31.25 rpm at the arm, 10.4 N·m after two stages at 0.9 each [C/A]. Worst
static moment at PLACE with the 1.0 kg cargo case is **5.76 N·m [C]**, so the needed torque is
**7.12 N·m** after efficiency [C]: share 0.56 of the 12.8 available [C, `analysis/needs.py`]. The gas
spring of v2.1 is dropped; nothing is credited to it. Hard stops carry gravity at rest, so holding needs
no current; OpMode hold is legal [S robot-18]. Test: hang weights at PLACE (bench #1).

**Elbow (1 motor + printed 2:1).** 30T pinion : 60T gear, module 0.75, centres 33.75 mm [S
inventory/dimensions.csv]; elbow-up branch forced (branch −1 puts the elbow below the tiles in
STOW/SCOOP [C]). Static demand [C]: PLACE worst cargo raw 5.64 N·m; with 0.9 stage efficiency
**6.27 N·m needed at the arm** vs **6.4 N·m** from 3.2 N·m stall at 2:1 [S×C] — share 0.98, **LITTLE TO
SPARE**. A 3:1 ratio is not available from the in-BOM pairs; the fallback is a second 2:1 stage, which
the shoulder already needs. SCOOP empty: 0.59 N·m [C].

**Wrist pitch (1 servo).** The head CoM sits −0.21 in from the pitch axis → **0.10 N·m static at
PLACE with cargo [C]**; ×2 for dynamic loads [A] gives 0.20 N·m needed against 1.32 N·m stall at 6 V
for REV-41-3334 [S inventory/motor_specs.csv, converted from the vendor's 7.4 V figures] at 15 rpm
needed of 71.4 [C, assumed 180° in 2 s]. Legality is spec-based, ≤ 8 W and ≤ 4 A stall @6 V [S
robot-86/87]; the hub supplies 5 V to servo
ports [S robot-91], so the candidate must be checked or powered from a 6 V approved source [S
robot-92].

**Cargo head (trap servo + blade servo) — the v2.1 replacement for the hopper.** A printed floor
plate 8.57 × 8.40 in carries a flat lane: aperture 3.82 × 3.90 in (bore-relative), stop-wall inner
face at bore-relative +1.82 — a **constant 0.07 in margin to the FLOWER backstop plane (1.89) for
every ball size, min to max [C]** — and a bottom-plate front edge (+1.85) that never crosses that
plane at any height (margin 0.04 [C]). The aperture is covered by **twin sliding panels** (leaves
3.82 × 1.95 in, one servo drives both symmetrically into side pockets; seam gap 0.1 [A]; panel
bottoms flush with the floor underside): closed = continuous floor so a carried ball rides on the
panels; open = it falls. One-at-a-time is geometric, not timed: aperture 3.82 in < two min POLLEN
= 5.30 in [C]; the stop-wall crown stands 0.12 in above a seated max ball [C]. A **blade pusher**
(rest face s = −4.0 in head-local) pushes the outer ball forward in one stroke: 0.32 in air +
3.71 in push = **4.04 in vs a 5.0 in printed rail envelope [C/A]**. The servo drives a 1.0 in
radius [A], so the push takes 231° of output travel; REV-41-3334's rotation range is not in
motor_specs.csv, so 270° is assumed [A]. If the datasheet says less, a printed crank-slider is used
(a signal-modifying travel tuner would be illegal [S robot-146]). The 19.3 rpm needed of 71.4 at 2 s
[C] is the speed side (`analysis/needs.py`).
Removal with power off: blade returns by hand, panels open by hand — elements and robot come free
unpowered [S robot-41]. Head width 8.4 ≤ chassis 13.2 and ≤ print bed 10.08 [C/S].

**Mouth wedge + deck rack.** The scoop mouth is a printed wedge (run 1.3, rise 0.45 → ramp 19.1°
[C]); on a pause a ball rolls back down at 126 in/s² [C] — capture is continuous motion, a
rehearsal item. Three printed rack pocket rings on the deck hold preloads B and C (and A until it is
offloaded) inside the chassis outline [A] as match-39 contact insurance; they are never placed.

## Path of a game piece, and how the driver clears a jam at each step

1. **Setup — tiles → rack/lane.** Driver hand-loads: A, B, C into the rack pockets, D into the lane
   under the CLOSED panels (in/on the robot = legal preload [S score-11]; all 4 contacts on our side
   [S match-39]). Jam: none at load; containment is the closed panels + wall crown [C].
2. **Staging drop — lane → tiles.** Head extends to the drop pose, panels open; D falls 1.80 in at
   ~37 in/s and lands centred (−66, 1.59) with 0.51 in clearance to the chassis front face [C];
   resting on tiles it is NOT controlled [S match-98]. Jam: if D bounces under the robot the control
   question reopens — taped landing band, adjust DROP_WRIST_X (bench #6); software refuses to retract
   unless wrist z ≥ 7.0 (plate underside 0.75 in above the ball top [C]).
3. **Staging offload — rack → tile.** The driver hand-places preload A beside the robot, dropping
   control to 2 so both captures cannot exceed the cap [S match-51]. **LEGALITY FLAG:** no fact
   covers post-start handling of preloads (match-90 is the NECTAR analogue); ask the coach. The
   fallback plan needs no new facts: skip the offload and the second capture → flat 2 instead of 4.
4. **Capture — LZ tile → lane.** A human places N1 (−66, 29) and N2 (−66, 37) on the LZ tile before
   any robot contact [S match-90]; deploy sweeps world Y [16.5, 25.1] with wedge tip 26.4 — clear of
   N1's near edge by 0.78 in [C]. The robot reverses ~11.3 in: leg 1 (~5.1 in) seats N1 against the
   stop wall (centre c = f − r, constant 0.07 in upper margin [C]), leg 2 (~6.2 in) seats N2 behind;
   chain [wall][N1][N2][blade-at-rest] fits worst-case two MAX NECTARs [C]. Jam: a ball bouncing off
   the wedge is re-seated with one short extra reverse; rollback on pause is why capture never stops
   mid-leg (bench #3).
5. **Forward run → FLOWER.** Route (−66, 21) → (−56, 6) → park clears the abandoned D by ≥ 0.80 in
   chassis AABB (worst-yaw corner sweep +0.68 [C]); touching D would re-herd it = control again [S
   match-98]. Jam: none in the lane (panels closed, chain fitted); a carried N2 creeping over its
   0.07 in aperture-edge overhang is re-seated with a short reverse nudge before park (bench #7).
6. **Score element 1 — lane → bore.** Park so the aperture centre is over the bore centre; panels
   open; N1 falls 19.85 in at ~124 in/s [C], lateral drift ≤ 0.15 in vs 0.25 in bore slack [C/A] —
   it lands under the throat and rests at least partly between the rings [S field-69]. Jam: a ball
   that bounces off the ring risks perching outside (not scoring [S score-42]) — drop rig with
   deliberate aim error + T405 measurement (bench #4); we never pry or force [S match-73], contact
   during allowed scoring is legal [S match-72].
7. **Score element 2 — lane → onto N1.** One blade push (4.04 in) puts N2 fully over the aperture
   [C]; it falls 17.39 in onto N1 — an N-on-N stack whose top (≤ 11.43 in at the figure-read middle
   ring) stays ~10 in below the top ring [C]. First-in = bottom-most release order, matching Figure
   10-5's law (balls below the middle ring ✗; a middle-ring ball with something stacked above it
   scores [S manual p.87]). Jam: N2 bridging the aperture edge is re-pushed by the blade while the
   head stays clear of the flower; the N-on-N stack itself is **not depicted** in Figure 10-5 and
   relies on the gaps #3 assumption that the middle-ring hole blocks a low NECTAR — bench #2.
8. **End.** B and C remain in the rack (controlled = 2); they are never placed.

## One scoring cycle

**Driver by hand:** reverse-capture both balls in one motion; forward-run route clear of D; park on
the bore centreline (the parking rule absorbs the nominal stand-off c = 3.0 [A] — head floor plane
clears the worst single-extreme backstop top 23.75 by 0.05 in at PLACE [C]); open panels; push the
blade once; back off. **Software:** arcade drive; pose state machine STOW / DROP / SCOOP / CARRY /
PLACE with hard-stop-bounded targets (gravity loads sit on stops, not motor current [S robot-18]);
trap sequencing (CLOSED at t0, staging and capture — open only at the drop pose after the wrist lift
and at PLACE); blade sequencing (rest −4.0, single 4.04 in push, return); the drop-pose guard
(wrist z ≥ 7.0 interlock); T405 calibration constants measured on the match-day flower (backstop
face and top — single-extreme worst 23.75 vs double-extreme window 24.75 [C]; pipe OD → park
distance D = 10.0 nominal, 10.5 sensitivity [C/A]; LZ placement line for the human). No autonomous
scoring; no claimed times or speeds — the match model books points from shared `action_values.json`
[S].

## AUTO and end-of-match plan

AUTO: drop D at the start pose during staging, hold at the wall, then leave — Play 3 says "in AUTO it
leaves the wall as usual" [S strategies.md]; no PARK in AUTO (dropped-list #2 keeps it to plays 2/4).
AUTO spends `leave_s` = 8/5/3 s of 30 s [S action_values.json]. Last-60 s budget: drive + place +
maneuvers = 38/27/19 s vs 60 → margins 22/33/41 s at low/mid/high [C/S]; the reverse capture (~2.3 s
at ~5 in/s [A]) is inside the unpriced maneuver allowance — rehearsal item. End of match: robot in
STOW on hard stops, controlled = 2 (B, C in rack); assessment sees elements at rest at the end of
TELEOP [S score-25]. Rejected with numbers: PARK topping after the trip (low totals exactly 60 s,
zero margin); two trips (same, and splits the top-most-NECTAR guarantee); v1's priced staging drive
leg (replaced by in-place staging, `stage_s` = 6/4/2 s, 0 points); anything entering a flower before
the chime (score-36 penalty note stands — gaps.md line 114 records the G410 contradiction; Q&A item).

## Geometry checks (computed by `analysis/geometry_check.py`; 0 FAIL)

- **Fit:** STOW box 13.2 × 15.7 × 16.5 → inside the 18³ cube [C]; SCOOP overall length 22.9 ≤ 24
  (margin 1.1) with the head clearing the chassis rear face by 0.05 in and its floor plane 0.45 in
  above tiles; PLACE reach R = 21.34 vs cap 23.0 (margin 1.66), bend 43.8° ≥ 30 [C]; pipe-sweep
  sensitivity D = 10.5 keeps margin 1.46 [C/A]. Largest single print 8.57 × 8.40 ≤ bed 10.08 [C/S].
- **Clear at the flower:** plate front edge never crosses the backstop plane (0.04 [C]); floor plane
  23.80 clears the single-extreme worst backstop top 23.75 by 0.05 [C]; lateral aperture clearance
  (3.9 − 3.75)/2 = 0.075 per side, ~0.055 after print play [C/A] — **FLAG tight**, drop-rig test.
  **Known negative:** the double-extreme window (ring +1 AND backstop +1 → top 24.75) rises above the
  floor plane; it can only touch the head if the backstop face also sits field-side of s = +2.07
  (plate edge gives 0.22 in of shield) — measure on the match-day flower (T405) and add a park
  offset; contact during scoring is legal [S match-72]. FLAG.
- **Stack:** seated middle-ring top 3.95 (nom) / 5.37 (figure-read): N1 in volume ✓, N-on-N top
  10.01/11.43 ≤ 21.5 ✓ [C]; drop impacts 124 / 116 in/s, drift ≤ 0.15 in vs bore slack 0.25 [C/A].
- **Moments:** shoulder 5.76 N·m worst, 7.12 needed after two stages at 0.9 vs 12.8 at 4:1 [C]; elbow
  6.27 needed vs 6.4 at 2:1 (share 0.98, LITTLE TO SPARE) [C]; wrist 0.20 needed vs 1.32 [C]; trap and
  blade servos each under 0.03 N·m needed [C, assumed loads]; drive 0.88 N·m vs 3.2 at the wheel, from
  μ 0.8 traction on the front axle at PLACE [C/A]. Speeds: drive 65 rpm of 125 at 12 in/s [A]; shoulder,
  elbow and wrist 15 rpm for 180° in 2 s [A]; trap 9.4 rpm; blade 19.3 rpm of 71.4 [C/A]. Ball masses
  unknown [S gaps #5] → cases 0.0/0.6/1.0 kg [A]; weigh real balls before stage 5 and re-run the script. Ball masses unknown [S gaps #5] →
  cases 0.0/0.6/1.0 kg [A]; weigh real balls before stage 5 and re-run the script.
- **Stability:** CoM margins ≥ +1.36 in at every pose (STOW +3.54/+8.96, SCOOP rear +1.36, PLACE
  worst-cargo front +2.20) [C]; front wheel overhangs the chassis face ~1.3 in [A], inside the
  declared envelope.
- **Flight (computed by `scripts/flight.py`, `flight.json`; drops only, no throws).** Two shots: N1 and
  N2 fall vertically from the lane floor (ball centre 25.6 in, floor plane 23.80 + radius 1.80) through
  the Ø4.0 top ring. At PLACE, aperture centre over the bore (x 140.91 in the flower frame), a drop goes
  in at every drag case, crossing 0.48 of the way across the opening, with no edge touched [C]. It needs
  the release within about ±0.2 in of the bore centre: 1 in field-side misses for every speed (a drop has
  no speed to choose) [C]. Hit rates from `flight.py` with the shared errors: 0.04 low, 0.07 mid, 0.20
  high (the 1.5 in one-sigma stand-off error dominates) [C/A] — **FLAG tight**, bench #4. **Known
  fault, left standing:** the head front reaches 2.16 in past the release point, to x 143.07, and the
  shared `nearest_x` of 142 is exceeded by 1.1 in [C; shared assumption, 2 in off the wall line]. A
  seated 3.6 in ball puts its far face at +1.8 in from the bore, so a stop wall that stops it must reach
  about +2.0 in: no height or place fixes this within the current capture. The coach should decide
  whether `nearest_x` is a rule or an assumption. The staging drop of POLLEN D onto the tiles has no
  target in `flight_shared.json`, so `flight.py` does not check it; geometry_check §5 covers its landing.
- **Routing:** start footprint X [−72, −60], Y [3.5, 16.5] — touches the perimeter wall [S match-35],
  fully own side [S match-34], 8.0 in clear of LZ tape [S match-37]; drop clearance 0.51 ≥ 0.3; drive
  leg start → left FLOWER bore 34.1 in = 1× `drive_s` + `place_s` [C/S].
- **Control timeline:** peaks at exactly 4 during capture (match-51 cap [S match-51]) — any stray ball
  contacted becomes a 5th control; the driver keeps clear of strays. FLAG.

## What the rules don't tell us (and what we do)

- **Post-start handling of preloads** (the A offload): silent; match-90 is the NECTAR analogue → ask
  the coach; the fallback plan (flat 2) needs no new facts. Rules are also silent on robot motion
  during staging beyond the setup limits — minor flag, same question.
- **Middle-ring hole size** [S gaps #3]: assumed to block a low NECTAR so N-on-N stacks; bench #2
  tests it; if wrong, the trip degrades to flat 2 (+ the alt bottom-bonus model's lone-NECTAR case
  [S score-41]).
- **Ball masses** [S gaps #5]: all moments computed per case; measured before stage 5.
- **FLOWER pipe OD / stand-off** [S gaps #9; c nominal 3.0 [A]]: D = 10.0 nominal, 10.5 sensitivity
  still feasible; measure at T405.
- **score-36 vs G410** (gaps.md line 114): we honour score-36 strictly until Q&A resolves it.
- **Team number** is not in the brief: signage (≥ 2 signs, ≥ 6.5 × 2.5 in opaque alliance rectangle
  [S robot-53/60], white unpowered numerals [S robot-64/68]) and device naming `<team>-RC/-DS` [S
  robot-158] are filled at stage 5 — the reviewer's sign FAIL stands until then.

## How it's built

**Printed (Bambu P2S, bed 10.08 in [S printer.json]; ~1225 g assumed total):** head floor plate
(8.57 × 8.40, largest print), 2 sliding panels, blade, blade rail, mouth wedge, deck rack pocket
ring, 4 arm-link halves (2-piece bolted links), shoulder bracket + 4:1 gear housing, elbow gear housing,
deck cradle, chassis plates/brackets, hard-stop blocks. Overhangs ≥ 30° per lab convention; grams in
`concept.json` are assumed. Replicas of scoring elements may shape the drop rig but not construction
[S robot-52].

**Bought:** 4× Core HEX, 4× 90 mm wheels, hex shaft/bushings/collars, 30T + 60T (two pairs: elbow and shoulder), 15 mm
extrusions, Control Hub (4 motor + 6 servo ports — we use 4 + 3), one slim battery [S robot-105], one
switch [S robot-119], fasteners. No gas spring. The team's `parts.csv` is empty — everything is bought, every price "needs
price" [C]; brief-04 (≤ $450 motors+servos+filament) and brief-09 (≤ $350 actuators) are prefer-lines
we cannot verify without prices. **Wiring:** hub 5 V servo ports [S robot-91]; legality ≤ 8 W / ≤ 4 A
stall @6 V [S robot-86/87] — datasheet check or 6 V approved source [S robot-92]; two servos may
share one port [S robot-99]; paralleling small wires to fake a larger gauge is illegal [S robot-141].

**Assembly order:** 1) chassis extrusions, bushings, passive axle, wheels; 2) drive motors, hub,
battery, switch; 3) **head lane first** (floor plate, panels, blade, rail — the riskiest mechanism:
stage 4 builds and tests it alone with printed rings + real balls, gated on the servo rotation range);
4) shoulder tower, two 2:1 stages, motor, hard stops; 5) elbow housing + 2:1 pair + motor; 6) arm-link
halves and the wrist-fork dry-fit (forearm vs head in 3D at STOW/drop poses — CAD must verify the
0.05 in deck clearance, bench item #7); 7) rack rings, cradle, stops; 8) calibration: STOW cube fit,
wedge-capture bench, drop rig, T405 on the match-day flower.

## What's unproven, worst first — and a cheap test for each

1. **Shoulder and elbow hold at PLACE:** worst static moments 5.76 N·m (shoulder, 4:1, share 0.56
   [C]) and 6.27 N·m needed vs 6.4 (elbow, share 0.98 [C]). Test: hang weights at PLACE on the bench,
   watch for drift and gear backlash. If the elbow sags, the fix is a second stage at the elbow too.
2. **N-on-N stack** at ~116 in/s impact is NOT depicted in Figure 10-5 and rests on the gaps #3
   assumption. Test: printed-ring drop rig, ten drops of two NECTARs.
3. **Reverse capture of TWO balls** at ~5 in/s on a 19.1° wedge (friction, bounce, rollback, second
   ball shoving the first). Test: push the robot over two taped balls ten times.
4. **Park accuracy onto the bore:** corridor slack is 0.07 in at the backstop face and ~0.055 per
   side laterally after print play [C]. Test: drop rig with printed ring + deliberate aim error.
5. **Departure/forward-run clearance to abandoned D** (AABB margins ~0.7–1.6 in [C]; corner sweep
   under yaw not sampled). Test: tape the route, roll it out with D in place — any touch re-herds [S
   match-98].
6. **AUTO drop:** D lands ~0.5 in clear of the chassis at ~37 in/s [C] — bounce could put it under
   the robot (control ambiguity). The script does NOT check STOW-over-D: nominal POLLEN D spans Y
   [−0.21, 2.99], top z 2.80; the STOW head occupies world Y [1.73, 10.30] with its stop-wall lip at
   Y [1.73, 1.98] × z [1.80, 3.80] — a ≈ 0.25 in (Y) × 1.0 in (Z) overlap [C hand-computed]. Rule
   adopted: the head must not fold to STOW over a resting D. Fix if the bounce test fails: keep wrist
   z ≥ 7.0 until the head clears the footprint, or move DROP_WRIST_X 6.5 → ≈ 8.0 so D centres at Y ≈
   0.09 (rear edge 1.49, lip margin ≈ 0.24 in); that costs IK R 8.31 / bend ≈ 137° (hand-computed —
   re-run `geometry_check.py` before adopting; deeper reach puts the head tail back over the deck
   region, the same CAD question as bench #7). Test: taped landing band + dry-fold the head over a
   landed ball.
7. **Panel-seam leakage / N2 creep** over its ~0.1 in overhang [C]; plus CAD verification of
   head-vs-deck clearance in STOW/drop poses (wall crown z 3.8 [C]). Test: bench dry-fit through all
   four poses by hand.
8. **Servo rotation range:** REV-41-3334 torque and speed are in motor_specs.csv [S], but its rotation
   range is not; the blade needs 231° at a 1.0 in radius, 270° assumed, else crank-slider. Test: read
   the datasheet before stage 4 prints;
   also resolve the Core HEX part-number collision REV-41-1300 vs REV-14-1300 (Table 12-8) at Q&A.

## Changes after review (v1 → v2.1)

- **Mechanism objection #1** (v1 claimed a ~0.2 in seating corridor; the true field numbers are
  tighter): corrected to the computed values — constant 0.07 in to the backstop plane for every ball
  size, ~0.055 in lateral per side after print play [C] — both now flagged tight with the drop-rig
  test (bench #4) instead of asserted comfortable.
- **Driving objection #1** (v1's ball queue sat over an open tongue gate): eliminated — there is no
  queue. Closed twin panels make a continuous floor; the blade pushes from behind; the trap opens
  only at the drop pose and at PLACE.
- **Hopper / crescent-nest / tongue-gate rejected on packaging math:** v1's open-top hopper needed
  ~9.8 in of head width plus a nest behind the queue, which fought the STOW cube, the deck clearance
  and one-at-a-time-by-timing. The flat lane gives geometric one-at-a-time (3.82 < 5.30 [C]) and
  keeps STOW at 16.5 high inside 18³ [C].
- **Shoulder honesty:** v1's "structure-only 3.20 N·m, spring carries ~70%, margin 3.3×" ignored the
  cargo pair; the computed worst is 5.76 N·m [C] — re-reported; v2.2 sets the shoulder at 4:1 (see Update round).
- **Routing deadlock (match-39 vs match-51):** v1 left its 4th preload resting on a tile, which sat
  awkwardly against "exactly 4 contacts at setup" [S match-39]. v2.1 keeps all 4 on the robot at t0
  (rack + lane) and frees one by the staging drop, then one by the offload — with the legality flag
  and a no-new-facts fallback stated up front.
- **Servo/motor budget:** 4 motors + 3 servos, inside both must-lines [S brief-05/06]; v1's tongue
  gate became the blade pusher with its stroke computed (4.04 in [C]) instead of assumed.
- **Update round (v2.1 → v2.2), after the scripts asked for the job needs and flight:**
  - Shoulder gearing is now 4:1 (two printed 2:1 stages). The gas spring is dropped, since nothing
    in the design is sized to it. The conditional second pair is required. Shoulder needs 7.12 N·m
    at the arm vs 12.8 [C].
  - Servo specs are now from `inventory/motor_specs.csv`; the datasheet gate is down to the rotation
    range. Servo pinions are 1.0 in radius [A].
  - Needs for every motor and servo are worked out in `analysis/needs.py` and written to concept.json.
  - `airborne` is true: flight.json with two drops into the owned FLOWER, and the fault above.
  - `check_concept.py`: 0 problems. `flight.py`: the PLACE drop goes in; the `nearest_x` fault is left
    standing.
