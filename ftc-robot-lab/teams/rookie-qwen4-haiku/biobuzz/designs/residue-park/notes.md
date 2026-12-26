# notes.md — residue-park designer's reasoning (not for reviewers)

Written at stage 2. Sources I read: the residue-park section of `designs/strategies.md` (only that section; while extracting it, the first lines of the neighbouring play 3 appeared in terminal output — nothing from it was used or influenced this design), `brief.jsonl`, `coach_notes.md`, `action_values.json`, `match_model.md` values, `games/biobuzz/{field.md,gaps.md,limits.json,facts/*.jsonl}`, the starter-kit CSV, `inventory_check.md` (stage 1B, team file — its legality tables are cited), `printer.json`. I did not open any `scorecard.md`, any other concept folder, or any review. (The rev-2 addendum at the bottom was written after the kill round; only then did I read the three reviews in `reviews/`, and only to map their findings.)

## How the strategy decomposed into mechanisms

The strategy asks for exactly five things: fit the start cube with 4 pre-loads in contact (match-39, score-10/11); leave the wall and stop in AUTO; fire 4 balls through a 20×14 slanted opening ~3.75 ft away; park ≥partially in the zone and hold; never touch a FLOWER or drive under the hive. That maps to: chassis + casters (fit, wall departure), a gravity magazine sized for exactly 4 balls (the "in or on the ROBOT" storage), a twin-flywheel launcher at true mouth height (the only scoring mechanism), two servos (elevation, gate), and nothing else. No intake, no FLOWER tooling, no NECTAR path, no vision.

Key derivations, all in `analysis/geometry_check.py` (re-run it after any dimension change):

- Mouth plane from field.md state table: lower edge Z=53.5 at Y≈−19, upper Z=65.6 at Y≈−12 (14×cos30 = 12.1 vertical span; 14×sin30 = 7 Y-tilt). Centre target (Y −15.5, Z 59.6).
- Launch spot: hive centre X=−12.75 (field-41); ~4 ft out is Y≈−64 to −67. **match_model.md says −67; I moved it to −64** because a 15 in robot centred at −67 has its rear face 2.5 in through the −Y wall (wall at Y=−72, derived from the GARDEN strip extent in field.md). At −64 the rear is 0.5 in off. This is an unattended decision a reviewer may reject — it changes the trajectory numbers by <1% but it is the kind of thing that should be argued, not assumed.
- Start example in the sketch: cube centre (−30, −63), rear face on the wall [A]. Arbitrary but legal-looking: outside the zone (match-37), ≥31 in from flowers (match-36 via geometry_check section 4), 17.3 in from the launch spot so the AUTO story is coherent.
- No-drag parabola to the mouth centre gives θ*=70° at 219.5 in/s; that number is a REQUIREMENT, never a claim. The script also prints the ±4% speed band and the 64.5..75.5° trim window — those are the numbers the bench tests must chase.
- Rim gap: centres 4.0 in [A] minus 2×1.77 in wheel radius = 0.457 in [C]. The 4.0 in came from "two 90 mm wheels with a small gap", not from any datasheet; the 60T pair was then chosen because ~4.0 in centres need big pitch diameters (a 30T pair would give ~2 in and overlap the rims). Gear module is unknown, so CENTRES is a script parameter — measure day one, adjust, re-run.

## Rejected options (and why)

