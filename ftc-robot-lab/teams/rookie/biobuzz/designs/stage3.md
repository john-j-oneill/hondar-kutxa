# Stage 3 results: rookie team, BIOBUZZ

Scores are in `scores.json`; `python3 scripts/score.py <that file>` adds them up. Points are averages over many matches, from assumed times and success rates. Nothing has been built or tested. These replace the points in `stage2.md`.

**Recommendation: tip-the-hive.** The card's arithmetic puts fill-the-garden first, but its driving reviewer killed it and the numbers back that up. The coach decides.

## Gates

| Concept | Legal and size | Motors / servos | Mid points (needs over 12.3) | Reviewers: mechanism / driving |
|---|---|---|---|---|
| tip-the-hive | pass | 4 / 1 | 48.8 | fix / fix |
| stock-the-flowers | **can't tell**: may reach 29.2 in., limit 29 | 4 / 1 | 38.9 | keep / fix |
| claim-the-flowers | pass | 3 / 2 | 36.8 | fix / fix |
| fill-the-garden | pass | 2 / 1 | 13.1 | keep / **kill** |

The parts gate is still open. No vendor page yet for tip-the-hive's motor-to-shaft coupler and 3 mm rod, or claim-the-flowers' two touch switches and 15 tooth sprockets.

## Scores

| Concept | A points (25) | B steps (20) | C bad day (8) | D unknown (7) | E driving (10) | F build (20) | G1 motors (4) | G2 filament (3) | G3 hardware (3) | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| fill-the-garden (killed) | 1 | 5 | 2 | 2 | 1.5 | 5 | 5 | 5 | 3 | 62.8 |
| **tip-the-hive** | 4 | 3 | 2 | 4 | 1.5 | 2 | 5 | 5 | 0 | **58.8** |
| stock-the-flowers | 3 | 4 | 1 | 3 | 0 | 2 | 5 | 5 | 0 | 51.8 |
| claim-the-flowers | 3 | 4 | 1 | 3 | 0 | 1 | 5 | 5 | 0 | 47.8 |

- **Garden against tip:** 4.0 apart is a tie, and the first tie-break (B) also goes to fill-the-garden. Only the kill removes it.
- **Without fill-the-garden,** tip-the-hive leads by 7.0, which is not a tie.
- **stock against claim:** 4.0 apart, a tie. B and A are equal; stock needs 7.0 practices against 7.5, so stock is ahead.

### Why fill-the-garden is out

- After AUTO the strip is full: 8 balls x 2.8 in. = 22.4 of 23 in. It has nothing to deliver unless someone empties the strip.
- It averages 2.8 scoring points. The simplest robot, started with its pre-loads in the GARDEN, gets the same 13.1 total.
- The brief asks for one meaningful way to score.

**This shows a weakness in the frozen card.** It pays for being reliable and easy to build whatever the robot scores. The competitive card scales those by how much the robot scores. The card was not changed.

## Cost

| Concept | Motors and servos | Filament (estimate) | Sum (brief: $300-450) | Practices (brief: about 4-5) |
|---|---|---|---|---|
| tip-the-hive | $204.50 | $64 | $268 | 6.5 |
| stock-the-flowers | $232.50 | $75 | $308 | 7.0 |
| claim-the-flowers | $215.00 | $75 | $290 | 7.5 |
| fill-the-garden | $132.50 | $33 | $165 | 4.0 |

- Prices come from search results, not opened vendor pages. Filament is the designers' estimated mass plus an assumed 20% for supports and spares, priced per kg as PETG and TPU. Whole spools cost more.
- Not included: control system, battery, wheels, shafts, bearings, fasteners.
- G3 is 0 for three concepts because they use 20 or more bought shafts and bearings, or lose points for parts that could be skateboard bearings or printed. My count of tip-the-hive could be 2 instead of 0, worth 1.2 points.

## What could change the result

| If | Then |
|---|---|
| tip-the-hive can't pick balls out of FLOWERS and finds no other supply | average falls from 48.8 to 17.1 points; score falls to 41.0 at most, below both FLOWER concepts |
| its driver actions are rounded up, as its reviewer did | 59.8 |
| claim-the-flowers' funnel and V count as one assembly | 51.8, level with stock |
| opponents take a little more than half the FLOWER points | claim 46.4, stock 50.4 |
| fill-the-garden's aim room is scored with its pre-loads already in the strip | 59.8 |

## What nearly killed each one, and what to keep

| Concept | Nearly killed by | Keep |
|---|---|---|
| tip-the-hive | **As drawn, its intake can't get the bottom ball out of a FLOWER.** The flaps miss by about 0.02 in., the hub hits the middle ring and the NECTAR bar meets the second ball first. The ring size is a guess. Suggested: remove the bar, put larger flaps on a bare 8 mm axle, accept a narrower mouth | The fixed hood lobbing at a wide target |
| stock-the-flowers | The folded roller overlaps the lift links; aim room of 0.6 in.; five driver actions | Free-swinging front with a fork that centres on the FLOWER |
| claim-the-flowers | The roller servo sits in the path of the lift arms, so the lift can't rise as drawn | A tray on the floor that is both intake and storage |
| fill-the-garden | The strip is already full | Tips that touch the wall, so the shape sets the depth instead of the driver |

Every robot should make its sign plates about 2.75 in. tall, not 2.5.

## Counting choices made by the main session

- Four driver actions score 1.5 for every concept, as the card says to score between rows.
- G1 to G3 were counted by the main session from the price list and parts lists.

## Questions for the coach

1. Go ahead with tip-the-hive, setting aside the card's first place for fill-the-garden?
2. Stage 4 would start with tip-the-hive's intake, because its ball supply depends on it. Agreed?
3. Should future rookie cards scale reliability and ease of building by points scored?

## Motor size confirmed after scoring

The coach supplied REV's drawing for REV-41-1600. The layouts' assumed size was right (100, 110 and 120 mm long with 1, 2 and 3 cartridges), so no layout or score changes. tip-the-hive's intake motor really does run 0.45 in. into the side plate with two cartridges; it needs a hole there, or one cartridge and a notch.

To check in stage 4: the drawing shows a version with no cartridges, 90 mm long, with a female 5 mm hex output. It might replace tip-the-hive's motor-to-shaft coupler, which has no part number. The drawing doesn't give its speed ratio. Buying it as a second full kit would add $28.

## Coach's decision after scoring

Assume the strategies work: the aim is to test this design process, not this game's details. Success rates, ball supply, TIP counts and getting balls out of a FLOWER are taken as given from here on. Unknown field sizes stay marked assumed and don't hold up the next stage. Legality, size limits, parts that fit together and part strength are still checked. The scores above are unchanged.
