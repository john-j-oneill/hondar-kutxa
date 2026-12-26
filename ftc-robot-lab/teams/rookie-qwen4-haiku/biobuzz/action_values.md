# BIOBUZZ shared action values — team rookie (stage 2, SHARED-VALUES mode)

One set of low/mid/high values for every scoring action in the game, so all
concepts are judged alike and no designer's own speed or accuracy claims enter
the stage. Lives in `action_values.json`; this file says where every value
comes from and what was decided while building it (unattended run: decisions
recorded here, nothing asked).

**How concepts use it.** `action_values.json` has no `plan`, so
`scripts/match_model.py` cannot run it directly. A concept model copies the
parameter entries it needs (values unchanged) and references the parameter
names in its `seconds`/`points` expressions; the script then decides. The
flower+garden family harness `scratch/av_harness_flower_garden.json` shows the
pattern.

**Averages.** Every points total built from these values is an average over
many matches played that way. `"low"` is the pessimistic case: time parameters
hold their LARGEST seconds, rates their smallest.

**Neutrality.** Values were fixed before reading any concept's plan and do not
favour any strategy in `designs/strategies.md` (read as context only). Where
`gaps.md` hands a range to every team, it is used exactly as given:
`first_tip_pollen` 15/8/4 and `later_tip_pollen` 21/12/7 (gap #1),
`garden_share` 0.4/0.7/0.9 (ranges table), `flower_capacity` 5/7/9 (gap #7
"Until then", read from Figure 10-5). No value here depends on which concept a
team picks.

## The actions and their values

| Action | Period | Points (average) | Seconds low/mid/high | Origin of the numbers |
|---|---|---|---|---|
| `leave_wall` | auto, once | `auto_leave_pts` = 3 (sourced: score-48, condition score-46, assessed score-27) | `leave_s` 8/5/3 | kept from both stage 1 models; rookie-driver assumption |
| `park_auto` | auto, once | `auto_park_pts` = 5 (sourced: score-49, zone score-47/match-109-111, assessed score-27) | `park_s + hold_s` 30/19/10 | points new (PARK in AUTO was left out of stage 1); times kept from the simple model |
| `park_teleop` | driver, once | `teleop_park_pts` = 5 (sourced: score-50, assessed score-28) | `park_s + hold_s` 30/19/10 | kept from the simple model so its 8-point total is reproducible |
| `launch_cycle` | driver, repeatable | `tips_k*tip_pts`, tip = 20 (sourced: score-51/52, conditions score-31/32, match-67) | one cycle `collect_s+drive_s+align_s+score_s+return_s` 50/38/23; template prices `n_cycles` | all kept from stage 1's full model, verbatim including the `plan_template` let chain |
| `cell_residue` | end state | `remaining*cell_left_pts`, 2/element (sourced: score-53/34/24) | 0 (no time of its own) | kept from stage 1; `remaining` comes from the launch template |
| `cell_free_given_up` | accounting | `-min(tips_k,1)*cell_free_pts`, −6 once (sourced: score-16 × score-53) | 0 | kept from stage 1 |
| `place_in_flower` | driver, last 60 s | `min(max_control, flower_capacity)*flower_pts`, 2/element (sourced: score-55/39/35/37, match-70; window score-36/score-21, assessed score-25) | `collect_s+drive_s+place_s` 46/29/17 | points new; `collect_s`/`drive_s` kept; `place_s` 20/12/6 new assumed; `flower_capacity` from gaps #7 |
| `bottom_bonus` | end state | `bottom_bonus_pts` = 5 (sourced: score-54/38, labels score-40/41) | 0 (no time of its own) | new; gaps #3 trade-off noted in the action |
| `herd_to_garden` | driver, repeatable | `garden_share*max_control*garden_pts`, 1/element (sourced: score-56/43/44/26) | `herd_s` 30/20/12 | points new; `garden_share` from the gaps ranges table; `herd_s` new assumed |

Supporting parameters: `max_control` = 4 (sourced: match-51/G407, match-98 —
herding counts as control), `supply` = 20 (sourced counts: score-10 pre-loads +
score-06/07 FLOWER POLLEN; GARDEN POLLEN deliberately excluded so the alliance
keeps its free points), `teleop_s` = 120 (sourced: score-04; the 8 s transition
score-03 is excluded from every plan — no powered movement in it, match-45/G403),
`hit_rate` 0.5/0.75/0.9 and `max_trips` = 5 (kept from stage 1).

## Where each value comes from

- **Sourced point values** — every points parameter cites its fact ids in
  `action_values.json` (Table 10-2 pp. 88–89 for score-48…56; Section 3/10
  facts for conditions and assessment times). Nothing about points is assumed.
- **gaps.md ranges, verbatim** — `first_tip_pollen`, `later_tip_pollen`
  (gap #1), `garden_share` (ranges table), `flower_capacity` (gap #7). These
  are the same for every team and are not negotiable per concept.
- **Kept from stage 1, unchanged** — all cycle times (`collect_s`, `drive_s`,
  `align_s`, `score_s`, `return_s`, `leave_s`), `park_s`, `hold_s`, `hit_rate`,
  `max_trips`, and every sourced value. Verified programmatically: each stage 1
  parameter matches the shared table in value and status, and re-running both
  stage 1 models through the script reproduces their totals exactly
  (11/19/57 and 8/8/8).
- **New assumed times** — only `place_s` 20/12/6 and `herd_s` 30/20/12, for
  actions stage 1 never priced. Both are rookie-calibrated (brief-01; coach:
  assume rookie drivers, no real-field testing) and grounded in field.md /
  scored geometry: the FLOWER top opening is 4.0 in across at 21.5 in height
  with a 1.25 in backstop and ~0.2 in side clearance for a 3.6 in NECTAR
  (field-52/53/59/61/62, score-107; gaps #7), and the GARDEN strip is 2 in deep
  × 23 in long (score-103/104) with push legs of 4.0–12.2 ft from the hive
  launch spots. Pessimistic cases include missed drops and balls escaping
  control; that unreliability is also why gaps.md hands out `garden_share`.

## Decisions recorded (unattended run)

1. **No FLOWER-ownership contest rate.** gaps #4 is silent on contests and no
   shared range exists, so ownership stays a binary execution condition — the
   stage 1 precedent (LEAVE/PARK/residue are deterministic; only per-ball
   `hit_rate` is probabilised). Inventing a probability would favour whichever
   concept happened to guess it. The contest is flagged as the top unmodelled
   risk; each concept analysis must book its own ownership plan.
2. **GARDEN free-point give-up not parameterised.** Herding near own GARDEN can
   dislodge its staged 4 POLLEN (score-45), costing the alliance 4 free points
   (score-08 × score-56) — but that depends on the plan, has no gaps range, and
   stage 1 kept GARDEN free points in narrative only. Concepts doing it must
   book the risk themselves.
3. **No `flower_open_s` parameter.** The 60 s rule (score-36, score-21,
   match-57) is a constraint on *when*, not an input to seconds or points; a
   parameter that never enters an expression would trip the script's NOT USED
   check. It lives in `place_in_flower`'s when/limits with fact ids instead.
4. **AUTO timing finding.** At pessimistic times, a separate `leave_wall`
   (8 s) plus `park_auto` (20 + 10 = 30 s) is 38 s — OVER the 30 s AUTO. The
   drive to the zone normally leaves the wall anyway, so one combined move can
   earn LEAVE and PARK AUTO together if the robot ends not touching the wall;
   mid (19 s) and high (10 s) fit either way. Any concept claiming both must
   show it fits.
5. **`bottom_bonus` and `cell_residue` have no time of their own** — they are
   end states, booked like stage 1's residue step. The harness books the bonus
   unconditionally as a diagnostic; concepts must book it only on trips that
   actually leave a qualifying bottom NECTAR (score-54/38).
6. **`herd_to_garden` prices one full pass of 4 controlled balls**
   (`garden_share*max_control*garden_pts`). A concept with fewer balls per pass
   scales `max_control` down and says so. Pushing towards the *opponent's*
   GARDEN gifts them points (score-44) — noted in the action, not modelled.
7. **`place_in_flower` seconds include `collect_s`** (gathering staged POLLEN
   from a FLOWER bottom, allowed by match-71/G418). A concept running only its
   4 pre-loads drops `collect_s` and says so.

## Scoring facts not priced here

- **Ranking points** score-57…70 (SWARM/POLLINATOR RPs and thresholds) and
  advancement score-84…102: the coach scoped this work to match points only.
- **Fouls and cards** score-71…82: fouls credit the opponent, not our robot;
  not modelled. The one foul that bounds an action (early NECTAR entry,
  MAJOR FOUL per element, match-58) is cited inside `place_in_flower`.
- **score-03** (8 s transition): excluded from all plans — no powered movement
  allowed in it (match-45/G403); stage 1 precedent.
- **score-20** (1 NECTAR enterable per TIP) and **score-22** (TIPS count until
  rest at MATCH end): context for ownership and timing; they change no shared
  value, and a concept combining tips with FLOWER claims must account for them.
- **Setup facts** score-01, 09, 11–15, 17, 18 (alliance size, pre-load and
  NECTAR placement): no independent scoring arithmetic.
- **Free alliance points, listed separately and never credited to the robot:**
  GARDEN 4 POLLEN × 1 = 4 (score-08/09 × score-56), and 3 NECTAR staged in the
  up CELL × 2 = 6 (score-16 × score-53). `cell_free_given_up` subtracts the 6
  only when at least one TIP happens (the staged NECTAR then leave the up CELL
  and are not assumed back anywhere — gaps #2). If no TIP happens the alliance
  keeps both; stage 1 accounting, kept.

## Partner assumption

The partner robot does nothing in every value here. None of the nine actions
needs the partner to score at all. Results that depend on others, not on the
partner: FLOWER ownership is contested by the *opponent* (score-39, gaps #4),
the LOADING ZONE is unprotected (gaps #4), and win/RP outcomes are alliance-
level (out of scope). A concept whose plan silently needs a partner to hold
pieces, block, or score must say so in its own analysis.

## Validation (all run this session, all exit 0)

| Run | Command | Result |
|---|---|---|
| stage 1 full model | `python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/match_model.json` | PASS; totals **11.0 / 19.0 / 57.0** — reproduces stage 1 exactly, so kept values are right. Top swings: `first_tip_pollen` 8.0, then `hit_rate` 7.6 |
| stage 1 simple model | `python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/match_model_simple.json` | PASS; totals **8.0 / 8.0 / 8.0** — the baseline every concept must beat |
| flower+garden family harness | `python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/scratch/av_harness_flower_garden.json` | PASS; driver 106/69/41 of 120 s used; totals **19.2 / 21.6 / 23.2**; top swing `garden_share` 4.0. Time parameters show zero swing in a fixed-step family with slack — time only binds through cycle counts (`launch_cycle`) or feasibility |
| full-table checker | `python3 teams/rookie-qwen4-haiku/biobuzz/scratch/check_action_values.py` | PASS; 28 parameters, 9 actions; parameter rules identical to the script's own; every seconds/points expression (including the launch template's let chain) evaluates under `match_model.calc` in low/mid/high; `match_model.unused()` on a synthetic one-step-per-action plan returns empty — no dead weight |
| value-preservation diff | programmatic compare of every stage 1 parameter against the shared table | all values and statuses identical |

## What matters most (from the re-runs)

1. **`first_tip_pollen`** (gaps #1) — swing 8.0 points on the full model's
   middle case, the largest of any parameter; `hit_rate` close behind at 7.6.
   Cheap test: practice launches into the up CELL and count how many balls the
   first TIP actually needs versus later ones — that is exactly what gaps #1
   asks for, and it needs no field hardware beyond a launcher.
2. **FLOWER ownership** — unpriced by design (decision 1); it decides whether
   `place_in_flower` and `bottom_bonus` pay at all. Cheap test: two practice
   robots place NECTAR in the same FLOWER within the last-60 s window and see
   which alliance the volunteers award (score-39), or ask the Q&A forum.
3. **Driver-time feasibility** — zero swing inside a family, but it decides
   how many cycles fit: at pessimistic times a cycle is 50 s, so only 2 fit
   (template caps at `min(floor(120/50), 5)`). Cheap test: time one full
   collect→drive→align→score→return cycle in practice.

## Flight and pieces (added for the flight and piece checks)

- **`flight_shared.json`** holds the flight values that concept shots use: POLLEN and NECTAR (the only scoring elements that can be in the air), and two targets, the upward CELL and the FLOWER top ring. Each target is given in one frame: x grows away from a robot on the audience side with its back at the audience wall. The far-side CELL and FLOWER are the same numbers mirrored. Diameters are the nominal 2.8 and 3.6 in. from the field facts, +/- 0.15 in. (gaps.md #5). Mass and drag are not in the manual, so they are assumed wide ranges. Launch and aim errors are rookie-team values with low as the bad case. Obstacles are only the FLOWER backstop, because the CELL rim and roof, the HIVE frame and the FLOWER pipes are not given (gaps.md #6, #8, #10). A launch into a CELL can only be checked for a planned speed that goes in; the test in scratch confirmed the CELL is reachable at about 50 degrees.
- **`pieces`** in `match_model.json`: the plan uses POLLEN only. 4 come pre-loaded with each robot (sourced, field-78). The 16 staged in the FLOWERS (field-75) are assumed, because the other alliance may take them (gaps.md #4). The 3 NECTAR in the upward CELL (field-79) count toward the first TIP but the plan never picks them up, so they are listed with `used` 0. Spilled balls after a TIP are not counted (gaps.md #2). `match_model_simple.json` uses only its 4 pre-loaded POLLEN, held all match (sourced).
- Neither change alters any value already in the models: a check against the files before this step found every existing key identical.

## Added in the concept update (stage 2 concept mode)

- `turn_s` (assumed, 3 / 2 / 1 s per 180° turn, rookie-calibrated, no heading sensor). Used by `turn_pair`
  (`2*turn_s`, time only) in hive-tips' trips. The stage 1 `launch_cycle` template has no turns and is unchanged.
- `repark_s` (assumed, 12 / 8 / 5 s, a drive around the hive to the other side after a TIP, gaps.md #2). Used by
  `repark_after_tip` (time only, charged once and only when a TIP happens). A concept that re-parks reserves it in
  its cycle time.
- Concept-specific `preloads` (4, sourced field-78), `trips` and `nectar_per_trip` (design counts, assumed) are local
  to each concept's model and are not shared values.
- `hit_rate` is still the shared 0.5 / 0.75 / 0.9. Concept models use the flight.py rate for their own shot as the
  main case and run the shared rate as a labelled second result (`match_model_shared_hit.json`).
