# Mechanism review: claim-the-flowers (recheck after fix round)

(s) sourced, (c) computed by me, (a) assumed. Inches. No layout clash breaks the concept.

## Earlier findings
| Finding | Status |
|---|---|
| 1. Drive motors did not fit beside the tray | **Fixed**, stacked above the V and clear of the sweep in the layout (c). One condition, item 3 below |
| 2. Tips on braking | **Fixed.** Front axle moved forward; I get 0.47 g raised at 1.0 kg and 0.41 g at 1.8 kg (a masses; concept says 0.55 and 0.47) |
| 3. Roller grip | **Partly.** Soft flaps, untested, and now a fit problem, item 2 |
| 4. Entry into the ring | **Partly.** V adjusts; drop test still needed |
| 5. Racking | **Fixed** by the rear crossbar; wobble test remains |
| 6. Release finger | **Fixed** as far as a drawing can; slotted mount |

## What is still wrong, worst first
1. **Roller servo hits the lift** (left tower, both arms, tubing; my sweep missed this before, and the concept's still omits the arms). The servo body size is sourced, so this is real. Fix: move it inside the tray, left of the finger servo above balls 1-2, about 1.5-2 behind the roller, driving it by two printed spur gears or an O-ring; shorten the flaps to make room for the drive. This adds parts, and needs a layout check.
2. **The flap roller squeezes too hard on the floor.** A 3.6 ball tops out 0.05 under the axis and a 3.75 ball 0.1 above it (c, rails 0.15 thick, a), so any hub or shaft jams it. Fix: rails 0.5 thick and axis at 4.0 above the rail underside. Floor squeeze becomes 0.85, lifted stays 0.5, and the raised top goes from 28.2 to about 28.55 of 29 (c).
3. **The lift motor has only about 4.6 of length** where drawn: its sprocket sits mid-robot and the drive chain is outboard (c from layout; motor sizes are placeholders). The "9.3 room" holds only if the lift sprocket moves to the far end of the cross shaft. Do that, and slot all motor plates to tension the chains.
4. **40T sprockets sit 3 outboard of the arms on 5mm hex stubs.** The layout is clear there, with the motor plate as second bearing. At 1.75-3.15 N m per side before tubing, twist drops the lip 0.2-0.35 with steel and 0.55-1.0 with aluminium (c, material a). Against the 1.0 ring clearance, use steel or have the tubing carry most of the weight while the tray still rests down.
5. **Gaps too tight for printed parts:** arms to roller shaft 0.05, to tray walls 0.10 (layout). Fix: trim the shaft and space the arms out 0.15 (towers have room).

Hub and battery standing above the pods is harmless. Motor length and torque are still in no file here: check the datasheet before printing.

**Old verdict:** fix

**New verdict:** fix (items 1-3 are small changes to make before printing)

**Most likely failure:** NECTAR does not feed cleanly under the flap roller onto the slotted rails.

**Cheapest test that would settle it:** a bench tray with two rails and a flap roller on an adjustable axis: feed, lift, tilt and release real NECTAR 30 times.
