# Mechanism review: stock-the-flowers, after the fix round

Rechecked from `layout.json` and by script. FLOWER ring sizes are sourced; motor, link and ring-thickness sizes are placeholders.

**Old findings**

| Finding | Now | Check (computed) |
|---|---|---|
| 1. Roller never touched a ball | Fixed | Tips 2.3 above the floor. POLLEN is met 0.5 deep and NECTAR squeezed, and the arm lifts out of the way. Spring force and grip are unproven |
| 2. NECTAR bridged lip to backstop | Fixed | V fork seats with the lip 2.1 short of the FLOWER centre; gap 3.99 against a 3.75 ball |
| 3. Motors, hub, battery had no place | Partly fixed | All fit on assumed motor sizes. Control Hub is 0.07 from a lowered link and 0.02 from the rail |
| 4. Over 24 long | Fixed | 23.0 |
| 5. Height margin at the ring | Partly fixed | Drop is now 0.7 and the stop adjusts, but see B |
| 6. Lift motor unproven | Unchanged | 2.4 N·m; 0.8 at the motor after 3:1, 0.24 with tubing at 70% |

**What remains, worst first**

**A. Folded intake hits the lift (layout clash).** At 67.5 degrees up, the roller is 1.07 into both lower links and 0.3 into the cross shaft, so the start position cannot be built as drawn. **Fix:** fold only to the arm's up stop, 52.5 degrees. That gives 0.1 to the links, 0.6 to the shaft and 0.4 to the lift motor, and stays inside the start length. Narrowing the roller from 5.4 to 4.4 also clears the links. Do both, since 0.1 is less than printed play. Move the latch to suit.

**B. The top stop can break the 29 limit, and most of its range does not suit a nominal ring.** With a 0.5 fork and ring (assumed), a 21.5 ring works only at about 47 to 54 degrees. At 44 the hopper floor hits the ring. Above 55 the opened gate passes 29 (29.2 at 57). **Fix:** lower the gate beam 0.3, which gives 28.9 at 57 and still clears a held NECTAR. Then set the stop on the FLOWER in front of you, and do not treat 44 to 57 as free adjustment.

**C. Control Hub wiring.** The 0.5 wiring allowance is not met, and only 0.25 of width is spare. **Fix:** raise the Hub tray above the rail and wheel, clear of the lowered links, and mock up the plugs. Motor length and diameter must be measured first. A lift motor radius much over 1.2 would touch the folded roller.

**D. Gate is marginal.** The pivot is not set by the concept. At the layout's pivot, 47 degrees of opening leaves only 0.3 of rear finger on a second POLLEN, and the finger may brush a lone NECTAR (which should only push it out). **Fix:** open 57 degrees for both sizes and set finger height on the cardboard test.

**E. FLOWER base and rake.** The frame has 0.3 to the ring edge, and the base size is not given. A wider base stops the fork short of seating. The rake tips stop 0.4 short of a ball's centre, so they squeeze it rather than hook it. Both can be trimmed after trying a real or printed FLOWER.

The new rear drive and longer links raise no tipping problem. The stale "0.2 a side" NECTAR worry is mild: a ball whose centre is inside the ring rolls in.

**Old verdict: fix. New verdict: keep**, with A and B changed in CAD. Both are single dimensions or stop positions, not redesigns.

**Most likely failure:** the floating roller does not reliably carry both ball sizes up the ramp and over the bump.

**Cheapest test that would settle it:** cardboard ramp and bump, a drill-driven flap roller (4.4 wide) on a sprung swinging arm, both balls on TILE.
