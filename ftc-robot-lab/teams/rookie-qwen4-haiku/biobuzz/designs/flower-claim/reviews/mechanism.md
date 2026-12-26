# Mechanism review — flower-claim v2.4 (recheck after the v2.4 round)

Units inches and degrees unless noted. Tags: **[S]** sourced, **[C]** computed here, **[A]** assumed. I re-derived the registration geometry, the hit rates (my own Gaussian check and `flight.py` on the new `flight.json`), the wall ride-over, the bore window, the reach and the gear and hold torques. I did not re-derive the arm moments (6.70 and 4.02 N·m): `layout.json` has no part masses. I did not open `sketch.svg`.

## Numbers still missing (not in `inventory/`)

1. **Rated torque or tooth strength of REV-41-1332 (30T) and REV-41-1335 (60T).** The vendor publishes none (coach). The 30T pinion on the Core HEX output carries 2.07 N·m (shoulder hold) and 2.23 N·m (elbow hold at PLACE) [C]: 184 and 199 N tangential on a 22.5 mm pitch circle. Fails if the rating is below about 2.1 or 2.3 N·m. The concept's acetal Lewis figures (30 MPa allowable) are assumed and unsourced.
2. **Core HEX continuous torque and thermal limit.** `motor_specs.csv` lists stall only. The elbow holds 2.23 N·m, 70 % of stall, for the whole scoring time at PLACE, and the shoulder holds 1.24 N·m at PLACE [C]. Fails if continuous torque at that load is below the holding need.
3. **Ball masses** (gaps #5). Every moment scales with cargo. The design uses 60 g per NECTAR [A].

Resolved since the last review: the REV-41-3334 rotation is 270° by default [S `motor_specs.csv`, vendor note]. The blade is gone, so its 231° need no longer applies, and the trap panel needs about 112° [C].

## Earlier findings, now

1. **NECTAR dump misses the bore:** fixed in mechanism (vertical release, no tilt). The accuracy problem is still the main failure. See new finding 1.
2. **SCOOP capture needs 37 to 44 in/s:** fixed (closed panels form the floor; reverse capture at about 5 in/s). Reversing one ball is still untested (bench #3).
3. **POLLEN queue:** moot (no queue; POLLEN not scored).
4. **Blade hangs in the scoring volume:** moot (blade removed).
5. **Actuator specs missing:** partly fixed. Shoulder 4:1 (share 0.65), elbow 2:1 (share 0.70), wrist servo sourced. Gear rating and continuous torque still missing (numbers 1 and 2).
6. **Tongue tolerance stack:** moot (tongue gone). The head's front edge (1.85 bore-relative) stays field-side of the backstop face (1.89), so the plate never overlaps the backstop in x [C].

## Findings, worst first

1. **The registration stop does not touch the backstop at nominal height.** The v2.4 claim is a 0.71 hit rate with the head front "registered on the backstop", assumed 0.1 in repeatable. The stop wall is a vertical face 2.1 tall with its bottom at the lane floor, 23.80 at PLACE [S layout.json; floor = lane top, per the flight model]. The backstop top is 22.75 nominal, 23.75 at the single +1 extreme [S field-54/62]. The wall's bottom is therefore 1.05 above the nominal top and 0.05 above the single-extreme top. The wall reaches the backstop face only if the backstop top is at about +1.05 or higher, which is past the single extreme. So the head does not register at nominal or single-extreme heights, and the 0.71 has no contact to act on [C]. The by-eye drop stays at 4 to 20 percent (`flight.py`: 0.04 low, 0.07 mid, 0.20 high). My Gaussian check at 0.1 in gives 0.52 (max NECTAR), 0.85 (mid), 0.97 (min) for a registration that worked. Fix: a front lip hanging about 0.7 in below the head's lane floor, at bore-relative x 1.70 to 1.89, reaching down to about 22.7, so its front face meets the backstop face when the head is pushed in. That is a small change, but it has to be drawn and checked against the scoring volume (z 21.5 to 22.75) and the rules on contact (the designer cites match-72). Until then, treat the scoring as the by-eye numbers.
2. **Stop wall ride-over:** fixed. The wall is now 2.1 tall, above the seated max NECTAR centre (1.88) [S layout.json, C]. The blade is gone, so the 52 N servo push no longer applies.
3. **Head reach past the flight limit `nearest_x`:** `nearest_x` is an assumption, not a rule (coach). The real limits are the backstop face at x 142.89 and the perimeter at 144. The head front is 1.1 in clear of 144 [C]. The flight script still exits 1 on the 142 assumption only (by-eye 1.1 in over, registered 0.9 in over). Keep the 142 as a shared assumption to revisit, not a mechanism fault.
4. **Gear strength:** open. The 30T pinion carries 2.07 to 2.23 N·m at hold, with no rated figure (missing number 1). If the rating is short, add a hard stop at PLACE, which the concept rules out for the sweep, or use a stronger pinion.
5. **Hold at PLACE is motor-held for the whole scoring time:** the elbow at 70 % of stall, the shoulder at 1.24 N·m (about 40 % of its 3.2 N·m stall at the motor) [C]. Missing number 2. Power-off back-drive through the 72:1 gearboxes is untested.
6. **Rear shelf:** the rack shelf is 1.0 past the rear deck edge, bolted with a 0.2 in overlap [A]. The bolt pull-out is not sized; the balls sit inside the shelf edge (POLLEN reaches −8.0, shelf edge −8.25) [C]. Minor, but the shelf bolt is the only support.

Not checked: the route under the HIVE frame (PLACE head 28.08 high vs the 28 in pass-under line, gaps #10); field geometry was not re-read.

**Verdict:** fix

**Most likely failure:** the by-eye drop still misses the bore about 9 times in 10, and the registration the v2.4 hit rate depends on never engages at nominal heights, so the 0.71 does not stand.

**Cheapest test that would settle it:** measure the backstop top on the match-day flower (T405), then print the front lip and drop 50 max NECTARs through a rig with the lip registered against a printed backstop face at nominal height. Ask the coach to rule on the lip's contact with the FLOWER before the rig is built.
