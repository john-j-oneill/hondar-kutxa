# garden-herd: carry-and-place preload magazine robot

## What it does (three sentences)

The robot starts touching the perimeter wall with its 4 preloads seated in an open-top 4-lane magazine on its back,
which is legal because preloads may start in or on the ROBOT (score-11/12). In TELEOP the driver drives about 29 in
(computed) to the open part of our own GARDEN band, parks with the chute mouth past the last staged ball, and one button
drop lets all 4 balls roll down a 12-degree floor and fall from the mouth edge (3.2 in above tile, computed) onto the
tiles against the wall, each at least partially inside the 23 x 2 in band (score-43). It scores nothing else: no HIVE,
no FLOWER, no PARK — that is the strategy (strategies.md play 4); the shared values `herd_to_garden` (`herd_s`
30/20/12 s, `garden_share` 0.4/0.7/0.9) price one full pass of 4 (action_values.json), and this robot replaces the
pushing of that pass with a deterministic drop, so `garden_share` is not consumed by these 4 balls; any later nudges of
loose balls are still priced by it.

## The sketch (two ways to do the hardest job, one chosen)

The hardest job: hold 4 balls through driving and transition, then put all 4 into a 2 in deep band without displacing
the alliance's 4 staged balls — and still be able to drive out afterwards.

- **A. Lane magazine + gravity drop (chosen).** 4 parallel lanes, one ball each, sloped floor, one servo flap across
  the mouth that hangs closed onto a stop ledge; the mouth overhangs the bumper so balls drop onto tiles inside the
  band. The lip is HIGH (floor edge 3.2 in above tile, computed) so the robot can reverse over balls it already placed.
- **B. Plow / herd blade.** No magazine: a printed blade pushes loose balls along the tiles into the band. Cheapest
  robot, but the pushed-ball share is the assumed 0.4–0.9 range (gaps ranges table), direction is uncontrollable, and
  GARDEN points go to the garden's own alliance (score-44) so a bad shove gifts the opponent; it can also knock the
  staged 4 out (score-45). Rejected as the primary mechanism — kept only as the recovery nudge (the low front bumper
  strip, never the high lip).
