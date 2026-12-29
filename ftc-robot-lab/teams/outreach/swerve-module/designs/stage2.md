# Stage 2: four swerve modules

Four layouts, worked out until every part has a place. All pass `check_design.py`. The reviewer's verdict on all four is **fix**: none can be built exactly as drawn. No winner is picked here. That's stage 3.

| | [top-belt-crown](top-belt-crown/design.md) | [two-belt-bevel](two-belt-bevel/design.md) | [ring-drive-axis-sensor](ring-drive-axis-sensor/design.md) | [motor-on-axis](motor-on-axis/design.md) |
|---|---|---|---|---|
| Square / height, mm | 100 / 151.5 | 100 / 151 | 100 / 151.6 | 100 / 227 |
| Speed on tiles, m/s | 1.66 | 1.56 | 1.71 | 1.67 |
| 90 degrees, idle / accelerating, s | 0.31 / 0.47 | 0.32 / 0.38 | 0.31 / 0.55 | 0.30 / 0.40 |
| Play the design adds, degrees | 0.7 | 1.4 | 1.5 | 0.6 |
| Pointing error, degrees | 2.65 | 2.98 | 2.85 | 2.67 |
| Pieces / steps, as the reviewer counts | 94 / 103 | 102 / 110 | 90 / 103 | 82 / 88 |
| Sideways push at the floor that breaks or opens it | 110 N | 120 N | 135 N | 150 N |
| 660 N up through the wheel | holds | holds | holds | **a leg breaks** |
| Worst finding | lid joint opens sideways | can't be assembled in three places; pod belt overloaded | neck breaks sideways | leg breaks; a bearing can't go in |

All loads rest on assumed strengths and simple solids. The reviews: [first_look.md](first_look.md).

**What the four share**

- None survives the 250 N sideways knock that `gaps.md` assumes. The wheel sits below the deck, so a door sill reaches it first.
- All use the full 100 mm.
- The servo is what gives in a snag.
- The 5 mm axle has little margin.

**What the checker missed.** It finds overlaps, not whether a part can be put in or is held in place. Two designs had a 22 mm bearing behind a 16 mm hole.

**For the coach**

1. How hard a sideways hit on the wheel should a module survive? Suggested: 250 N as a must, for every design.
2. Then one round of fixes for each design, the same reviewer again, and scoring.