1. **4WD on a 400 mm through-shaft (REV-41-1362-PK4).** Four driven wheels would need the shaft across the full width; motor+gearbox stack lengths are absent from the workspace, so any layout is [A], but that one pushes width to ~17.5–18 in — at or through the 18 in cube limit with zero margin. Rejected for margin, and because brief-10 wants few shafts/bearings. The chosen 2-drive + 2-caster layout keeps ≥4 in of slack on the 13 in width claim; if day-one measurements show the bundles are shorter than feared, 4WD is still on the table (kit has 3 HD Hex bundles; motor limit 4).
2. **Second Core Hex for the flywheels.** Uses the freed motor slot for nothing and doubles the cost against brief-09 ($350 wish). One motor + a meshed 60T pair counter-rotates both wheels. The 4th motor slot is deliberately left FREE as fallback headroom if the single-motor launcher fails its bench test (add a second motor, or fall back to a simpler single-wheel design) — brief-12 says don't cut motors; nothing here cuts anything.
3. **Skateboard 608 bearings** (the usual "cheap skateboard bearings if possible" from brief-10). Rejected: 8 mm bore vs the kit's 5 mm hex shafts. Kit through-bore bearings (REV-41-1326-PK12) ×4 + printed blocks instead. brief-10 said "if possible" — it is not, and that is documented here rather than silently ignored.
4. **Camera aiming.** AprilTags move with the hive and swap height/side at each TIP (gaps #11), the rookie team has no vision experience budgeted in 4–5 practices (brief-03), and the strategy only needs one fixed launch spot on a centreline. Aim = geometry + driver marks. If a tag pose ever becomes reliable, aiming is a software upgrade, not a redesign.
5. **AUTO PARK.** The strategy fixes AUTO as "drives off the wall and stops". Also, at pessimistic shared values leave+park+hold needs 38 s in a 30 s AUTO (the action_values.json park_auto note says exactly this). Not attempted; flagged in concept.md as a coach decision so nobody thinks it was forgotten.
6. **Powered feeder / intake for the magazine.** Gravity + pawl is fewer parts, nothing to jam at the hive end, and no powered movement anywhere near the transition lockout or the wall. The cost is ball-size sensitivity (±0.15 in on Ø2.8) — accepted, tested with the real balls first (gaps #5 "buy the real balls").
7. **Shooting in AUTO.** Rejected: a TIP flips the up CELL (launch spot moves, alliance loses its free 6 CELL points per gaps #2/cell_free_given_up), and residue assessed at end of match doesn't care when the ball landed. The strategy says leave and stop; so do I.

## Habits check

Skid steer and a twin-wheel flywheel launcher are the FTC defaults — I did not look at any vendor starter robot or remember-a-robot, but these choices are mostly habit, and I say so plainly. What is NOT default here: (a) one motor gear-coupled to both flywheels (saves a slot, costs a day-one gear measurement), (b) the magazine as a passive 58° gravity channel metered by a positional servo instead of a driven feeder, (c) the whole robot deliberately built around ONE unproven number (muzzle speed) with every other mechanism passive. If reviewers want the habit option (two flywheel motors), the fallback is pre-decided above.

## What worries me, worst first

1. The concept's entire score path runs through one unknown: do balls even stay in a 30°-leaned 12 in-deep CELL (gaps #8)? If they bounce out, residue = 0 and the robot is a LEAVE+PARK floor bot, which brief-02 rejects as sufficient. The ~20-shot mock-CELL test is cheap and kills the concept early — that is the point of doing it first.
2. Muzzle speed: ~219.5 in/s is a requirement with no datasheet behind the Core Hex; ball mass unknown (gaps #5) means even a motor that spins to ~1183 rim RPM free might sag badly under feed. Bench test must measure loaded RPM, not free RPM.
3. One-shot supply with no recovery path: a bounced ball is gone. This is the strategy's own weakness (strategies.md says so); the robot changes nothing about it. Worth restating at review so nobody blames the mechanism.
4. LOADING ZONE is unprotectable (gaps #4, manual silent) — an opponent can crowd us out while we hold. Not modelled anywhere; accepted per strategy.
5. Width claim 13 in vs bundle stack reality. If per-side stack > ~6.5 in the relayout grows width toward 14 — still legal, but the sketch and sizing numbers change; script re-run required.
6. Servo legality is spec-based with no datasheet in the workspace (robot-86/87), and the hub rail is 5 V while servos are often rated 6–8.4 V (robot-91). Day-one vendor-page check; fallback candidates are the Table 12-2 examples with published specs. I refused to fill any servo spec from memory.
7. The mouth is modelled as a rectangle in the crossing script but the CELL outline is five-sided — corners slightly generous; the 5.5 in slant margin is the buffer. If someone builds the mock CELL, build it to the measured opening, not my rectangle.

## Unattended decisions a reviewer may overturn

- Launch spot −64 instead of match_model's −67 (wall clash; see derivation above).
- Example start position in the sketch (−30, −63) — purely illustrative.
- Single-motor gear-coupled flywheels; 4th motor slot reserved.
- SPARKmini left out entirely: 3 motors fit one hub port pair (robot-98) and 2 servos one servo port (robot-99), so no extra device is needed.
- Gate/elevation as positional servos with software presets, no mechanical detents — assumed legal as-is; travel-range check day one.

## Stage-5 handover notes

- `analysis/geometry_check.py` prints every [C] number quoted in concept.md; re-run it after ANY change (CENTRES, launch spot, wheel diameter, ball size).
- `analysis/make_sketch.py` regenerates sketch.svg from the same constants and audits label overlap itself (79 boxes after rev 2). Edit constants there, not the SVG.
- If day one shows the Core Hex SDK exposes its internal rotation sensor, upgrade the spin-up interlock from a dwell timer to a real RPM gate — I did NOT assume it exists (no datasheet in workspace).
- Ball purchase (am-5851, 8+) is prerequisite for risks 1–3; order before printing anything launcher-related.

## Rev 2 (after the kill round)

What changed and why, on top of the stage-2 text above. I read the three reviews in `reviews/` (mechanism, driving, rules) and mapped every finding to either a concept.md change or an open item with a cheap test; the map is the "Changes after review" appendix in concept.md. Files touched: `concept.json`, `concept.md`, `analysis/geometry_check.py` (rewritten), `analysis/make_sketch.py` (rewritten), `sketch.svg` (regenerated).

**Rejected model: wheels stacked in the tilt plane.** Rev 1 placed the twin flywheels one behind the other along â. With a 58° tilted magazine that put the rear rim 1.46 in above the channel floor line, which forced an impossible "floor starts 3.5 in up-axis" relief and still left the front reach at 2.7 vs a 4.7 limit. Rev 2 mounts them **side by side along X̂**: both rims sit at the same height in the side view (which is why the sketch can honestly show one wheel circle), the rim gap stays 0.457 < min ball Ø2.65, and the whole containment problem collapses to plan-view margins. Side-by-side twin wheels remain an FTC default habit — I say so plainly again; it is also the only layout that makes the side view truthful.

**Rigid carriage tilt law.** Rev 1 implied the channel stayed at 58° while the launch angle varied, which a single servo cannot do without extra linkage. With one rigid body the tilt is forced: α(θ) = 58° + (70° − θ). This looks like a regression (flatter feed at higher presets) but the grid search showed it is fine: worst α = 52.5°, still 7.5° above the 45° gravity-feed floor, so feed cannot stall at any preset — that closes mechanism review #3 without adding an actuator or a linkage.

**Pivot search.** P = (−2.25, 5.25) local, found by 0.25 in grid search on worst-case containment over the 64.5..75.5° sweep. It is only as good as two [A] inputs: the module box depth (~5.2 in) and cap crown Z 17.0. If day-one measurements move either, re-run geometry_check section 4 before printing anything.

**Muzzle at local +4.0 / Z 5.2.** The front-face crossing heights (Z 12.3/14.4/17.9 over the window) clear the module top (7.8) by ≥ 3.0 in, and wheel+guard bottom lands at Z 3.20 vs deck 3.0 → 0.20 margin. Z 5.0 would give a 0.0 margin — rejected for exactly that reason.

**Cap crown 16.9 → 17.0.** The old value cleared the channel ceiling corner by 0.02 in, i.e. inside print tolerance; 17.0 gives 0.12. The cap profile itself (convex, slopes ≥ 50° so a landed ball rolls off — G407) is left as a stage-4/5 CAD item, not a concept claim.

**'Hive moved' procedure.** Not an abort of the match plan: stop firing, realign on event-visible refs, resume or park. Rationale: gaps #1 says the first TIP lands around ≈ 4 POLLEN scored — i.e. around our own volley — and score-24 means residue is assessed after rest at match end, so balls already in the CELL keep scoring even if it flips later. Keeping the launcher enabled through a TIP risks G417 exposure for no gain; locking it out costs nothing and keeps the banked residue path intact.

**What did NOT change:** 3 motors + 2 servos (brief-05/06), gravity feed with servo pawl, one-shot supply (no recovery path — strategy's own weakness), AUTO = leave-and-stop, no vision, no AUTO PARK. The scoring plan is untouched; only the mechanism details, jam handling, driver interface and citations moved.

**Sketch.** Rev 2 draws the magazine at true 58° tilt with both sweep extremes dashed about the pivot crosshair, the module envelope and front-face plane, and exactly 4 balls in the magazine (rev 1 drew 5 — an internal inconsistency with match-51, fixed). Label audit passes clean: 79 boxes, no overlaps; SVG validated well-formed via `xml.dom.minidom`. Regenerate with `python3 analysis/make_sketch.py` after any constant change.

**Citation hygiene.** Fixed while editing: servo-port limit is robot-99 (2 servos per port), not the "robot-97–101" range rev 1 cited; R402/R403 sign content rules DO exist (manual p. 127 — alliance-colour rectangle ≥ 6.5 × 2.5 in plus team number) and are now cited instead of listed as "not located"; an unsupported [S] citation for brake-hold behaviour was demoted to [A] pending the bench test. Everything quoted in concept.md rev 2 traces to a fact id, a manual page, the kit CSV, the script output, or an explicit [A].

## Rev 3 (stage-2 fix round, reasoning)

- Ran `analysis/needs.py` and `scripts/check_concept.py` first. The Core Hex launcher failed on paper: 125 rpm free at its output against 1183 rpm needed, at ratio 1. A speed-up stage would need extra gears in a fixed geometry, so I swapped to the REV-41-1600 with one 3:1 cartridge (2071 rpm free). The cartridge ratio is from `inventory/placeholders.md` (84/29); the 5:1 (68/13) is from `dimensions.csv`. Check the 3:1 ratio on the box on day one.
- Drive: 15.15:1 (two cartridges) so a full traction push still has torque at stall. The cruise speed (4 ft/s) and the mass (6 kg) and grip coefficient (0.8) are my assumptions, not workspace facts. Gearbox losses are not in the workspace, so the numbers are upper bounds.
- Elevation: I considered (a) a counterweight (about 1 kg, too heavy), (b) moving pivot P toward the centre of mass (blocked: the flywheel motor body sits in the way, and the containment search fixes P), (c) a Core Hex on the pivot (no position control), and (d) a 3:1 gear train. (d) was chosen. The gear module is unknown, so the 45T gear's size is an assumption to measure.
- Flight: at 219.5 in/s (no drag) the flight with the POLLEN drag range misses at the design preset. 236 in/s passes the middle drag only. I did not find any preset where one speed passes all three drag cases. This stays a standing fault and is stated in concept.md.
- Core Hex wiring, sketch labels and the no-drag geometry text were updated; the rest of the design is unchanged.
- Not reasoned from memory of the game; all numbers are from the workspace or marked assumed.

## Rev 4 (layout fault round, reasoning)

- The layout found five faults. The flywheel fault was real: a 2.8 in ball cannot sit in a 0.46 in rim gap at axle height. The ball rests on top, so the wheel centres are 2.46 in behind the nip (Y 3.16, Z 2.89). I kept the nip and the muzzle where they were, so the flight results do not change.
- The 60T gears could not mesh at 4.0 in centres, and one idler (a chain of three gears) turns both flywheels the same way, which is wrong for the ball. The cleanest fix was one motor per flywheel: 4 motors (the brief's limit), one more UltraPlanetary kit (needs price). The concept's motors and the parts list are updated.
- The hex stub is gone; the wheel sits on the boss. The drive is 12.99 in wide without it.
- The pivot moved to (−0.75, 4.5) because the module moved and the old pivot gave 0.16 in at the top, below the 0.2 in target. A pivot further back would clear the launcher motors but fails the containment target; I chose the searched point and put the servo behind it, between the motors' ends.
- The servo, pinion and gear are on the gear plane at lateral 0.92 in; the pivot is two stubs, not an axle, because an axle through the pivot would pass through the launcher motors.
- Park moved 0.5 in to clear the wall. The magazine is one length (12.4 in) with a 2.4 in relief at the nip.
- Gear modules, cartridge ratios, masses and the cruise speed are assumed or to check on day one, as before. Nothing about other teams, scorecards or the game was used.

