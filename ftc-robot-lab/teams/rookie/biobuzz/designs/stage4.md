# Stage 4 results: rookie team, BIOBUZZ

The riskiest mechanism of `tip-the-hive` as printable CAD: the intake and ramp, from the flap roller at the nose to the gate. Nothing has been printed or tested. The launcher and drive base aren't drawn.

![Intake and ramp holding four POLLEN](tip-the-hive/cad/picture.jpg)

**Where it stands: ready for the fit coupons and test 1.** `scripts/cad.py` finds no parts running into each other in 21 positions. That means the parts fit. It doesn't show that the mechanism feeds.

| | |
|---|---|
| Printed parts | 44, two of them fit coupons; all fit the P2S, none needs supports |
| Filament | 1398 g: 1250 PETG, 148 TPU |
| Print time | about 50 h (PrusaSlicer with rough speeds; Bambu Studio will differ) |
| Motors and servos | 1 and 1 |

## What the reviewers found, and what was done

| Found | Done |
|---|---|
| Gate finger's screw fell through its hole, so nothing held the gate | Finger bolted to the servo's horn |
| Lower roller's steel shaft turned in bare plastic and would have melted it | 608 bearings, and a belt tensioner |
| Mouth only caught balls within 9 to 13 mm of centre | Lead-ins: 13 mm (large) to 17 mm (small) |
| Square edge at the top plate could stall a large ball | Sloped entry |
| Flap pulley hit the FLOWER ring 3 mm off centre | Pulley moved out; clear at 13 mm to either side |
| Gate barely held a small ball | Finger reaches further |
| Flap shaft could slide out; awkward assembly; look-alike parts | Closed ends (checked), new order, cut labels |

`tip-the-hive/cad/cad.md` answers every finding.

## Still open

- **A small NECTAR (87.6 mm) noses into the mouth's corners** and could stick if driven at hard.
- **Clearances of 1 to 4 mm** under the FLOWER's middle ring and over the fourth ball. The field's own tolerance is 25 mm.
- **Belt tension, the skewed round belt and the flap roller's grip on its shaft** are untested.
- **The launcher must sit about 3 mm closer** than the layout has it, to grip a small ball.
- **The drive base must fit these side plates.** Its axle and motor holes aren't made.
- **Weight:** the stage 2 estimate for the whole robot's filament was $64. This mechanism uses about $30 of it.

## Buy

| Item | Price |
|---|---|
| REV-41-1600 motor with gearboxes | $50.00 |
| REV-41-3334 servo, with its horn | $32.50 |
| 608 bearings, 20-pack (uses 9) | $9.69 |
| 8 mm steel rod, 2 x 407 mm | $24.49 |
| 5 mm round belt, 10 ft | $9.99 |
| Heat-set insert kit (check it has 65 M3) | $28.11 |
| M3 screw assortment (check it has 26 x 8 mm, 38 x 12 mm, 2 x 30 mm) | $21.99 |
| **Sum** | **$176.77** |
| Filament used, by weight | about $30 |

Prices are search results from stage 3, not opened pages. Not priced: three M3x4 grub screws, four #32 rubber bands, CA glue. Whole spools cost more: two PETG and one TPU are about $80.

## Measure first

POLLEN and NECTAR sizes, the FLOWER's rings and pipes (the pipes aren't in the CAD), the servo horn and ears, the motor's hex socket and connector, the bearings, rod and inserts. The list is in `tip-the-hive/cad/test_results.csv`.

## First tests

1. **Fit coupons:** 26 g, about 1 h.
2. **Mouth:** two more parts (36 g, about 3 h) in a wood and cardboard rig, turned by a drill. Pass is 9 of 10. If it can't pick up a ball, the other 1.3 kg shouldn't be printed.

The rest is in `tip-the-hive/cad/test_plan.md`. Most pass marks are the planner's choice.

## Next

The coach prints and tests, and fills in `test_results.csv`. Stage 5 starts from those numbers, or from the coach's word to go on without them.
