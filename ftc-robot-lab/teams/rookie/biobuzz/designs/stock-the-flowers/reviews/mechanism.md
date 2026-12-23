# Mechanism review: stock-the-flowers

Positions were read from `sketch.svg` (16 px = 1 in.) with the concept's assumed sizes, then recomputed. x is measured from the frame's rear face. FLOWER sizes are sourced; ball size +/- 0.15 is assumed.

**1. The intake as drawn never picks up a ball.** The roller's lowest point is 3.83 (computed). POLLEN is 2.8 tall and NECTAR 3.6. Where each ball first meets the 47 degree ramp, the flaps are still 1.0 (POLLEN) and 0.2 (NECTAR) away. A POLLEN would have to be bulldozed about 1.7 up the ramp first, and will more likely just be pushed along. A fixed roller set low enough for POLLEN would squeeze NECTAR about 2 in. on the ramp (computed).
Fix: let the roller arm float on its rubber bands above a low stop, with the lowest point of the flaps about 2.3 above the floor. Lengthen or move the arm and ramp to suit, then recheck start size and the 24 in. length.

**2. NECTAR bridges between the lip and the backstop. "0.2 each side" misses this.** The lip reaches 0.3 into the 4.0 ring, so the gap to the backstop is 3.59 against a 3.6 ball (computed). The V fork as drawn also lets the robot run 0.5 past the intended position: its flare corners (half-width 1.9) do not touch the radius 2.4 ring until then, which puts the lip 0.83 inside and leaves a 3.06 gap. Then every NECTAR perches, and POLLEN clears by only about 0.1 to 0.4. Backing off would probably drop a perched NECTAR in, since its centre is over the ring (unproven).
Fix: shape the fork so it seats with the lip 2.0 to 2.2 short of the FLOWER centre (at or just behind the ring's inner edge). Recheck that balls roll in across the 0.47 drop.

**3. The drive motors have no proven place, and nor do the hub and battery.** The lowered lower link crosses x = 12 (the front axle) at height 2.4, 2.6 from the centre line. A motor coaxial with a front wheel therefore has about 3.8 between wheel and link. The top view draws the motors off the axle, but no drive gears are listed. No motor length is in the lab. A coaxial motor plus gearbox longer than about 3.6 past the rail's inner face fails. The lift motor and its 3:1 gears likewise get about 2.8 between tower and rail. The hub and battery are not drawn.
Fix: mock up with the real motor dimensions and draw all of it. If needed, gear the drive motors forward or back, or widen the frame toward 18.

**4. Over 24 in. mid-lift.** The fork tips extend 0.5 past the lip in the sketch: 23.7 becomes 24.2 (computed).
Fix: move the tower back 0.5, or end the fork at the lip (do this with finding 2).

**5. Height margin at the FLOWER is small.** The drop is 0.47. The ring height is 21.5 +/- 1, and 1 to 2 degrees of play or droop moves the lip 0.13 to 0.42. A fixed top stop at +50 degrees cannot reach over a high ring.
Fix: a screw-adjustable top stop with about 1 in. of spare travel, checked against the 29 in. height.

**6. Lift motor unproven, not failing.** Level torque is 2.3 N·m, or 0.77 at the gearbox output after 3:1 with no bands (computed, masses assumed). The motor and chosen cartridge must hold about 0.8 N·m without overheating if the bands are lost, or about 0.25 with bands carrying 70%.

Smaller: 3 POLLEN at 2.95 plus a NECTAR at 3.75 is 12.6 in a 12 in. hopper, and a 3.75 NECTAR has no clearance at the 3.75 lip. Widen the lip to 3.85 and lengthen the hopper or flap.

**Verdict: fix.** Nothing here needs a new concept; the intake and the fork/lip both need redrawing.

**Most likely failure:** the intake pushes balls around instead of lifting them.

**Cheapest test that would settle it:** a cardboard ramp with a drill-driven flap roller on a swinging arm, tried with both balls on TILE; then a printed top ring and backstop, releasing NECTAR off a cardboard lip at 0, 0.25 and 0.5 behind the ring's inner edge.
