# Mechanism review: claim-the-flowers

(s) sourced, (c) computed by my script, (a) assumed. Inches. x runs forward from the robot's rear.

**Holds up:** tray swing clears the bridge and V (c); lift torque 2.8-6.3 N m for 0.8-1.8 kg lifted (a, c), 0.7-1.6 at the cross shaft before tubing; the lip stops 2.9 short of the backstop (c), so tray sag cannot hit it. The motor's torque still needs its datasheet (want 5 N m or more at the gearbox output).

## Findings, worst first

1. **The drive motors have no place to go.** The sketch puts them in 2.4 wide pods at the rear wheels. The tray sweeps everything between the arms (±2.75) over the rear and middle. A motor on the wheel axis gets 3.55 of length inboard of a wheel, or 5.05 if the robot is widened to 18 (c). Motor plus UltraPlanetary length is in no file; I expect more than 3.55 (a). **Fails if the REV-41-1600 assembly is longer than 3.55.** Fix: mount both motors crosswise above the V at about x 15, z 12.5, which the sweep misses (c), and chain to the rear wheels (more sprockets and chain). Check the hub and battery in the 2.4 pods against their datasheets too.
2. **It tips forward more easily than stated.** Front omnis are drawn at x 11.5, with towers, bridge and lift motor ahead of them. Raised, braking tips it at 0.22-0.31 g for 1.8-0.8 kg lifted (a masses), not 0.4; with finding 1's motors up front, about 0.1 g. Fix: move the omnis to x 15.5 (nothing is there at wheel width). That gives 0.36-0.43 g even with the moved motors (c). Keep slow mode.
3. **The roller may not pull NECTAR in or push it out.** A 1.5 roller with a 3.25 gap meets a 3.6 ball at 30° from vertical, so it drives the ball only if friction exceeds 0.59 (c); 0.43-0.73 for 3.45-3.75 balls. TPU on polyethylene friction is unknown, probably lower (a). Fix: a soft flap or surgical-tubing roller that hooks the ball, same axis and servo.
4. **Entry into the ring is untested.** A clean pass needs the ball within ±0.2 of centre, so leaving the lip at 5.7-8.6 in/s (c). Otherwise it strikes the rim. From 1.0 short it should be deflected inward, but bounce and side error are unknown. Smallest change: make the V position adjustable (±1) so the lip distance can be tuned.
5. **Racking and wobble.** Pods join only at the front bridge. Pivot play of 0.02-0.04 gives 0.2-0.3 at the lip, and 1-3° of chain and gear slack gives 0.13-0.4 (a, c). That is within the 1.9 clearance over the ring, but sway affects aim. A low rear crossbar **does** fit: x 0-1.8, z 0.25-1.1 is under the whole tray sweep (c). Add it. The one-piece bridge (about 12 wide, a) must go diagonally on a 256 bed or be split.
6. **Release finger.** It has to land between two touching, uneven balls 4.4 behind the lip. They can roll back slightly to let it in, so this is probably workable. Fix if it rides up: slot the servo mount fore and aft, use a narrow rounded finger.

**Verdict:** fix

**Most likely failure:** the drive motors do not fit beside the tray, and moving them forward without moving the front wheels makes the raised robot tip on braking.

**Cheapest test that would settle it:** hold a real HD Hex with its UltraPlanetary against a full-size cardboard cross-section (3.55 gap); then spin a printed roller over a NECTAR on a flat board to see if it feeds.
