# Judged: C6 and the shoulds

## Method (same for every design, including ones added later)

Read design.md, design.json (parts, pieces, steps), figures.json, the sketch, the latest review in `reviews/` and the design's column in `../second_look.md`. Each C6 check is 1 only if shown, else 0.

1. **1,320 N up.** Wheel axle as a simple beam. F = 1,320 N at the tread's middle, shared to the two wheel 608 centres by lever rule. Each support is at mid-length of the axle inside that cheek's hole or socket (from design.json). Largest moment / 13 mm3 under 310 MPa (`duty.py` mid yield), and each 608 under 1,370 N. Without a steel hex axle: the same beam on whatever the design has, its own section, against its own strength (PETG, assumed: 30 MPa across layers, 50 along; across if the print direction makes it so or is not shown).
2. **4,000 N corner.** Under 30 MPa on the path to the frame (twice the design's 2,000 N figure, else twice the second look's, else the judge's direct stress from the solids) **and** a figure that the sensor moves under 0.25 mm against what it reads, or a path that touches neither one's mounting.
3. **8 Nm snag.** A drawn give or stop, or every part in the steering and drive paths shown to hold.
4. **Swap.** Module-to-frame screws 4 or fewer, plugs 3 or fewer, one zero. A plug is every cable the assembly order connects, the encoder included.
5. **Wires.** All three shown: guides wherever wires pass moving parts, no unchamfered diameter step on a shaft or hub, blind insert holes 7 mm deep.

**Shoulds.** Broken (0.5) when the design draws or states something against it, or states a required item for some parts only; else met or can't be judged yet. P6: broken if supports are stated on a bearing seat. P8: a drop-in needs a stated pause height and clearance over the part. P9: every printed piece in `pieces` needs an orientation, by name or by class ("gears flat"). S7 (C5): the card says take off 1.

## C6

| Check | top-belt-crown | two-belt-bevel | ring-drive-axis-sensor | motor-on-axis | upright-motor-bevel |
|---|---|---|---|---|---|
| 1. 1,320 N up | **0**: levers give M 4.5 Nm, 344 MPa; 608s 767 / 553 N | **0**: 6.2 Nm, 479 MPa; 608s 880 / 440 N | **0**: 5.5 Nm, 423 MPa; 608s 792 / 528 N | **0**: 4.5 Nm, 349 MPa; 608s 804 / 516 N | **0**: no steel axle; printed 8 mm journals (3.4 bore) reach 48 MPa at 3.5 mm in from the 608 centre; halves print axle vertical, so across layers, 30; 608s 660 / 660 N |
| 2. 4,000 N corner | **0**: under 8 MPa (2 x its 4), no sensor movement figure; the middle deck seats the sensor gear | **0**: about 8 MPa (2 x the second look's 4), no movement figure; the mid plate seats the sensor | **0**: about 22 MPa (2 x its 11), bearing-housing squash "not analysed"; the deck carries the sensor | **0**: about 22 MPa (2 x its 11), no sensor movement figure; the deck seats the sensor and both 6003s | **0**: "not worked out"; about 9 MPa direct in the top plate (my section, 470 mm2), no sensor movement figure; that plate carries the sensor bracket |
| 3. 8 Nm snag | **0**: its own figure, teeth break (97 MPa); no give or stop | **0**: pulley screws hold 2.5 Nm with no margin; no give or stop | **0**: no give or stop; nothing figured at 8 Nm (servo stalls near 1) | **0**: no give or stop; neck gear tooth 38 MPa at 2.5 Nm, so about 122 at 8, over 50 | **0**: no give or stop; 8 Nm is about 700 N on the steering belt (75 quoted) |
| 4. 5 min swap | **0**: 8 frame screws, 4 plugs | **0**: 4 screws, but 4 plugs | **0**: 4 screws, but 4 plugs | **0**: 4 screws, but 4 plugs | **0**: 4 screws, but 4 plugs |
| 5. Wires, steps, holes | **0**: "no zip-tie points"; no 7 mm holes shown | **0**: no wire guides or 7 mm holes shown | **0**: neck step 19.5 to 16.9 has no radius; no 7 mm holes shown | **0**: leads "free", sensor lead slot too short (third look); frame insert pockets drawn 5.7 deep, not 7 | **0**: 7 mm holes now stated, but "no guide at the motor's end yet"; journal to collar step (8 to 11) not chamfered |

**Readings that decide a point.**
- Check 1: with the axle supported at the cheek's inner face instead, all four with a steel axle come to about 205 to 240 MPa and would pass (upright-motor-bevel's figure is already taken at the bearing's face). Mid-depth is used because a printed seat cannot be relied on to bear at its lip. The designs' own figures at 1,320 N also exceed 310 (top up to 331, two-belt 346 as 2 x 173, ring 321, motor-on-axis 371).
- Check 2: if stress alone were enough, all five would pass on these figures (the ring's squash still open).
- Check 4: if the optional encoder cable were not counted, two-belt-bevel, ring-drive-axis-sensor, motor-on-axis and upright-motor-bevel would pass.

## Shoulds

| Should | top-belt-crown | two-belt-bevel | ring-drive-axis-sensor | motor-on-axis | upright-motor-bevel |
|---|---|---|---|---|---|
| **C1** J2 captured bolts | met: screws go into inserts, no captured bolt | met: servo and idler bolts take their nuts from an open side (idler awkward to fit) | met: servo nylocks placed on the open side (steps 64 to 69) | met: all screws go into inserts | met: servo nylocks go on under the mount (steps 61 to 68) |
| A5 tool-free holders | met: motor, servo, board are screwed; all hold alignment or belt tension | met: same | met: same | met: same | met: same |
| C6 symmetry, identical parts | met: the two 40T pulleys differ by a journal | met: hex bushes A and B are one shape | met: sleeves and pulleys differ for offset or journal | met: the two spurs are one print; frame holes differ to clear the sensor seat | met: arms and belts are pairs; wheel halves, caps, pulleys differ by function |
| **C2** B7 REV parts | met: REV cables, motor kit stub | met: stock REV cables | met: REV cables | met: REV cables | met: REV cables, motor kit stub |
| B8 no tidy-only parts | met: none | met: washers are on through joints | met: washers on through joints, printed spacers | met: printed pins and spacers | met: none |
| P6 clean supports | met: open supports under lid and side spur | met: outside supports on top ring and deck | **broken**: supports under the neck, a bearing seat | can't judge: supports under cap and neck flat; none stated on a seat | met: none under the hub (blocker); plate and wheel sides only |
| P7 bridges | can't judge: no bridge detail | can't judge | can't judge | can't judge | met: floating-hole layers, no supports there |
| P8 drop-ins | **broken**: pause at 11.2 mm is flush with the 6003's top, no clearance | met: no drop-in | met: no drop-in | met: no drop-in | met: pauses at 21.3 and 20.6; 0.3 and 0.1 over the parts |
| P9 orientation per part | **broken**: none for sleeve, pinion, pulleys, guard and others | **broken**: none stated beyond yoke bores | **broken**: none for sensor bridge, sleeves, spacers, tyre | **broken**: none for the wheel with crown, or the tread | met: table covers every printed piece |
| P11 brims | can't judge: slicer setting | can't judge | can't judge | can't judge | met: brims on pinion and servo pulley |
| P12 multi-material | met: optional | met | met | met | met |
| E5, E7 wiring | met: no circuit, no rule-breaking wiring | met | met | met | met |
| C5 simplified parts | met: bearings, screws, inserts, shafts modelled; mate points at CAD | met: same | met: same | met: same | met: same |
| F6 placed at any spot | can't judge: no frame | can't judge | can't judge | can't judge | can't judge |
| **C5** S7 25 mm wiring band | can't judge: no cable run or frame drawn | can't judge | can't judge: cables "along the frame", no width | can't judge: leads leave the top, no cable run drawn | can't judge: corner way out and tie slots, no band width |
| **Off: C1 / C2 / C5** | 0 / 1 (P8, P9) / 0 | 0 / 0.5 (P9) / 0 | 0 / 1 (P6, P9) / 0 | 0 / 0.5 (P9) / 0 | 0 / 0 / 0 |
