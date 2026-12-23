# Points by concept: rookie team, BIOBUZZ

**Every total is an average over many matches, not a score one match could have.** Success chances are multiplied into the points. All times and success rates are **assumed**; point values and limits are **sourced** (fact ids in `../action_values.json`). The partner does nothing. Low is the pessimistic case.

The simplest robot (LEAVE and both PARKS) averages **7.7 / 10.3 / 12.2**. One real match scores it **at least 0 and at most 13**.

**Updated after the concepts' fix round.** Shared values are unchanged. Drive distances a concept now states are added at the shared speed; no designer's time is used:

- tip-the-hive: AUTO drive to the LOADING ZONE 97 to 109 in. One ball per belt step stays inside the shared `launch_s`.
- claim-the-flowers: 6 in. of driving for each NECTAR loaded by hand. The route keeps the shared method (424 in. for 4 FLOWERS; the concept's own figure is 368).
- stock-the-flowers: the same 6 in. per NECTAR, plus 14 in. per FLOWER visit (stop 7 in. short, back off 7 in.; an upper bound).
- fill-the-garden: no TELEOP delivery, since the strip has no room after our 4 pre-loads unless balls are removed.

## Table (script output, low / mid / high)

| Concept | Main case | Against simplest (10.3 mid) | Alternative, not the main case | Needs a partner for |
|---|---|---|---|---|
| tip-the-hive | **26.9 / 48.8 / 136.6** | +38.5 mid | No supply beyond our GARDEN: 10.9 / 17.1 / 27.9 | SWARM RP |
| claim-the-flowers | **11.9 / 36.8 / 56.4** | +26.5 mid | NECTAR fetched one at a time: 11.9 / 30.1 / 56.4 | SWARM RP |
| stock-the-flowers | **11.9 / 38.9 / 72.3** | +28.6 mid | **Early POLLEN** (from the start of TELEOP): 13.3 / 48.3 / 79.6 | SWARM RP |
| fill-the-garden | **9.3 / 13.1 / 15.8** | +2.8 mid | none | SWARM RP |
| simplest robot | 7.7 / 10.3 / 12.2 | - | Same, starting with its pre-loads in the GARDEN: 9.3 / 13.1 / 15.8 (max 17 in one match) | SWARM RP |

No case runs over time.

## How the two FLOWER concepts are compared

Both use the same route method (with the added distances above): a load is gathered in the red LOADING ZONE (`collect_s`), driven on the shortest closed route through the FLOWERS (straight lines, not across the HIVE), with `place_s` at each. Only as many FLOWERS as fit in the last 60 s are counted.

| | claim-the-flowers | stock-the-flowers |
|---|---|---|
| Balls in one load | 4 NECTAR (tray; 4 = hold limit) | 3 NECTAR (10.8 in the 12.0 hopper; 4 would need 14.4), or 3 POLLEN + 1 NECTAR (12.0) |
| FLOWERS reached | 2 / 4 / 4 | 2 / 4 / 4 |
| NECTAR points | 4.2 / 26.4 / 44.2 | 4.2 / 26.4 / 44.2 |
| POLLEN points | 0 | 0 / 2.2 / 15.9 |
| Seconds used of the last 60 | 43.1 / 43.9 / 28.7 | 43.9 / 54.7 / 52.0 |

With these assumptions stock-the-flowers' lead over claim-the-flowers in the main case is its POLLEN only.

## Plan used for each

Model files are in each concept's `analysis/` folder. Values come from `../action_values.json`; only the actions, the balls in each load and the distances differ. Every plan was checked step by step against the limit of 4 (match-51).

### tip-the-hive (`match_model.json`)
- AUTO: LEAVE (19 in.), launch the 4 pre-loads, park (109 in.; fits in every case, 15.4 s at most).
- Hold limit: 4 pre-loads, all launched before the next 4 are collected. The ramp has no sensor, so staying at 4 depends on the driver counting.
- TELEOP: collect 4 and launch, repeated, then park. Balls left in the up CELL count 2 each. The 6 free points for the staged NECTAR are subtracted if the CELL TIPS.
- Low / mid / high: 0 / 2 / 6 TIPS; 16 / 28 / 48 POLLEN launched in TELEOP.
- No-supply alternative: `match_model_no_supply.json`.
- Mid points: LEAVE 2.8, parks 3.5 and 4.0, TIPS 40, leftover balls 4.4, NECTAR given up -6.
- POLLINATOR 1 (4 TIPS) is reached only in the high case. POLLINATOR 2 (7) is not reached.
- Largest swings around mid: `first_need` 30.0, `hit` 15.6, `collect_s` 12.8.

### claim-the-flowers (`match_model.json`, `match_model_one_at_a_time.json`)
- AUTO: LEAVE and park (24 in.). The 4 pre-loads stay on the tiles and score nothing.
- TELEOP: nothing until 1:00. Then one load of 4 NECTAR, released one at a time (24 in. of driving), one per FLOWER on one route, ending parked. No FLOWER gets a second.
- Hold limit: at most 4 NECTAR in the tray, and no POLLEN with them.
- Low case: a third FLOWER misses by 0.15 s (it fit before the loading distance was added).
- Alternative: each NECTAR fetched separately (the shared `flower_nectar` action, unchanged), reaching 2 / 3 / 4 FLOWERS.
- Largest swings: `p_flower` 24.2, `flower_staged_in` 14.4, `p_apark` 2.5.

### stock-the-flowers (`match_model.json`, `match_model_early_pollen.json`)
- AUTO: LEAVE and park. The 4 pre-loads stay in the hopper.
- **Main case (no FLOWER scoring before the last 60 s):**
  - Mid and high: before 1:00, drop 1 pre-load on the floor. The design's mixed load is a tight fit (the NECTAR overhangs the bump 0.6 in.); without it mid falls from 38.9 to 33.0. At 1:00 take 1 NECTAR in behind the other 3 (4 balls). Put all four in the first FLOWER, NECTAR last. Then load 3 NECTAR and do the other 3 FLOWERS.
  - Low: two loads don't fit. Drop all 4 pre-loads before 1:00, take one load of 3 NECTAR and do 2 FLOWERS.
  - High only: 2 more POLLEN loads of 4 into two of the owned FLOWERS (a third misses by about 0.05 s). These need loose balls or the unproven rake.
- Hold limit: never more than 4. A pre-load leaves before a NECTAR comes in, and each load is emptied before the next.
- Placing all 4 pre-loads on their own visit first was checked: it does not fit in low or mid, and scores less in high (checked before the fix round; not re-run).
- The dropped pre-loads score nothing. The concept doesn't plan to take them to the GARDEN.
- The concept's "first minute stocking" does not happen here. The robot waits.
- **Alternative (POLLEN allowed from the start of TELEOP):** 2 / 4 / 4 loads of 4 in the first minute, one per FLOWER, including the pre-loads once. The hopper is then empty, and the robot is in the LOADING ZONE by 1:00. NECTAR follows as 3 then 1 (low: one load of 3). POLLEN scores only in FLOWERS that then get our NECTAR: 2 / 4 / 4. No later POLLEN is counted.
- Capacity: POLLEN is limited to capacity - 1 - staged, leaving room for the NECTAR. A load of 3 or 4 fits in every case.
- POLLEN points use `p_flower` twice (the NECTAR must take the FLOWER and the POLLEN must go in). With it once, the totals would be higher.
- Largest swings, main: `p_flower` 28.0, `flower_staged_in` 14.4, `place_s` 9.5, `speed_ips` 6.6. Slow placing, driving or collecting alone drops the mid total to 32.3, because all 4 FLOWERS no longer fit. So does about 1.4 s more per FLOWER (claim-the-flowers has about 4.1 s to spare).
- Largest swings, early POLLEN: `p_flower` 44.4, `flower_staged_in` 11.5, `speed_ips` and `place_s` 9.5 each.

### fill-the-garden (`match_model.json`)
- Hold limit: 4 pre-loads at setup, left behind in AUTO. Nothing more is delivered.
- Setup: 4 pre-loads placed in our GARDEN (used once). AUTO: LEAVE and park (100 in.).
- TELEOP: stay clear of the GARDEN, then park. If the opponent empties the strip, refilling it is allowed by the design but is not modelled.
- **Room:** the concept now says a pen cannot place a 5th ball beside our 4 (window 0).
- The 4 staged POLLEN are free points and are not credited.
- Mid points: LEAVE 2.8, parks 3.5 and 4.0, pre-loads 2.8.
- One real match: **0 to 17**.
- **A simpler robot gets the pre-load points too.** Against the simplest robot with its pre-loads in the GARDEN, this concept adds 0 / 0 / 0.
- The simpler-robot comparison is in `match_model_simple_with_garden.json`.
- Refilling a GARDEN the opponent has emptied (up to 9 balls) is not modelled.
- Largest swings: `p_apark` 2.5, `p_garden` 2.0.

## What a concept can't do that its plan needs

| Concept | Gap between plan and design or rules |
|---|---|
| tip-the-hive | **POLLEN supply.** Pickup from a FLOWER bottom is unproven by the design's own account. Without it only 4 pre-loads and 4 in our GARDEN are certain, plus spills, which can't be counted on (gap 2). The high case launches 48 in TELEOP with 40 POLLEN in the game, so it needs balls picked up again. The alternative row (one load from our GARDEN, giving up its 4 points) is the floor. It can't take NECTAR. |
| claim-the-flowers | Can't use its pre-loads or any POLLEN. Needs a human player to release NECTAR one at a time (time not measured); a 5th set in front of the funnel must be left alone. Its scores rest on lining up within about 0.2 in. a side and on staged POLLEN counting for the owner. |
| stock-the-flowers | In the main case it can't use its stocking ability before 1:00, and its hopper can't hold its pre-loads and a full NECTAR load together. The mixed load is 12.0 to 12.6 in. long in a hopper 12.0 to the bump. Mid needs two loads and 54.7 of the 60 s. Extra POLLEN loads need the rake (unproven) or loose balls. Taking staged POLLEN from a FLOWER could lower `flower_staged_in` there; not modelled. |
| fill-the-garden | No room for any ball beyond its pre-loads. It can't take POLLEN out of a FLOWER, so with a passive partner only NECTAR is a certain supply. |

## Not in any total

- The opponent putting NECTAR on top of our FLOWERS, which takes the POLLEN and NECTAR points there. Early stocking gives them longer to do it.
- A 5th NECTAR onto a FLOWER already owned (both FLOWER concepts could; neither plan counts it).
- The opponent emptying our GARDEN, beyond what `p_garden` covers.
- Wins, ties and fouls.
- **SWARM RP:** one robot gets at most 13 LEAVE and PARK points of the 16 needed (score-65).
