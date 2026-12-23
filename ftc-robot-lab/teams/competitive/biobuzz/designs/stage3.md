# Stage 3 results: competitive team, BIOBUZZ

Scores are in `scores.json`; `python3 scripts/score.py <that file>` adds them up. Points are averages over many matches, from assumed times and success rates. Nothing has been built or tested. These replace the points in `stage2.md`.

**Recommendation: tip-nonstop,** which wins a tie with tip-then-flowers on the card's first tie-break. The tie-break is fragile, so leave room to add tip-then-flowers' claw later.

## Gates

All four pass legality, size and the clock, average over 18.1 points and score over 12. Parts that aren't owned have prices or part numbers from search results only.

| Concept | Mid points | Mid / high TIPS | Reviewers: mechanism / driving | Expansion Hub |
|---|---|---|---|---|
| tip-nonstop | 66.5 | 3 / 8 | fix / fix | needed (small mark) |
| tip-then-flowers | 73.5 | 2 / 7 | keep / fix | needed (small mark) |
| one-tip-flowers | 48.0 | 1 / 1 | fix / fix | needed (small mark) |
| flower-keeper | 34.0 | 0 / 0 | fix / fix | not needed |

The mark is shown for information. It does not change a total, and the two leaders both have it.

## Scores

C5 to C7 are shown after the scoring share (1.00, 1.00, 0.81, 0.43).

| Concept | C1 other points (15) | C2 ranking points (30) | C3 bad day (15) | C4 heavy HIVE (10) | C5 reliability (15) | C6 driving (5) | C7 build (10) | Total |
|---|---|---|---|---|---|---|---|---|
| tip-then-flowers | 1.9 | 3.5 | 2.9 | 3.0 | 3.0 | 2.0 | 0.0 | 52.4 |
| **tip-nonstop** | 0.0 | 4.0 | 2.9 | 3.0 | 2.0 | 5.0 | 0.0 | **49.7** |
| one-tip-flowers | 1.2 | 1.5 | 2.5 | 3.0 | 0.8 | 1.6 | 0.0 | 30.1 |
| flower-keeper | 1.9 | 1.0 | 0.5 | 0.0 | 1.3 | 1.3 | 0.0 | 18.4 |

**Close call.** The top two are 2.7 apart, a tie. The first tie-break is C2, where tip-nonstop has 4.0 against 3.5.

All four score 0 for building, with 11 or more new things each. tip-nonstop has 17 and tip-then-flowers 15.

## What could change the result

The shared launch spot may be closer than tip-nonstop's own plan, so longer trips were tested for both leaders (extra inches each way, and twice that when swapping sides):

| Extra distance | tip-nonstop: points, TIPS, score | tip-then-flowers: points, TIPS, score | Tie-break goes to |
|---|---|---|---|
| none (as scored) | 66.5, 3, 49.7 | 73.5, 2, 52.4 | tip-nonstop, on C2 |
| 2 to 5 in. | 65.7, 2, 49.4 | 73.5, 2, 52.4 | **tip-then-flowers**, on points (C2 level) |
| 10 to 20 in. | 65.7, 2, 49.4 | 67.2, 2, 44.0 | tip-nonstop, on C2 |

- tip-nonstop's third TIP fits by 0.2 s.
- tip-then-flowers reaches 7 high-case TIPS with 5.6 s to spare. With 6 it scores 46.4.
- tip-then-flowers without its FLOWER run gives the same points as tip-nonstop: 66.5 and 3 TIPS. The FLOWER run trades one TIP for 7.0 points on average.
- The lower two are not close under any count tried.

## What nearly killed each one, and what to keep

| Concept | Nearly killed by | Keep |
|---|---|---|
| tip-nonstop | A stiff floor lip before the hood squeezes a NECTAR by about 1.1 in.; a full robot may spit out its last ball. Both have small fixes. All 8 motor ports are used. Its FLOWER pickup in AUTO is doubtful and should be dropped unless a test clears it | Camera aim with a manual backup; launching from either side |
| tip-then-flowers | Flaps run through the funnel walls as drawn (shape the wall tops); crowded, hard-to-repair chains | One launch speed over a wide band; a light that says why it won't fire |
| one-tip-flowers | At most one TIP; 15 overlaps in the layout; five powered functions | Squaring up on the wall to launch |
| flower-keeper | Flaps miss a FLOWER's bottom ball by 0.05 in. (ring size is a guess); no TIPS | The guard flap; measuring wall distance before lifting |

Every robot should make its sign plates about 2.75 in. tall, not 2.5.

## Counting choices made by the main session

Neither changes the order.

- one-tip-flowers' gate servo counts as its own powered function, as for the others: C5 is 1 before the share, not its reviewer's 2.
- flower-keeper has three powered functions, which the card scores 3 before the share, not its reviewer's 2.

## Questions for the coach

1. Go ahead with tip-nonstop, keeping space for the claw?
2. Stage 4 would start with the ramp, gate and launcher, because every TIP depends on them. Agreed?

## Motor size confirmed after scoring

The coach supplied REV's drawing for REV-41-1600. The layouts' assumed size was right (100, 110 and 120 mm long with 1, 2 and 3 cartridges), so no layout or score changes. Overlaps the reviews call "placeholder length" are real if two cartridges are used: flower-keeper's drive motors, 0.15 in. The drawing's 3:1 cartridge is really 2.9:1, so both launchers spin about 4% faster than the 3:1 sums say.

## Coach's decision after scoring

Assume the strategies work: the aim is to test this design process, not this game's details. Success rates, ball supply, TIP counts and getting balls out of a FLOWER are taken as given from here on. Unknown field sizes stay marked assumed and don't hold up the next stage. Legality, size limits, parts that fit together and part strength are still checked. The scores above are unchanged.
