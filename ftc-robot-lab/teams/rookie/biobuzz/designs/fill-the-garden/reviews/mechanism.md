# Mechanism review: fill-the-garden (after the fix round)

(S) sourced, (C) computed, (A) assumed. d = inches behind the cheek tips. The pen, the over-the-top gate and the two-motor drive work and fit on paper. The layout reports no overlaps.

## Earlier findings

| Finding | Status | Check |
|---|---|---|
| 1. No 5th ball beside the pre-loads | Accepted | The concept now plans on 4. The limit remains. |
| 2. Oversize balls (2.95) | Fixed | 11.8 in a 12.0 pen (C). Started from the real 4th staged ball, the 4th pre-load still reaches into the strip (C). |
| 3. Raised gate clips the wall | Fixed, relies on the driver | Flap reaches 0.60 past the tips at about 25 degrees (C; concept says 0.56). Raising 2 in short leaves 1.4. |
| 4. Arms and servo had no width | Fixed | Arms at 4.8 pass over the back bar (top 4.5) and the balls; flap is 0.1 inside each cheek (C). |
| 5. Motors may not fit | Fixed | Side by side, each has about 11 in of length. Fails only if the cross-section reaches 2.8 (A; check REV's drawing). |
| 6. NECTAR clearances | Fixed, barely | 0.25 under the deck, 0.05 in the closed pen (C). The flap would only rest on an oversize ball. |

## What is still open, worst first

1. **The raised gate may fall before INIT.** It must be placed raised, tips on the wall. Gravity puts about 0.1 Nm on the hinge (C; 100 g of flap and arms, A), and an unpowered servo's holding torque is unknown. If it drops, the flap rests on the wall, and powering up drives it into the wall and shoves the robot back up to 0.6 in. **Fix:** tighten a lock nut on the pivot bolt until the gate stays up by itself; check the servo still lifts it.
2. **Cheek joints are not designed.** A 0.25 in cheek takes every wall hit, 4.2 in out from its screws, with 0.1 in to the flap. A bent cheek catches the flap on its top. **Fix:** a flange outboard at the back bar end (behind d 2.95, so it misses staged balls), two screws each.
3. **Flap arms are thin** (0.2 deep, placeholder): about 0.08 in of sag (C, A). Harmless; make them 0.4 deep.
4. **AUTO turn after 6 in back:** the nearest cheek corner comes to about 4.6 in off the wall (C; turn centre at the rear wheels, A), against pre-loads reaching 4.2. **Fix:** reverse 8 in.
5. **Build details:** the 135 mm hex shafts must be cut into short stubs (layout), and the front inner supports are not in the printed list. The offset rear axles are only needed if the motors are too long to sit in line (10 of 12.2 at the placeholder 4.35, A); a common axle removes the scrub.

## Layout items

- **Gate swing against a wall:** cleared by finding 1 and the 2 in rule. Does not break the concept.
- **Pen 0.8 past the strip's end:** harmless. The pre-loads can all sit in or partly in the strip.
- **Tight fits** (0.05 NECTAR, 0.10 flap and staged ball): print tolerance can use them up. Widen or file at build; the 0.10 to the staged ball depends on setting by the feeler.

**Verdict:** old **fix**, new **keep**

**Most likely failure:** A delivery or setup nudges balls in the tight strip, through a skewed approach or a gate that has dropped or snagged.

**Cheapest test that would settle it:** Print one cheek, the flap and arms, mount them with the servo on cardboard, check the gate stays up unpowered and closes freely, then push it on a cart to a taped strip 20 times with real POLLEN.
