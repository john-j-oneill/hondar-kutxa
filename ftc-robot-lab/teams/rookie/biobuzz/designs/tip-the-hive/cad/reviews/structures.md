# Structures: intake and ramp (tip-the-hive)

Hand calculations and one geometry check on `model.py` (no FEM: nothing here needed it). PETG yield 45 MPa, M3 insert pull-out 400 N, robot 10 kg are all assumed. Strategy assumed to work.

## Findings, worst first

1. **Gate finger is not held on the servo.** The spline bore (5.9 dia) runs up to h 38.9 and the head counterbore comes down to 38.8, so there is no floor. The M3 head (5.5 dia) drops through the hole; screw and finger overlap or bear nowhere (checked). The bore is also smooth, so even clamped it would hold about 0.15 N m (200 N preload, friction 0.3) against about 1.3 N m of servo (assumed). Safety factor 0. The gate cannot hold the balls or open.
   **Fix:** screw the finger to the horn supplied with the servo (2 screws), recessed so at least 2 mm stays under each head.

2. **Lower roller is a bare 8 mm rod spinning in PETG.** Belt at 1.5% stretch (print at 98.5%), TPU modulus 10 to 50 MPa: 23 to 114 N per strand, 46 to 228 N on the rod. In the two 8 x 6 mm pockets that is 0.5 to 2.4 MPa at about 0.56 m/s, PV 0.27 to 1.3 MPa m/s, against about 0.1 for dry PETG (assumed). Friction heat is 8 to 38 W; the motor gives about 16 W at most (5:1, assumed). The pockets soften and wear, and at the stiff end the motor stalls.
   **Fix:** bronze bushes (about 8 x 12 x 6, about 2 mm of wall left below) in both pockets, and print the belt nearer 99.3%.

3. **Nothing attaches the module to the drive base.** The side plates have holes only for braces, the lap and the bench feet. Every load below ends there, and lifting or a collision has no defined path. No safety factor can be given.
   **Fix:** design at least two M4 or two pairs of M3 per side plate into the drive base, one pair near the front brace.

4. **Flap axle is a 322 mm span of 8 mm rod across the front.** A push of about 190 N at mid span bends it for good (mild steel, 300 MPa, assumed). Its spacers top out at z 88, 2 mm under the FLOWER middle ring (90, and FLOWER heights are uncertain by far more), so a drive-in can load it. It is also the obvious handle: 10 kg lifted at the middle gives 160 MPa and 1.7 mm sag (factor 1.9, under 1 with a jerk).
   **Fix:** mark a proper lift point on the frame and say "not the axle". If the ring height comes out low, move to a 10 or 12 mm axle or shorten the span.

5. **Front side plate hangs on one brace.** A 200 N sideways knock outward on the nose (y 207) levers about the lap: about 680 N of pull on the low brace's two inserts, 340 N each, factor about 1.2. A hooked nose or a hard spin into a wall can do this. Head-on hits are in-plane and fine.
   **Fix:** a second front brace near y 160, or the drive-base screws of finding 3 placed there.

6. **D flats on the upper roller rod.** Motor stalled on a jam: 1.08 N m at the gear. The flat is 0.7 mm deep and 4.5 mm wide, giving about 27 MPa in the PETG bore (factor about 1.7, less with a loose or uneven hand-filed flat, and it rounds out with repeated reversals).
   **Fix:** a longer flat plus an M3 set screw onto it through the gear hub, or a hex or D-profile bought shaft.

**Checked and fine:** gear teeth at stall (about 8 MPa), motor hex, motor mount screws, braces when lifting by the channel walls (a few N per screw), head-on hit on the channel wall noses.

**Not covered:** fatigue, PETG creep under belt tension, loose screws, print quality.

## Ending

- **Weakest part:** gate finger attachment, any load from the queued balls, safety factor 0.
- **How sure:** certain for finding 1 (it is in the geometry). Finding 2 depends most on the belt's real tension (TPU modulus and print length).
- **Break test:** print the finger, fit it to the servo with its M3x8, pull the tip with a luggage scale. Predicted: it lifts off or spins at almost no force. The horn version should hold about 30 N at the tip (servo stall) without breaking.
