# Mechanism review — flower-claim v2.5 (recheck after the registration and stops round)

Units inches and degrees unless noted. Tags: **[S]** sourced, **[C]** computed here (my runs of `analysis/registration.py`, `contacts.py`, `excess.py`, `scripts/flight.py` and `scripts/layout.py`), **[A]** assumed. I did not re-derive the arm moments from masses (`layout.json` has none). I did not open `sketch.svg`.

## Numbers still missing (not in `inventory/`)

1. **Rated torque or tooth strength of REV-41-1332 (30T) and REV-41-1335 (60T).** The vendor publishes none (coach). At hold the 30T carries 1.24 N·m (shoulder at PLACE; the SCOOP stop carries that hold) and 2.2 N·m (elbow at STOW and PLACE, motor-side) [C]. The designer's 5.06 N·m elbow need gives 2.8 N·m motor-side. Fails if the rating is below about 2.8 N·m.
2. **Core HEX continuous torque and thermal limit.** Only stall is listed. The elbow holds 3.93 N·m at STOW, about 2.2 N·m motor-side, roughly 68 % of stall, and the shoulder holds 1.24 N·m at PLACE [C]. Every power-on hold heats the motor. Fails if continuous torque is below these holds.
3. **Ball masses** (gaps #5). Moments scale with cargo; the design uses 60 g NECTAR [A].

Resolved: the REV-41-3334 rotation is 270° by default [S `motor_specs.csv`]. The trap panel needs about 112° [C].

## Earlier findings, now

1. **NECTAR dump misses the bore:** fixed in mechanism (vertical release, no tilt).
2. **SCOOP capture needs 37 to 44 in/s:** fixed (closed panels form the floor; reverse capture at about 5 in/s). Reversing one ball is still untested.
3. **POLLEN queue, blade in the scoring volume:** moot.
4. **Actuator specs:** partly fixed. Gear rating and continuous torque are still missing (numbers 1 and 2).
5. **Tongue tolerance:** moot.
6. **Stop wall ride-over:** fixed. The wall is 2.1 tall, above the seated max NECTAR centre (1.88) [C].
7. **Registration did not touch the backstop (v2.4, 0.71):** fixed in geometry. `contacts.py` gives 0.00 between each lug fin and the backstop face, and between the front plate and the backstop at |y| 1.95 to 2.0 [C]. See finding 1 for what the contact buys.
8. **nearest_x:** an assumption (coach). The real limits are the backstop face (142.89) and the perimeter (144) [S, C].

## Findings, worst first

1. **The head seats on a rookie's first try only 8 to 26 % of the time, unless a lead-in chamfer is added.** `registration.py` gives seat rates of 0.26, 0.16 and 0.08 at lateral aim sigma 0.3, 0.5 and 1.0 in, with the layout's prong clearance of 0.10 and no chamfer [C]. The 0.68 the designer quotes needs a 45° chamfer with a 0.5 in capture that is **not drawn in `layout.json`** (`contacts.py` shows no chamfer, and the designer labels it assumed). The aim sigma of 0.3 to 1.0 in is assumed, not measured. Once seated, the hit rate per release is 0.91 (my Monte Carlo, 400 000 tries, x sigma 0.066 [C]). `flight.py` uses 0.82 for the same stand, which is also fine. So the per-release hit is 0.91 only after seating, and the chance of a first-try seat decides the rate: 0.14 at σ 0.5 without a chamfer, 0.62 with one [C]. The by-eye drop was 0.07. **Fix:** draw a 45° lead-in chamfer on the prongs or fins, capture 0.5 in, and check it in `contacts.py`. That is a small change; its rules check on contact stays with the coach (match-65/57).
2. **Arm length at SCOOP and forward reach, if the arm over-travels.** Length at SCOOP is 23.89 at zero over-travel, 23.99 at 0.5°, 24.29 at 2° [C, `excess.py`]. The 24 limit is crossed at about 0.55° of elbow over-travel. There is no elbow stop at SCOOP. Forward reach is 26.65 if the shoulder goes below its DROP angle (77.07) with the elbow at its PLACE stop [C]. That needs no stop at DROP, only over-travel. Smallest fixes, untested: an elbow block at SCOOP, and a shoulder stop on each post at about 77°. Check each with `excess.py` before drawing. If neither is mountable, a software limit on shoulder and elbow is the fallback, and the rules question stays with the coach.
3. **The head's lower edge sits below the backstop top.** Plate underside 22.22, backstop top 22.75 [S layout, C]. The front edge is at the registration plane beside the aperture (|y| 1.95 to 2.0). A max NECTAR (radius 1.875) leaves about 0.035 of lateral room in the 3.82 aperture on each side [C]. A seated ball's y offset is ±0.15 (rails) [C]. Contact with the plate edge during the drop is not checked by `flight.py`. Test: a drop through the printed head at the rails' extremes.
4. **Holds now sit on the motors.** The shoulder stop moved from STOW to SCOOP. STOW is now motor-held by the elbow at 3.93 N·m (68 % of stall motor-side) and the shoulder at 1.19 N·m [C]. Power-off back-drive through the 72:1 gearboxes is untested. Missing number 2.
5. **Elbow share rose to 0.79** (designer: 5.06 N·m needed of 6.4 at 2:1). The margin is small, and a failure here drops the cargo at PLACE. Test: hang the design cargo at PLACE on the bench.
6. **Rear shelf:** 1.0 past the deck edge, bolted with a 0.2 in overlap [A]. The bolt pull-out is not sized.

Not checked: the route under the HIVE frame (PLACE head 28.44 high against 29 is fine, but the 28 in pass-under line in gaps #10 is not checked against the field).

**Verdict:** fix

**Most likely failure:** the head does not seat on a rookie's first try (about 84 % of first approaches without a chamfer), so the release happens off the backstop and misses the bore.

**Cheapest test that would settle it:** a printed head and backstop on the bench. Fifty rookie approaches, with and without a 45° lead-in chamfer, recording the seat rate and the drop landing. Also hang the design cargo at PLACE to measure the elbow hold.
