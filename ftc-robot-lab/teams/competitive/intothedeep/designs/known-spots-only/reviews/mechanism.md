# Mechanism review: known-spots-only (fixed tower, LEVEL 2)

Marks: S sourced, C computed, A assumed. `geometry.py` and `flight.py` rerun and agree with `concept.md`. Hang barrier contact and hook angle checked separately.

## Earlier findings

| Finding | Now |
|---|---|
| 1-3: LEVEL 3 hook paths and rung drag | Gone with LEVEL 3 |
| 4: hang load through pivot and lift shaft | Fixed: no pivot, metal path. Slide rating still unknown (6) |
| 5: start height | Height fixed (17.6); start pose now fails another way (4) |
| 6: basket range, stubs | Fixed for 5 to 9 in; under 5 does not fit. Submersible feet unchecked |

## Findings now

All six can be fixed in detailed design without changing the concept.

1. **The hang hook holds by friction, and may miss the rung.** A hanging robot turns about the rung's axis (z 6.5), not the seat (z 7). With the centre of mass at z 6.8 (C, masses A) it ends at 93 degrees, past level with the lip: it needs friction 0.06, or 0.44 if the mass is 2 in higher. There is no gate. The mouth is also 1.06 for a 1.0 rung, set by a picture-read barrier-to-rung offset. Fix: redraw the J plate with the seat at about 9 (end pitch about 70), flared lips, and reach set after measuring the field; recheck the barrier contact.
2. **Lift motors do not fit end to end:** 0.66 short for plugs, and the slides cannot move out (wheels). Fix: set one motor fore or aft with a 1:1 gear or chain, or drive one cross shaft, which also keeps the slides level.
3. **The tower may sway sideways.** Each slide base hangs on a flat 0.12 in plate, weak in that direction. At 0.3 g sideways I get about 2 degrees, over 1 in at the claw (C, bracket and load A), against about 1 in of BASKET margin. Fix: flanged or gusseted brackets tied to the deck.
4. **Start pose:** claw and preload are 0.42 below the floor. Raising the lift gives 18.01 high; raising the arm adds about 0.4 to 17.89 long (layout, C). Fix: an arm about 0.3 shorter, or the slide base 0.3 lower, then retune.
5. **Claw and wrist are not designed yet:** no place for the claw servo, lips cut a floor SAMPLE, and SAMPLE orientation changes some heights. A wrist 2 in behind the grip moves only the FLOOR preset, since the other three are all level, so it does not spoil the stub offset. Fix: taller jaws, servo beside or behind through a link, new FLOOR numbers. WALL pickup stays unproven (wall height, how the SPECIMEN hangs).
6. **Unproven: slides carrying the robot**, about 46 N each on hooks 4 in behind them (C, mass A), about 9 Nm in all at the carriages early in the lift. Test before buying much else.

**Fine on the numbers:** lift at 30% of stall; arm holds about 49 N; rear wheels keep 70% on a chamber push. The hang motion does not jam: the rear wheels meet the barrier only from about lift 12.5 to 11.5 (up to 0.84 in, C) with a push of roughly 25 N, and can roll up and over; chamfer the side plates' rear corners. The stubs' later 0.84 overlap is a light swing contact. The latch is nearly unloaded at the end. Drops score 0.98 on the stubs, 0.60 at 1 in off.

**Verdict:** fix

**Most likely failure:** the LEVEL 2 hang fails because the straight, ungated hook misses the rung on the way down or slips off it at the steep end angle.

**Cheapest test that would settle it:** a flat J plate pair on a plywood chassis ballasted to 9.3 kg, with its centre of mass raised and lowered 2 in, hung by hand winch on a 1 in bar at 20 in with a 2 in board below it, 20 approaches.
