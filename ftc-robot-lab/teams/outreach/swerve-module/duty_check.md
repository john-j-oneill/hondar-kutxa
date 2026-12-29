# Check of the corrected duty model (swerve-module, outreach)

Second pass. `duty.py`, run on a copy, gives the saved `duty.json`. Recomputed by hand and agreeing: drive torque (cruise 0.13, accelerate 0.29, grip 0.96 Nm at 65 mm, divided by k), the no-loss 90 deg times, the gearing for 50 to 70 mm wheels, 29 A at 10.5:1, 16:1 to stay under 20 A.

## Still open, worst first

**1. The steering verdict is too kind (D12, D5).**
- The `duty.md` 6 V rows use 77 rpm, the highest published. `gaps.md` takes 62 as the middle. At 62 rpm, step-up 1.2, drive opposing, **every** case misses 0.3 s:

| 90 deg, s (62 rpm) | k=1 | 2 | 3 | 4 |
|---|---|---|---|---|
| cruise | 0.41 | 0.35 | 0.34 | 0.33 |
| accelerate | 0.68 | 0.42 | 0.38 | 0.36 |
| push | never | 5.7 | 0.79 | 0.56 |

- The table's step-up 1.2 breaks D5 at 1.5 deg of servo play (limit 0.99 to 1.08), and the "smallest k with any step-up" figures use about 1.4. Held to 1.08: at 77 rpm k must be **1.6 / 3.6 / 12** (cruise / accelerate / push), not 1.1 / 2.4 / 7.9; at 62 rpm no k works; at the coach's 100 rpm 0.4 / 0.8 / 2.7 still holds. So servo speed and play must be measured before k is chosen.
- Gear losses after the crossing are left out of the reaction torque. At 80 %, push at k=2 and 77 rpm goes from 1.3 s to never, and the k needed to hold rises by a quarter.

**2. The largest wheel is about 3 mm too big (S4, S9).**
The formula gives the motor a 19 mm reach both toward the axis and to the walls; a hexagon cannot do both. With the real outline, a 25 mm wide wheel is at most **70.6 mm with the axis at the sweep radius, 66.9 mm at radius + 3**, not 73.4 / 69.6. The advice to plan 60 to 65 mm stands. The note on gap 4 in `gaps.md` sends readers to these figures.

**3. For the coach: the knock loads.** `duty.md` now says 2,000 and 660 N are averages and peaks are about 4,000 and 1,320 N. Whether to design to the peak is not decided. It halves the shaft span (24 to 12 mm) and takes one 608 to 1.04.

**4. A "sourced" figure has no source.** Stainless 303 yield (205 to 415 MPa) is tagged sourced, "datasheet", with none named or in the repository. Cite it or mark it assumed.

**5. Small.** The "on tiles" gearing uses 87 % of free speed at its upper end (65 mm: 11.8; at 80 %, 10.9). The "71 s" for a 5 V push at k=2 is a stall: write "no". B1, B2, B7, B8, A2, A5, E5, E7, D7 and D10 are not in the "Waits for CAD" list (D10 and B2 get some figures).

## First-pass problems

| # | Problem | Now |
|---|---|---|
| 1 | Drive torque on steering left out | Added; see open 1 |
| 2 | Wheel sizes and gearing | Fixed but for open 2 |
| 3 | Knock forces are averages | Stated; coach to decide (open 3) |
| 4 | Battery current, 133 % of weight | Fixed |
| 5 | D13 creep limit | Fixed: about 9 rpm |
| 6 | R1 servo power test | Fixed: passes |
| 7 | Servo voltage | Fixed: 5 V and 6 V separate, steering on the Servo Hub |
| 8 | D5 assumes a gear radius | Fixed: 15 / 22 / 30 mm shown |
| 9 | Requirements with nothing | Mostly fixed (open 5) |
| 10 | CAD measures against decisions | Fixed: plugs in, S9 measured |
