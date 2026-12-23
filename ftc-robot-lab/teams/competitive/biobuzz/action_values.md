# Shared action values, competitive team, BIOBUZZ

One set of values for every concept. Numbers and expressions are in `action_values.json`. Points and limits are **sourced**. Times, distances and success rates are **assumed**. Nothing is measured. `designs/` was not opened.

## Where each value comes from

| Values | From |
|---|---|
| `leave`, `apark`, `tpark`, `tip`, `cell`, `bonus`, `flower`, `garden`, `hold`, `staged_nectar`, `nectar_off` | **Sourced** (fact ids in the JSON) |
| `first`, `later` | The shared ranges in `gaps.md`, unchanged (gap 1) |
| `speed`, `park_ok`, `d_start`, `d_auto`, `d_apark`, `d_cycle`, `d_switch`, `d_flowers`, `d_park`, `collect`, `lineup`, `shoot`, `hit`, `npick`, `place`, `place_ok`, `keep`, `staged`, `nflow` | `match_model.json`, unchanged |
| `herd`, `gather`, `d_pre`, `d_opp` | `match_model_simple.json`, unchanged |
| `d_apark_start`, `d_gpark` | `match_model_simple.json` (`d_apark` and `d_park` there), renamed because the full model uses those names for other paths |
| `d_flower_extra`, `d_park_extra` | **Added.** Straight lines between `field.md` positions, computed by script |
| `pplace`, `pplace_ok` | **Added.** Judged against `place` and `place_ok`: four smaller balls, each with more room |
| `flower_cap` | **Added.** The 5 to 9 balls in `gaps.md` gap 7 |
| `nectar_as_pollen` | **Added.** How much one NECTAR counts toward a TIP is unknown; taken as 1 |

## Using them

- Each action is one instance. `limit` in the JSON says how often it can be done. The expressions assume 4 balls held.
- A concept changes only what follows from its design: which actions, how many balls it holds, and distances. A concept holding fewer than 4 needs `shoot` and `collect` treated the same way for every concept with that capacity; no per-ball time is set here.
- **Bad-day variant:** also set `pplace`, `pplace_ok`, `herd` and `gather` to their low values, with the others the scorecard lists. `staged`, `keep` and `flower_cap` describe the field and opponent, so they stay at mid.
- The first TIP is worth `tip` less the 6 points of staged NECTAR. Subtract it once, only if the HIVE TIPS.
- Totals built from these are averages over many matches, not scores one match could have.

## Not credited to the robot

- 4 points for the POLLEN staged in our GARDEN, if nobody removes them.
- 6 points for the 3 NECTAR in the up CELL, if that HIVE never TIPS.

## Worth no points of our own

Removing balls from the opponent's GARDEN, or POLLEN from the bottom of a FLOWER they own, only lowers their score. LEAVE and PARK points also count toward SWARM (16 needed; one robot gets at most 13).

## Cautions

- `keep` is applied to further FLOWERS on the opponent's half too, which is probably optimistic.
- A NECTAR low in a FLOWER may stop POLLEN coming out of the bottom (gap 3).
- score-36 says FLOWER scoring starts in the last minute, while G410 (match-57) names only NECTAR. Placing POLLEN after 1:00 avoids the question.

## Values by case (script output)

Seconds / average points for one instance.

| Action | Low s / pts | Mid s / pts | High s / pts |
|---|---|---|---|
| LEAVE | 0.0 / 3.0 | 0.0 / 3.0 | 0.0 / 3.0 |
| AUTO PARK from the launch spot | 5.8 / 4.0 | 4.0 / 4.8 | 3.2 / 5.0 |
| AUTO PARK from the start wall | 5.4 / 4.0 | 3.8 / 4.8 | 3.0 / 5.0 |
| Launch 4 pre-loads | 7.7 / 0.0 | 4.5 / 0.0 | 2.6 / 0.0 |
| AUTO collect-and-launch trip | 20.3 / 0.0 | 12.7 / 0.0 | 8.3 / 0.0 |
| Volley: collect 4, drive, aim, launch, return | 20.8 / 0.0 | 12.0 / 0.0 | 7.2 / 0.0 |
| First TIP (from the 3 staged NECTAR, nothing banked) | 145.6 / 14.0 | 36.0 / 14.0 | 14.4 / 14.0 |
| Later TIP, with the side swap | 191.8 / 20.0 | 50.9 / 20.0 | 16.5 / 20.0 |
| Volley left in the up CELL at the end | 20.8 / 4.8 | 12.0 / 6.4 | 7.2 / 7.2 |
| Pick up 2 NECTAR at the LOADING ZONE | 10.0 / 0.0 | 6.0 / 0.0 | 4.0 / 0.0 |
| Launch 2 NECTAR left in the up CELL | 11.8 / 2.4 | 6.0 / 3.2 | 3.2 / 3.6 |
| First NECTAR in a FLOWER (bonus and ownership) | 8.0 / 3.0 | 5.0 / 7.1 | 3.0 / 11.7 |
| NECTAR on top of a FLOWER that already has one (take or re-take ownership) | 8.0 / 0.5 | 5.0 / 3.4 | 3.0 / 7.2 |
| 4 POLLEN added to a FLOWER after placing our NECTAR | 12.0 / 1.2 | 8.0 / 3.6 | 5.0 / 6.8 |
| Drive: LOADING ZONE to two own-half FLOWERS | 6.3 / 0.0 | 3.9 / 0.0 | 2.9 / 0.0 |
| Drive: on to each further FLOWER | 4.1 / 0.0 | 2.6 / 0.0 | 1.9 / 0.0 |
| Push 4 pre-loads into own GARDEN (drive back first) | 15.2 / 1.6 | 9.2 / 2.8 | 6.4 / 3.6 |
| Fetch 4 POLLEN from the opponent's GARDEN to own | 34.7 / 1.6 | 21.2 / 2.8 | 14.7 / 3.6 |
| Put 2 NECTAR in own GARDEN (after picking them up) | 10.0 / 0.8 | 6.0 / 1.4 | 4.0 / 1.8 |
| TELEOP PARK from a FLOWER | 3.0 / 4.0 | 2.3 / 4.8 | 1.9 / 5.0 |
| TELEOP PARK from a further FLOWER | 6.5 / 4.0 | 4.5 / 4.8 | 3.5 / 5.0 |
| TELEOP PARK from own GARDEN | 5.4 / 4.0 | 3.8 / 4.8 | 3.0 / 5.0 |
