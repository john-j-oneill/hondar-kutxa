# Stage 1: rookie team, BIOBUZZ

Nothing is designed yet. Numbers are **sourced** (manual TU12) or **assumed**. Nothing has been measured.

## The brief

- **Goal:** score in one meaningful way, not just move or park.
- **Limits:** 4 motors and 4 servos.
- **Build:** kids can assemble it in about 4 or 5 two-hour practices.
- **Cost:** $250-350 of motors and servos, $50-100 of filament, and a few shafts and bearings (skateboard bearings if possible). Staying within that is enough: don't drop motors the robot needs to save more.
- **Wish:** 3D print everything else if possible (Bambu P2S).

Sorted brief: [brief.jsonl](../brief.jsonl). Parts check: [inventory_check.md](inventory_check.md).

## The game in short

| What | Points | Main limit |
|---|---|---|
| TIP our HIVE by launching balls into its raised CELL | 20 each | Hold 4 balls at most (G407). The raised CELL changes sides after every TIP. |
| Ball left in the raised CELL at the end | 2 each | Only until the CELL tips |
| Ball in a FLOWER we own | 2 each | The top NECTAR owns it. NECTAR goes in during the last 60 s only (G410). |
| Lowest NECTAR in a FLOWER | 5 | Same |
| Ball in our GARDEN | 1 each | Either alliance may remove them |
| LEAVE | 3 | AUTO |
| PARK | 5 in AUTO, 5 at the end | In the LOADING ZONE |

The robot starts inside an 18 in cube and may grow to 18 x 24 x 29 in (R102, R105). The raised CELL's opening runs from 53.5 to 65.6 in above the floor, so balls have to be launched. All facts with quotes and pages: [facts/](../../../games/biobuzz/facts/). Field geometry: [field.md](../../../games/biobuzz/field.md).

## What a match is worth

One robot, with a partner that does nothing. These are **averages over many matches**. The point values are sourced; every time and success rate is assumed.

| Robot | Cautious guesses | Middle | Optimistic |
|---|---|---|---|
| Launch POLLEN, leave, park | 26.9 | 48.8 | 136.6 |
| Leave and park only | 7.7 | 10.3 | 12.2 |

- One real match of leaving and parking scores 0 to 13. With no AUTO it's 5.
- **Keep tipping.** Stopping short of a TIP only pays for the last one, when it needs about 9 balls or more and there's barely time.
- What moves the middle score most: balls per TIP (30 points), shot accuracy (16), time to collect 4 balls (13). Driving speed hardly matters.
- A second AUTO trip adds about 3 points in the middle case. It can wait.

Details: [match_model.md](match_model.md).

## What the manual doesn't say

1. **How many balls tip a HIVE.** It says "enough". We use 4 to 15 for the first TIP and 7 to 21 for later ones, all assumed.
2. **Where balls go after a TIP.**
3. **Whether a low NECTAR traps the POLLEN above it** in a FLOWER.
4. **What opponents may do** to a robot that's lining up a shot.

All 12, with ways to find out: [gaps.md](../../../games/biobuzz/gaps.md).

## Scorecard (approved)

[scorecard.md](scorecard.md): scoring points 25, scoring match after match 20, build time 20, cost 10, driving 10, bad day 8, biggest unknown 7. The leave-and-park robot scores 0, because it has no real way to score.

Any cost within budget gets full marks. The cost score leaves out the robot controller, battery and driver station. Wheels, fasteners and wiring aren't in the dollar figure either.

## From memory, kept separate

An agent with no access to the manual was asked what it knew about BIOBUZZ. It recognized nothing. It warned that habit would push it towards mecanum drives, slides, wide roller intakes and flywheel shooters. [memory.md](../../../games/biobuzz/memory.md)

## Checks

| Check | Result |
|---|---|
| Quotes are on the page (script) | 428 of 428 |
| Rules covered (script) | 115 of 115 |
| Figures read twice, separately | 67 of 67 agree |
| Meaning of text facts (second agent) | 427 of 428 pass. The other is a conflict in the manual about ranking point thresholds. |
| Match model write-up against the script | Match |

**Not done:** the field CAD, setup guide and official Q&A haven't been read. No parts prices or datasheets, because this session can't reach REV's site. The tool limits on agents weren't enforced, so some used tools they'd been told not to.

**Assumed for this example team:** no motors, servos or other parts on hand, and an average rookie level of practice.

## Questions for the coach

1. Do you approve the scorecard? **Yes, 2026-12-23.**
2. Should wheels, fasteners and the control electronics count toward the cost?
3. Can you get near a HIVE to count balls per TIP and film where they land?
