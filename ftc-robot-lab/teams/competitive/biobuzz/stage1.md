# Stage 1: competitive team, BIOBUZZ

Nothing is designed yet. Numbers are **sourced** (manual TU12) or **assumed**. Nothing has been measured.

## The brief

- **Goal:** reach the playoffs at the MN State Championship.
- **Limits and wishes:** none beyond the game rules.
- **Parts, counting the v3.1 starter kit:** 11 UltraPlanetary motors, 3 Core Hex motors and 11 servos. The rules allow 8 motors and 8 servos (R503), so **design to 8 and 8**. The rest are spares.
- **Printing:** Bambu H2D, in PLA, PETG or TPU.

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

**Ranking points decide who makes the playoffs:** 3 for a win, and 1 each for SWARM (16 LEAVE and PARK points), 4 TIPS and 7 TIPS.

## What a match is worth

One robot, with a partner that does nothing. These are **averages over many matches**. The point values are sourced; every time and success rate is assumed.

| Robot | Cautious guesses | Middle | Optimistic |
|---|---|---|---|
| Launch, park, then NECTAR in 2 FLOWERS | 36.2 (0 TIPS) | 73.5 (2 TIPS) | 170.4 (7 TIPS) |
| Same, without the FLOWERS | 39.8 (0 TIPS) | 66.5 (3 TIPS) | 167.0 (8 TIPS) |
| Leave, park, push balls into the GARDEN | 14.2 | 18.1 | 20.2 |

- One real match of the simplest robot scores 0 to 21.
- **FLOWERS or one more TIP?** The FLOWER plan is the default. Skip it when one more TIP would reach 4 or 7.
- **One robot can't earn SWARM alone.** It gets 13 points at most, so the partner has to leave or park.
- 4 TIPS take about 44 landed balls in the middle case (25 to 78), and only 40 POLLEN exist. **Picking up spilled balls quickly is essential.**
- What moves the middle score most: time to collect 4 balls (26 points), balls per TIP (19), shot accuracy (14).

Details: [match_model.md](match_model.md).

## What the manual doesn't say

1. **How many balls tip a HIVE.** It says "enough". We use 4 to 15 for the first TIP and 7 to 21 for later ones, all assumed.
2. **Where balls go after a TIP.**
3. **Whether a low NECTAR traps the POLLEN above it** in a FLOWER.
4. **What opponents may do** to a robot that's lining up a shot.

All 12, with ways to find out: [gaps.md](../../../games/biobuzz/gaps.md).

## Scorecard (approved)

[scorecard.md](scorecard.md): ranking-point actions 30, other points 15, bad day 15, reliability 15, biggest unknown 10, building 10, driving 5. The simplest robot scores 6.

TIPS drive 40 of the 100 points. That follows the goal, but it favours robots that launch into the HIVE.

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

**To confirm before parts are chosen**

- The UltraPlanetary set (REV-41-1600) contains the allowed HD Hex motor, REV-41-1291.
- The servo (REV-41-3334) stays within 8 W and 4 A at 6 V (R502).
- The ranking point thresholds for state. The manual lists them, then says they'll be announced.

**Assumed for this example team:** no budget, a normal amount of driver practice, and a Control Hub, power switch and wiring, which the kit list doesn't mention.

## Questions for the coach

1. Do you approve the scorecard? **Yes, 2026-12-23.**
2. Can you get near a HIVE to count balls per TIP and film where they land? This is worth more than any other test.
3. Can you get a few real POLLEN and NECTAR, to time collecting and test shots?
