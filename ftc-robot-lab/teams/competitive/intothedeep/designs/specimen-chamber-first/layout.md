# specimen-chamber-first: blocky layout

90 parts (58 sizes assumed), 7 motors, 5 servos, matching `concept.json`. x_c below is the concept's x (back from the chassis front). Robot size limits pass in every pose. Three overlaps remain, all in one pose.

## Does not fit
- **CLIP seating, "pull to 25"** (`chamber_pulled_25`): the SAMPLE overlaps the HIGH pipe by 1.3 cu in and each jaw by 0.11. The grip point is at the pipe's x (both x_c -2.5), so the pull drives the claw into the pipe. With my upright SAMPLE it stops near grip 27.75 (26.75 lying flat). The result depends on the CLIP's shape, which nobody has: only a CLIP that puts the pipe well away from the SAMPLE would allow 25.

## Fits only under a condition the concept does not state
- **Intake claw reach:** to touch the floor from the slide (pivot z 5.4) it needs 5.3 from pitch axis to jaw tips; the sketch draws 2.8, which stops 2.6 above the floor. At 5.3 and level (as sketched), the claw reaches x_c -5.0 and the start box is 19.0 long (limit 18). At start it must be tipped down at least 36 degrees (I used 60: 17.5 long). The servos are not commanded at INIT, so something must hold that angle.
- **Lift motors** cannot drive the slides directly: two 3-cartridge motors (4.72 with boss) end to end need over 9.4 plus couplers; there is 9.0 between the slides. I staggered them as the sketch does (x_c 7.15, 9.05) with chain runs, which are not in the bought list (it has couplers). The intake motor, drawn under its slide, needs a chain too.
- **Climb:** the claw must be level or higher; tipped 60 degrees it goes 0.6 below the floor mid-climb.

## Fits, closest clearances
- Start 17.5 x 16 x 16.3. Leaning prong to front wheel 0.07; battery to intake slide 0.09; lift motor to lift motor 0.18.
- Chamber approach at 28: SAMPLE 0.25 above the HIGH pipe (the CLIP already straddles it).
- LEVEL 2: deflected tongue to rung 0.06; tongue to hook 0.25; hook tip to rung 0.3; hook to post 0.28. Latched lowest point 2.9; closest to barrier 1.8 (0.67 at the crown). HIGH RUNG 7 or more away.
- Held SAMPLE crosses the barrier with 1.6 to spare. Extended lift and intake: 39.0 x 16 (limit 42 x 20).

## Text and sketch disagreements
- Start length is 17.5, not 17.1: the hook tip's inner face is at 13.6, its outer face at 14.0.
- Extended length 39.0, not 36.1 (longer claw, level). Height 35.2, not 33: the last slide stage travels with the claw.
- Width: text 16, sketch wheels give 15. Wheels moved out 0.5. Signs are drawn at y +/-10; I put them on the side plates as the text says.
- Battery is drawn 2.2 x 5.6; the real pack (4.47 x 3.56 x 0.91) is stood on edge.

## Not placed by the concept (my choice)
Heights of battery, lift motors, intake motor and cross members (two, 15 mm extrusion); intake servos, colour sensor, prong servo and its gears; webcam (outboard of the left column, on its side, z 11 to 14); limit switches (behind each slide base); switch at x_c 11.8. Motor, battery and servo mounts are not modelled. Cartridges for drive and intake: 2.

## Depends on placeholders or assumptions
Wall 11 high; SPECIMEN held with its long side upright and the CLIP under it; slide cross section; mecanum width 1.6; jaw shapes. The submersible's top member (height not given) is not modelled, so lift height near it is unchecked. The climb poses are static, with pitch from floor contact or CG (6.5, 4.4) under the rung; they do not show the motion works.
