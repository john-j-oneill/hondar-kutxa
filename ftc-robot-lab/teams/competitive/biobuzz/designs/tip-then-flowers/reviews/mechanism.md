# Mechanism review: tip-then-flowers

S sourced, C computed (my script), A assumed (part sizes are from memory; no datasheet read). Inches. Worst first.

**1. A POLLEN may not fit under the intake roller's core.** Axle 3.0 (A, concept), ball 2.8 (S), up to 2.95 (A). The flaps bend, but the flap-wheel hub does not. Gap under a core of radius 0.11 (bare shaft) / 0.4 / 0.6 (A): 2.89 / 2.6 / 2.4 (C). Fails if REV-41-2702's rigid core radius is over 0.2. **Fix:** check that radius. Raise the axle to about 3.5 with longer TPU flaps (radius at least 2.0 to still reach a FLOWER, C). This collides with finding 2, so set both on one rig.

**2. The FLOWER reach has almost no margin, and the roller is in the middle ring's way.** The concept's 2.65 reach puts the ball centre at 1.83, on top of the lower ring. A 2.8 ball in a 2.79 hole, 0.43 thick (S), rests on the TILE, centre 1.4, if the ring is open below (C). Reach is then 2.42 against 2.4 needed (C): 0.02 spare with zero squeeze, 0.29 short with 0.25 squeeze. The flaps also reach 4.5 high, above the middle ring underside at 3.55 (S), so they must fold. A taller axle (finding 1) with a 0.4 core would have to stand 0.4 back and need flap radius 2.35 (C). **Fix:** let the roller stick out ahead of everything on the frame, with long soft flaps. This is a reach problem only; pull force is taken as given (gap 6).

**3. The launch motor may be too slow as geared by default.** 208 in/s needs about 2240 wheel rpm if the ball moves at half surface speed (C on A). With one "3:1" (2.89) cartridge an HD Hex (6000 rpm, A) gives 2076 rpm free, at most 193 in/s. The design relies on REV-41-1600 running with no cartridge; I could not confirm it can. **Fix:** if it cannot, keep the cartridge and step up 2:1 with owned 60/30 gears.

**4. Start length is 17.8 of 18.** 0.2 spare is about 1 degree of arm angle (C); printed jaws, hard-stop play and flaps can use it. A longer roller (findings 1, 2) takes it outright. **Fix:** move the pivot forward 0.6 or start the arm steeper, and recheck.

**5. One fixed speed over 28 to 42 is a narrow target.** Drag-free, clearing lip and roof by a ball radius with 3 half-width spare: 203.5 to 214, +/-2.5% (C). Terminal speed 300 in/s: +/-1.8%. At 200 in/s no single speed covers the band (C on A). Heading and height errors of +/-1 are fine. Unproven, not failed. **Fix:** test with real balls; be ready to narrow the band to 31 to 38.

**6. Drive motors, chain and launch motor are not drawn.** The grey boxes are wheels. Rear motors end to end have 13.4 between wheels (A wheel width 1.8). The launch motor has about 3.4 between lane wall and robot side, and may need about 4 (A). Width has 1 spare (17 of 18). **Fix:** cardboard layout with real parts before printing plates.

**Checked and OK:** launch geometry and heading tolerance; wheel speed recovery between shots; arm torque; claw at floor and FLOWER heights; arm over the ring (1.6 spare); ball path clear of pivot and camera; camera sees the up CELL tags nearly head-on if pitched about 47 degrees; backwards tipping; 23.1 long and 26.3 high at reach. FLOWER placing has a 2 in front-to-back window with nothing to stop against (C); test it.

**Verdict:** fix

**Most likely failure:** the single intake roller cannot both pass a POLLEN under its core into the ramp and reach deep enough into a FLOWER.

**Cheapest test that would settle it:** one flap-wheel roller on two adjustable side plates, a printed lower and middle ring, and real POLLEN: find an axle height and flap length that takes balls both off the floor and out of the ring.
