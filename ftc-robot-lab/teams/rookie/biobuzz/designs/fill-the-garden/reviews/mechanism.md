# Mechanism review: fill-the-garden

(S) sourced, (C) computed by my script, (A) assumed. The pen, gate and two-motor drive are simple and can work. Gate torque is small (about 0.1 Nm for an 80 g bail (C, A), no datasheet checked), size limits are met as drawn, and printed parts fit a 250 mm bed (A). Set pre-loads overlap the GARDEN by 0.9 in (C).

## Findings, worst first

1. **The pen cannot place a 5th POLLEN beside our pre-loads.** The concept gives a 0.25 in window; that is for a ball set by hand. Pre-loads end at X -49.25 (C). A ball held in the pen must sit a cheek width (0.25) further right, so its centre is at -47.6 or more, which is also the last position that counts (C). Window: 0. Any build or aim error either bumps the pre-loads or misses. **Fix:** plan on 4 balls unless the strip has been cleared. A thinner 0.1 in cheek gives only 0.15 in.
2. **Oversize balls break the pen fit.** At +0.15 in diameter (A, gaps.md), 4 POLLEN need 11.8 in against 11.6 inside, so the 4th does not fit the row. Four staged balls then reach X -60.2, and the left cheek set at -60.7 runs 0.5 in into them (C). **Fix:** make the pen 12.0 in inside, and set the start position from the actual 4th staged ball (0.1 in gap), not from the corner. The 4th pre-load still counts (C).
3. **Raising the gate "1 in short" leaves no room.** The bar's centre reaches 0.96 in past the cheek tips, or 1.16 with its 0.2 in radius (C, radius read from sketch). It strikes the wall by 0.16 in. **Fix:** raise it at least 3 in short. The balls are still pushed by the back bar.
4. **The gate arms and servo have no place in the width.** Inside the cheeks, a lowered arm runs through a NECTAR at the end of the row (1.1 in from its centre, radius 1.8) (C) and takes pen width. Outside, the pen grows to about 12.6 in or more (A, 0.25 arms) and a lowered arm hits staged balls 0.1 in away. **Fix:** arms and servo outside, above 3 in at the hinge, and gate up before the pen comes within 3 in of the wall beside staged balls (same rule as 3).
5. **The drive motors are not drawn.** Two HD Hex + UltraPlanetary units end to end must share about 11.4 in between wheels and bearing blocks (A), so each must be 5.7 in or less. Their length is not in the files read and no gear ratio is chosen. **Fix:** check REV's drawing. If too long, stagger them front to back, which the 13.5 in body has room for (A).
6. **NECTAR clearances are near zero at +0.15 in.** The 3.75 in ball has 0.05 under the 3.8 deck, and is 0.05 too deep for the 3.9 pen with the bar down (C). **Fix:** raise the deck to 4.0 and deepen the pen to 4.0.

**Verdict:** fix

**Most likely failure:** The pen or gate bumps the staged or pre-loaded balls in the tight strip, so deliveries add nothing beyond the 4 pre-loads.

**Cheapest test that would settle it:** A cardboard pen (12 in inside, with side arms) on a pushed cart, a taped 23 x 2 in strip against a wall and 9 real POLLEN: set 4 pre-loads, back away, then try to add a 5th, 20 times, counting balls in the strip each time.