- **C. Vertical tower dispenser** (considered, rejected): a 4-ball stack feeding one drop point removes the X-alignment
  problem but needs impact-fed indexing (ball drops onto a closing flap, unknown restitution/mass, gaps #5) and a
  ~15 in tower near the 18 in start-cube height. More unproven physics than A's alignment discipline.

An earlier variant of A had a LOW lip (~0.75 in above tile). It was rejected by geometry.py: a lip low enough to give
good band overlap sits at the same height as already-placed balls, so reversing out would scrape them out of the band.
The high lip fixes that; the cost is a longer free fall (3.2 in instead of 0.75 in), whose scatter is unmeasured (risk 3).

## Mechanisms

**Drive (2 motors).** One goBILDA Yellow Jacket 520x-series motor per rear wheel (allowed family, inventory_check.md
1.1/robot-72; exact ratio needs part number), two printed swivel casters front with skateboard wheels (brief-10).
Chassis 14.0 in long, 13.0 in wide, chute overhang 1.6 in — overall 13.0 x 15.6 x 9.5 in envelope (assumed); deck is a
grid of 8 printed plates so every printed part fits the 256 mm P2S bed (computed, geometry.py sec 9). Traction and
ballast: not claimed; test in build.

**Magazine (printed, passive).** Two trough halves bolt together, each carrying 2 lanes at 3.15 in pitch (>= largest
ball 2.95 in = 2.8 + 0.15 assumed variation, gaps #5), channel 3.05 in, floor sloped 12 degrees (assumed) toward the
mouth; outer width 12.90 in (computed). Open top: a volunteer loads 4 balls at setup; nothing feeds during the match.

**Gate (1 servo).** Two printed flap halves on one bought 8 mm shaft (>=358 mm, computed) in four 608 bearing blocks.
The flap hangs from a TOP hinge (Z=6.6 in) down onto a stop ledge at the mouth: the balls' own push (0.1–0.4 kg·cm for
assumed masses 0.05–0.2 kg, computed sec 7; POLLEN mass is unknown, gaps #5) presses it INTO the stop, so it stays
closed with no servo power — also safe in the no-power transition (match-45). One legal rotary servo (robot-86/87 at
6 V; needs datasheet) through a printed crank swings it up-back ~110 degrees to open; folded tip sits at Z=7.76 in,
under the 9.5 in height bound (computed sec 5c).

**Chute lip (high).** The mouth edge sits at Y=-70.4 (1.6 in from the wall face), Z=3.2 above tile: its underside clears
the worst staged/placed-ball top (2.95 in) by 0.25 in, so after a drop the robot reverses OVER its own placed balls
instead of scraping them out (computed sec 5b). The low front bumper strip is the recovery nudge for loose balls
(herding; only when carrying <=3 so control stays <=4, match-51/98) — never the lip.

## Path of a game piece, and jam clearing at each step

1. **Setup load** — volunteer drops 4 preloads into the lanes. Jam: a ball wedges at the mouth → lift it out and reseat
   (setup only, hands allowed).
2. **Lane → chute floor** — gate opens, balls roll down 12 degrees. Jam/stall: friction or a holed-ball catch is
   unproven (gaps #5 hole pattern); driver gives a second short gate pulse and a gentle rock of the robot. A stalled
   lane simply means 3 of 4 placed — degraded, not fatal.
3. **Mouth → tile** — balls leave the mouth edge (Y=-70.4, Z=3.2) and fall ~3.2 in onto tiles against the wall.
   Counted condition: centre Y < -68.6 in; a zero-velocity drop at the mouth still covers 1.8 of the 2 in band depth,
   so backward bounce of up to 1.8 in after landing still counts (computed sec 5). Jam: a ball scatters sideways out of
   the window → after the pass, nudge it back with the bumper strip (step 5).
4. **Tile in GARDEN → scored** at end of TELEOP once everything is at rest (score-26/56). No mechanism; driver stops
   early and waits.
5. **Recovery nudge (only if needed)** — loose ball outside the band: robot (magazine empty or <=3) nudges it back with
   the low bumper strip. Never push toward the far end of the band or the opponent's garden (score-44); never more than
   4 controlled at once (match-51). Hands are not allowed in the match — every jam is cleared by the robot or accepted.

## One scoring cycle

**Driver by hand:** drive from the start position to the garden window (~29 in, computed; tile seams every 24 in as
visual guides), straighten, park so the chute's left edge sits about 0.8–1.0 in past the last staged ball (computed
tolerance +/-0.63 in worst case, +/-0.89 nominal), press the gate button, reverse out over the placed balls. Repeat per
pass; supply here is the 4 preloads, so one pass empties the magazine.
**Software:** speed-capped tank drive; one debounced button = swing flap open ~1 s then release it (flap hangs back onto
its stop ledge, no power held), with a timeout guard; gate closed and drive neutral at match end; nothing autonomous,
no powered movement in the transition (match-45).

## AUTO and end-of-match plan

AUTO (30 s, score-02): drive off the perimeter wall — that earns LEAVE once (score-48/46, `leave_s` 8/5/3 shared);
carry all 4 through the 8 s transition untouched (control = 4, exactly the cap, match-51). Optional: use remaining AUTO
to reposition field-side of our garden corner. End of TELEOP: stop driving with time to spare so all balls are at rest
before the assessment (score-26/22); then stay clear of both gardens. PARK is skipped by strategy choice
(strategies.md play 4); `teleop_park_pts` exists in the shared values if the coach revisits that.

## Geometry checks (script: analysis/geometry.py, run it — all PASS, exit 0)

- Envelope 13.0 x 15.6 x 9.5 in (assumed; L = chassis 14.0 + overhang 1.6) fits the 18x18x18 start cube
  [robot-13/14/15] and the post-start 18x24x29 volume [robot-20/21/22]; nothing protrudes at setup (preloads inside).
- Staged row (field-76, score-14) ends at X = -60.8 nominal / -60.2 worst (4 x 2.95); open centre window for placed
  balls: 11.6 in nominal / 11.0 in worst (computed sec 2). Placed row centre span 9.45 in fits both.
- Park tolerance on the chute lip's left edge: 1.25 in worst / 1.77 in nominal wide window (computed sec 4) — the
  binding number for driver practice.
- Drop chain: mouth at Y=-70.4, Z=3.2; zero-velocity drop covers >=1.8 of the 2 in band; backward bounce room 1.8 in;
  lip underside clears worst staged/placed-ball top by 0.25 in (computed sec 5).
- Control: 4 carried = exactly max_control [match-51]; nudge rule keeps it <=4 (computed sec 6).
- Printed parts: all <=256 mm on any axis (computed sec 9); total ~1.42 kg assumed filament (brief-11: check price).
- Route never passes under the HIVE frame, so the 28 in under-frame assumption (gaps #10) does not apply (sec 8).

## How it's built

**Printed (P2S, brief-07/08):** deck plates x8, rail segments x4, trough halves x2, flap halves x2, crank/hubs, shaft
clamps, caster forks x2, motor mounts x2, bearing blocks x4, bumper segments x2 — full list with bed-checked boxes in
concept.json / geometry.py sec 9; ~1.42 kg assumed. **Bought:** 2 motors, 1 servo (datasheet first), 2 traction wheels,
8 mm shaft, 4x 608 bearings, 2 skateboard wheels, REV-31-1595 hub, 1 battery + 1 switch from the legal tables,
fasteners, fuse/connectors, and 4 practice am-5851 balls (gaps #5). All prices: needs price.
**Assembly order:** (1) print everything and run the gym strip test (tape 23x2 in on tiles, real balls) before buying
the servo; (2) chassis: deck + rails + motor mounts + casters; (3) magazine: bolt trough halves, set 12 degrees,
mount shaft/bearing blocks/flaps/crank/servo; (4) electronics: hub, battery, switch, fuse — 2 motors on one port pair,
servo on a servo port (robot-97/98); (5) software: drive cap + gate pulse; (6) practice approach-and-drop.

## What's unproven, worst first (each with a cheap test)

1. **X-parking tolerance +/-0.63 in (worst case) for rookie drivers, no vision.** Test: taped strip + printed lip
   reference on gym tiles, 20 approach-and-drop trials; count drops fully in the open window and not touching the
   simulated staged row. This is strategies.md's own cheapest test, aimed at the number that binds this design.
2. **Staged-row length variance** (score-14 "some minor variance"; assumed <= 4 x d_max). A longer real row shrinks the
   window. Test: measure the staged line on a real field before the season; if long, plan drops of 3 and nudge the 4th.
3. **Drop scatter/bounce from the high lip** — 3.2 in free fall, restitution unknown (gaps #5/#8 family). Backward room
   is 1.8 in (computed) but sideways scatter is unmeasured. Test: drop 10 real balls from mouth height at a taped wall,
   measure spread.
4. **Feed reliability on the 12 degree printed floor** (friction, holed-ball catching). Test: tilt rig, 20 rolls, count
   stalls; fix by polishing the floor or raising the slope (parametric in CAD).
5. **Flap staying closed on its stop through driving bumps** with unknown ball mass (gravity closure assumes balls push
   it INTO the stop, not over it). Test: carry 4 over gym-floor obstacles; any escape → deepen the stop ledge.
6. **Servo legality and voltage**: confirm robot-86/87 at 6 V from the datasheet before buying, and whether it runs on
   the hub's 5 V servo rail (robot-91/92) or needs a 6 V servo power device.
7. **Real garden position vs field.md** (marked "~", tile-seam defined, field-21). Test: tape the band at the venue;
   keep the drop target as an adjustable practice reference (gaps.md guidance).
