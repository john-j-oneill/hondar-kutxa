# Mechanism review — flower-claim v2.3 (recheck after the layout round)

Units inches and degrees unless noted. Tags: **[S]** sourced, **[C]** computed here (my own script, not the concept's), **[A]** assumed. I re-derived the hit rates, the wall ride-over, the bore window, the reach and the gear forces. I did not re-derive the arm moments (6.70 and 4.02 N·m): `layout.json` has no part masses, so I took them from `poses.py` and checked only the conversion to motor torque. `flight.py` was run on `flight.json` with `flight_shared.json`.

## Numbers to look up first (missing from `inventory/`)

1. **Rated torque or tooth strength of REV-41-1332 (30T) and REV-41-1335 (60T) plastic gears.** Not in `inventory/`. The 30T pinion on the Core HEX output carries 2.07 N·m (shoulder hold, static) and 2.23 N·m (elbow, at PLACE) [C]. That is 184 and 199 N tangential on a 22.5 mm pitch circle. The design fails if the rating is below about 2.1 N·m (shoulder) or 2.3 N·m (elbow).
2. **REV-41-3334 rotation range.** Not in `motor_specs.csv`. The blade needs 231° of its 270° (assumed) [A]. The design fails below 231°, and then needs the crank-slider.
3. **Ball masses** (gaps #5). Cargo scales every moment. The design uses 60 g per NECTAR [A].

`motor_specs.csv` also contradicts itself for REV-41-3334. The note gives 13.5 kg·cm and 1.638 N·m at 7.4 V, but 13.5 kg·cm is 1.324 N·m. The stall figure used (1.324) follows the first number. The wrist margin (0.19 needed) holds either way.

## Earlier findings, now

1. **NECTAR dump misses the bore.** Fixed in the mechanism: the release is vertical from a closed-panel lane, with no ramp and no dump tilt. The accuracy problem remains. See new finding 1.
2. **SCOOP capture needs 37–44 in/s.** Fixed: closed panels form the floor, and capture is a reverse at about 5 in/s with no entry speed. Reversing two balls is still untested (bench #3).
3. **POLLEN queue feeds one of three.** Moot: there is no queue. One lane ball and three rack balls are hand-loaded, and POLLEN is never scored.
4. **Blade hangs in the scoring volume.** Fixed: the blade is a linear pusher at head level, z 23.8 to 25.0, above the ring top (21.5) and the backstop top (22.75) [S, layout.json].
5. **Actuator specs missing.** Partly fixed. The gas spring is gone and the shoulder is 4:1, share 0.65. The elbow is 2:1, share 0.70 (the earlier 1.10× is gone). The wrist servo is now in `motor_specs.csv`. Still open: numbers 1 to 3 above.
6. **Tongue tolerance stack.** Moot, since the tongue is gone. The head floor (23.80) clears the single +1 backstop top (23.75) by 0.05 [C]. The double +1 top (24.75) reaches the head by 0.95. Still standing: new finding 5.

## New findings, worst first

1. **A drop hits the bore 4 to 11 percent of the time.** The window for the centre of a NECTAR is [−0.125, +0.015] for the largest ball (0.14 wide), [−0.20, +0.09] for the mid ball (0.29 wide), from the Ø4.0 ring and the backstop face at 1.89 [S field-52/67, C]. Stand-off error is 1.5 one sigma for a rookie driver [A, flight_shared]. `flight.py` gives hit rates of 0.04 low, 0.07 mid, 0.20 high. My Gaussian check gives 0.04 at 1.5 in and 0.11 at 0.5 in for the largest ball [C]. Fix: a passive stand-off registration (a stop that makes the stand-off repeatable to about ±0.1 in). Whether it is legal to touch the FLOWER is a rules question, not checked here. That is not a small change in this design, so this is not a kill by the numbers.
2. **The stop wall sits below a NECTAR's centre, so a NECTAR can ride over it.** `layout.json` gives the wall as 0.07 × 8.4 × 1.5, standing on the lane floor. The top is 1.5 above the floor [S]. A NECTAR's centre is 1.73 to 1.88 above the floor [S]. The concept's claim that the crown stands 0.12 above a seated max ball is not in `layout.json`. Ride-over needs a horizontal push of 1.5 N (min), 2.0 N (mid) or 2.9 N (max) [C]. A position-holding blade servo can push with up to its stall of about 52 N at its 1.0 in radius [C]. Fix: make the stop wall at least 1.95 above the floor. That adds 0.45 in, and PLACE high becomes 28.5, inside 29 [C].
3. **The head reaches past the field limit used in the flight model.** The stop wall's front face is 1.94 ahead of the aperture centre in `layout.json` [C]. The flight file uses 2.16. At PLACE, the head front is at x 142.85 against `nearest_x` 142: 0.85 over, or 1.1 over on the flight file's figure. A centred max NECTAR needs about 1.9 in of stop, so no aperture-over-bore layout of this head meets 142. If `nearest_x` is a rule, the concept fails as drawn. This is a coach and rules decision, not a mechanism fix.
4. **Hold torque sits on bought 30T pinions with no rating.** See the first missing number. Fix: if the rating is short, put a hard stop at PLACE so the post carries the hold (the concept's own method), or use a stronger pinion.
5. **The head can land on a double-high backstop.** The head bottom (23.80) meets a backstop top at 24.75 by 0.95 [C]. Scoring contact is legal [S match-72], but it can move the stand-off that finding 1 needs. Test on the match-day flower (T405).
6. **Rack balls overhang the rear deck edge by 0.75 (still standing).** `layout.json` puts the rack at x −6.6 and the deck edge at −7.25, so the POLLEN reaches −8.0 [C]. Fix: a rear pocket on the rear crossbar.

Not checked: whether the route passes under the HIVE frame, since the PLACE head is 28.08 high against the 28 pass-under line (gaps #10). The concept says it does not; I did not check the field geometry.

**Verdict:** fix

**Most likely failure:** the drop misses the bore. A rookie's stand-off error of about 1.5 in puts roughly 9 drops in 10 off a 0.14 to 0.29 in window, and the ball lands on the backstop or outside the ring.

**Cheapest test that would settle it:** a drop rig with a printed Ø4.0 ring and backstop face at 1.89, 50 drops of a real max NECTAR at aim errors of 0, ±0.1 and ±0.2 to measure the window. Then 20 rookie parkings at PLACE, measuring where each drop lands. Ask the coach to decide whether `nearest_x` 142 is a rule (finding 3) before the rig is built.
