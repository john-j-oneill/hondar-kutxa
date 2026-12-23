# Notes

## Hardest jobs and what I compared
Launching carries the points. Handling two ball sizes is what makes it awkward.
- A. One launcher for both sizes (wide or sprung hood). Rejected: 2.8 and 3.6 want different gaps and speeds, and NECTAR into a 4.0 ring would still need a second mechanism.
- B. Twin opposed wheels, two motors. Better spin-free shots, but costs the eighth motor and more width. Keep as the fallback if one wheel is inconsistent.
- C. Catapult for 4 balls. One big shot, but releasing four balls into one spot with drag is hard to tune.
- Chosen: one wheel, fixed 70 degree hood, POLLEN only. The steep angle makes distance almost not matter (one speed for 28 to 42 in).
NECTAR placing: (1) feed NECTAR through the POLLEN path to a lifted cup (needs diverter and sizing), (2) elevator, (3) floor claw on an arm. Chose 3: it takes NECTAR straight off the LOADING ZONE and nothing is shared. An elevator would keep a constant offset from the robot and be easier on geometry; if the arm proves cramped, use it.

## Worries
- Before review: start 17.8 of 18. Now 15.5 and sweep 23.2 of 24. Widths inside the frame are a paper budget; CAD may show the two lanes, motors and two hubs do not fit. Where the hubs and battery go is not worked out (top view box is a placeholder).
- Drive motors mounted high with chain is awkward. Owned omni/grip wheels as a differential drive with two motors would free space and cost nothing; tolerances allow it.
- Mecanum is partly habit. My reason is lateral correction with an off-centre claw and collecting scattered balls; it is the one significant new purchase besides electronics.
- Flywheel speed needed assumes HD Hex bare is about 6000 rpm free (assumed, not in the files).
- The drag estimate is a guess; POLLEN mass is unknown.
- No NECTAR launching, so spilled own NECTAR is only useful for FLOWERS.
- Opponent NECTAR in the claw is on the driver.
- The 4th pre-load sits under the roller; verify the robot holds all 4 in contact at start.

## Fix round
- Checked whether the frame notch could straddle the FLOWER: no, the arm would pass through the tube. So the FLOWER stays outside and two fingers at 6 up register on its face.
- Drive motors all on chain is more chain work than before; a mecanum chassis with chain is the fiddliest build step now.
- Stop finger depth, FLOWER face radius, motor and hub sizes are all assumed.
