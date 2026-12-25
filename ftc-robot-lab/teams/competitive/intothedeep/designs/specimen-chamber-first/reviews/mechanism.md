# Mechanism review: specimen-chamber-first

Robot frame as in concept (x back from front face, z up, in). Numbers computed by my script. Sourced: field heights, barrier size, rung 1 in. Assumed: concept sizes, 12 kg, rung centre 14.4 from field centre (picture, +/-1), link 0.3 thick.

**1. HIGH RUNG cannot be hooked with the straight link drawn.** Hanging from the LOW RUNG tongues, the HIGH RUNG centre is at (7.5, 29.7). With the carriage pivot at (5, 24.5), that is 5.8 from the pivot and 64 degrees up, inside the 7.6 link. The servo swing hits the rung from below after about 58 degrees and never reaches 71. No pivot height in the lift range fixes it: a high pivot blocks the swing, and a low one leaves the hook under the rung. LEVEL 3 fails. *Smallest change:* a J-shaped link whose shank drops about 3 below the pivot-to-seat line, with a riser behind the seat. A trial outline clears the swept rung (1.0 to the centreline; 0.75 needed). Its other clearances (at rest, LOW RUNG, tongues, column) are unchecked.

**2. LOW RUNG pull: hook is short, and the barrier blocks the motion.** With the rear wheels (rear edge 12.68) on the barrier, the rung is at x = 13.0, 8.0 behind the pivot. The link is 7.6, so the hook stops 0.4 short of the rung centre. Where it does catch, the robot cannot roll back, so the link lifts it at a shallow angle. Horizontal load into barrier and carriages (W/tan a):

| Pivot to rung | Link angle | Load |
|---|---|---|
| 8.0 or more | none | hook short |
| 7.5 | 9 deg | 720 N |
| 7.0 | 23 deg | 280 N |
| 6.5 | 31 deg | 195 N |

The rung position alone spans 7 to 9. Once the wheels clear the barrier, the robot also swings about 5 in inward, on a SUBMERSIBLE not known to be fixed. *Smallest change:* move the link pivot back to x = 6.5 on a bracket (d = 6.5, stop near 82 degrees, hole row for +/-1). The resting tip is then at 14.1, so the start length is 18.1 with the claw at -4: shorten the claw arm by 0.2 or more. About 195 N side load remains; rate the slides for it.

**3. The claw can push down only about 30 N (7 lbf).** The claw is at x = -4 and the rear axle at 11.2. With CG at 7.5 and 12 kg, the front wheels lift at 29 N (24 to 47 N for 10 to 14 kg and CG 6 to 7.5). Past that, "pull down to 25" tips the robot instead of seating the CLIP. The CLIP force is unknown. *Smallest change:* measure it before fixing the stroke. If over about 20 N, seat the CLIP by driving forward with it turned to push horizontally (needs a different claw angle and CLIP orientation).

**4. Packaging and CG are not shown.** A 13 in chassis with the rear cut away must take 7 motors, 2 hubs, battery, lift drives and an 11.3 slide through the middle. The sketch draws almost none of these. The listed mass gives CG x = 7.1 against 7.5 wanted. An error of 1.65 pitches the hanging robot 13 degrees, past the stated 12. *Change:* a scaled top view with every motor, before CAD; put the battery as far back as the ramp allows.

**5. The elastic link stop needs a very large travel.** As the robot is raised off the LOW RUNG tongues (step 3), the rung stays under the link until the pivot reaches about 20.9. The link is then pushed to about -71 degrees before it clears and springs back. *Change:* design the stop and servo string for 70 degrees or more of downward yield (redo for the J link), or pull the links up and rearward clear by another means.

**Checked, no problem found:** start box as drawn (17 long); SAMPLE in the 4.2 mouth, even diagonally (3.8); lift travel 18.3 of 19.2; LEVEL 3 height (bottom 21.8); ramp slide-off of about 6 in (needs only about 40 N extra lift, friction ignored). Not checked: belt and carriage ratings, gearbox cartridge load, CLIP and claw grip, intake in a pile.

- **Verdict:** fix
- **Most likely failure:** the climb: as drawn the links cannot get over the HIGH RUNG, and the LOW RUNG catch against the barrier jams or misses.
- **Cheapest test that would settle it:** a full-size cardboard or plywood side view with two pinned rungs (20 and 36), a 2 in barrier block, and the link on a pin; slide the pivot and chassis through steps 1 to 4 by hand. Separately, spring-scale a real CLIP onto a 1.05 pipe.
