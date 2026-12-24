# Stage 4 results: competitive team, BIOBUZZ

The riskiest mechanism of `tip-nonstop` as printable CAD: the ramp, gate and launcher. Nothing has been printed or tested. The intake, funnel, camera mount and drive base aren't drawn.

![Ramp, gate and launcher with four POLLEN](tip-nonstop/cad/picture.jpg)

**Where it stands: ready for the fit coupons and test 1.** Its own parts don't run into each other in 46 positions. `scripts/cad.py` still reports five overlaps, all with the camera and the intake roller where the layout has them. Those parts have to change when they are drawn.

| | |
|---|---|
| Printed parts | 66, two of them fit coupons; all fit the H2D, none needs supports |
| Filament | 1117 g: 1031 PETG, 86 TPU |
| Print time | about 43 h (PrusaSlicer with rough speeds; Bambu Studio will differ) |
| Motors and servos | 3 and 1 |
| Holds | 4 POLLEN, or **2 NECTAR** (the concept said 3) |

## What the other mechanisms must become

| Mechanism | Change |
|---|---|
| Camera | at least 8 mm lower |
| Intake roller core | 18 mm across or less, not 1.4 in. A 3rd NECTAR would need a bare 5 mm shaft, very soft fingers and a higher axle |
| Funnel | meets the slanted front edges of the side plates, with one 8 mm hole a side for the 4th-ball sensor |

## What the reviewers found, and what was done

| Found | Done |
|---|---|
| Motor screw holes at the wrong angles on all three motors | Moved to match REV's drawing (checked) |
| Small POLLEN touched no roller for up to 44 mm | Longer, interleaved fingers; about 8 mm left |
| The robot couldn't tell it held 4 | Second beam sensor at the 4th ball |
| Top roller rubbed the flywheel | Fingers only between the wheels |
| Feet too weak for a hard side hit | Wider, thicker, taller |
| Hood too thin over its inserts | Thicker pad behind |
| Gate only pushed on to the servo | Bolted to a metal horn |
| Ramp motor trapped, chains without a tensioner | Opening in the left plate, tensioner added. Full removal still needs the left plate off |

The designer also found a fault of its own that no reviewer caught: the funnel's walls ran through its side plates, because they weren't in the model. `tip-nonstop/cad/cad.md` answers every finding.

## Still open

- **The hood's rubber band force** is found by test. Too much stalls the flywheel on a NECTAR.
- **The hood slides** and could tilt or stick.
- **Software has to** stop the ramp for each shot and hold the ramp motor to about half power.
- **The smallest POLLEN** has about 8 mm with no finger on it.
- **Two lid inserts (`insert lid a`, left and right) have no plastic round them.** A check added in stage 5 found it. Fix it before printing the lid.
- **Side plate stiffness** around the new motor opening is untested.

## Buy

The 3.1 kit and the team's own parts cover the motors, servo, wheels, shafts, bearings, collars, gears, sprockets, chain and extrusion.

| Item | Price |
|---|---|
| Break-beam sensors, 2 pairs | $11.90 |
| REV-31-1557 colour sensor | $20.75 |
| **Sum** | **$32.65** |
| Filament used, by weight | about $21 |

Prices are search results from stage 3, not opened pages. Not priced: a metal 25T servo horn, two #25 master links, thin rubber bands, zip ties, and M3 hardware if the team has none (36 x 8 mm, 20 x 12, 15 x 20, 48 inserts, 13 washers, 1 nut, 8 extrusion nuts). The plywood rig needs a few M3x25.

## Measure first

Balls, bearings, collars, gears, sprockets, the motor's hex socket, servo ears and horn, both sensors, and whether the hex shafts are steel. The list is in `tip-nonstop/cad/test_results.csv`.

## First tests

1. **Fit coupons:** 11 g, about half an hour.
2. **Rollers:** 99 g, about 7 h, on plywood side plates. Do they carry the smallest POLLEN and the largest NECTAR up, 20 of 20?

The 730 g of large parts waits until the first four tests pass. The rest is in `tip-nonstop/cad/test_plan.md`.

## Next

The coach prints and tests, and fills in `test_results.csv`. Stage 5 starts from those numbers, or from the coach's word to go on without them.
