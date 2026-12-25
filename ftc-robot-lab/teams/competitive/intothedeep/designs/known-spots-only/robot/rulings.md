# Decisions for the fix round

Made by the main session where reviews overlap or conflict. They beat `interfaces.md`, which is updated afterwards. Everything else is in `joining.md` and `reviews/`. Coordinates are the robot's, in mm.

| # | Subject | Decision | Owner |
|---|---|---|---|
| 1 | Lift gearing | **18.9:1, not 27.4:1.** Computed: 27 in of travel and back takes about 2.6 s, not 3.5. Stall is 208 N against about 90 N for the hanging robot. Shaft and gears see 31% less at stall. The gearbox is the same length, and all six big motors become the same part. No 60% cap in normal use, which would make the lift slower than before: instead software cuts power within 0.25 s of a stall, slows for both ends, and never drives into the top | lift |
| 2 | Hang hook mounting | Move the hook tab and cross screw down so that the rung's load bears on the plate below the slot and the hook can't swivel. Structures suggests Z 178 to 188: check it against lift motor B. **Lift chooses the slots and writes them in its `CUTS`; arm copies them into `cross_plate()` and the DXF** | lift, then arm |
| 3 | Hook capture | Centre the capture window on a barrier face 9 outside the rung's centre line; now 9 is its edge. Flare the rear lip's tip. Make the reach one named constant, and say in `cad.md` how to set it from a field measurement. Start length must stay at 17.8 in or less with the stubs at 0 | lift |
| 4 | Latch | Slot instead of a round hole, 7 in Y by 9 in Z, long side below the pin; chamfer the pin | lift |
| 5 | Stubs in the hang | Limit adjustment to 0 or shorter. At 0 the noses clear the barrier by 10 at the end; at +8 they rest on it. Leave the target positions alone | drive |
| 6 | Front wheels lifting at the CHAMBER | At about 21 N on the pipe. Not fixed: the CLIP force is unknown, and moving the battery adds only 1.6 N. Provide an easy place to bolt up to 1.5 kg of steel low at the front (about 32 N), left off by default because it also lowers the balance point for the climb | drive |
| 7 | Rear motor plates | Nothing below Z 60 behind Y -193 | drive |
| 8 | Drive motors | Tie each motor's far end to the frame | drive |
| 9 | Wheel stubs | Keep the 5 mm hex. Say in `cad.md` to carry spares. Add an outer support only if it fits inside the 18 in start width | drive |
| 10 | Rear protection | The hooks stick out behind the frame. Add bumpers only if they don't stop the rear wheels meeting the barrier; otherwise leave them off and say so | drive |
| 11 | Arm cable | As `joining.md`: fixed tie on the left slide channel near Z 410, moving tie on the plate at Z 300, 620 free | arm (plate holes), lift (channel tie) |
| 12 | Hang poses | Drive draws `hang_start` and `hang_end` with barrier and TILES as `joining.md` gives them, using the 9 position. Lift keeps its poses | drive |
| 13 | Switch label and signs | Label at least 1 x 2.5 in on a flat face near the switch (R609 C). Signs shown and listed with red and blue faces and team number | drive |
