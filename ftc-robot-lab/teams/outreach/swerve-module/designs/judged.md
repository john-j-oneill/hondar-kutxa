# Judged: C6 and the shoulds

## Method (same for every design, including ones added later)

1. **1,320 N up.** Wheel axle as a simple beam, F = 1,320 N at the tread's middle, shared to the two wheel 608 centres by lever rule, supported at mid-depth of the axle's length in each cheek. M / 13 mm3 must be under 310 MPa (`duty.py` mid yield); each 608 under 1,370 N.
2. **4,000 N corner.** Needs a stress under 30 MPa on the path to the frame **and** a figure for how far the sensor moves against what it reads (under 0.25 mm), or a path that touches neither one's mounting. A stress alone does not show "sensor unmoved".
3. **8 Nm snag.** A drawn give or stop, or every part in the steering and drive paths shown to hold.
4. **Swap.** Module-to-frame screws 4 or fewer, plugs 3 or fewer, one zero. A plug is every cable the assembly order connects, the encoder included.
5. **Wires.** All three must be shown: guides where wires pass moving parts, no unchamfered step on a shaft or hub, 7 mm blind insert holes.

A should is broken when the design draws or states something against it, or states a required item for some parts only. Otherwise it is met or can't be judged yet. For S7 the card says take off 1, not 0.5.

## C6

| Check | top-belt-crown | two-belt-bevel | ring-drive-axis-sensor |
|---|---|---|---|
| 1. 1,320 N up | **0**: levers give M 4.5 Nm, 344 MPa; 608s 767 / 553 N | **0**: 6.2 Nm, 479 MPa; 608s 880 / 440 N | **0**: 5.5 Nm, 423 MPa; 608s 792 / 528 N |
| 2. 4,000 N corner | **0**: under 8 MPa (2 x its 4), no sensor movement figure; the middle deck seats the sensor gear | **0**: about 8 MPa (2 x the second look's 4), no movement figure; the mid plate seats the sensor | **0**: about 22 MPa (2 x its 11), bearing-housing squash "not analysed"; the deck carries the sensor |
| 3. 8 Nm snag | **0**: its own figure, teeth break (97 MPa); no give or stop | **0**: pulley screws hold 2.5 Nm with no margin; no give or stop | **0**: no give or stop; nothing figured at 8 Nm (servo stalls near 1) |
| 4. 5 min swap | **0**: 8 frame screws, 4 plugs | **0**: 4 screws, but 4 plugs | **0**: 4 screws, but 4 plugs |
| 5. Wires, steps, holes | **0**: "no zip-tie points"; no 7 mm holes shown | **0**: no wire guides or 7 mm holes shown | **0**: neck step 19.5 to 16.9 has no radius; no 7 mm holes shown |

**Readings that decide a point.**
- Check 1: with the axle supported at the cheek's inner face instead, all three come to about 205 to 240 MPa and would pass. Mid-depth is used because a printed seat cannot be relied on to bear at its lip. The designs' own figures at 1,320 N also exceed 310 (top up to 331, two-belt 346 as 2 x 173, ring 321).
- Check 2: if stress alone were enough, the designs would pass on these figures (the ring's squash still open).
- Check 4: if the optional encoder cable were not counted, two-belt-bevel and ring-drive-axis-sensor would pass.

## Shoulds

| Should | top-belt-crown | two-belt-bevel | ring-drive-axis-sensor |
|---|---|---|---|
| **C1** J2 captured bolts | met: screws go into inserts, no captured bolt | met: servo and idler bolts take their nuts from an open side (idler awkward to fit) | met: servo nylocks placed on the open side (steps 64 to 69) |
| A5 tool-free holders | met: motor, servo, board are screwed; all hold alignment or belt tension | met: same | met: same |
| C6 symmetry, identical parts | met: the two 40T pulleys differ by a journal | met: hex bushes A and B are one shape | met: sleeves and pulleys differ for offset or journal |
| **C2** B7 REV parts | met: REV cables, motor kit stub | met: stock REV cables | met: REV cables |
| B8 no tidy-only parts | met: none | met: washers are on through joints | met: washers on through joints, printed spacers |
| P6 clean supports | met: open supports under lid and side spur | met: outside supports on top ring and deck | **broken**: supports under the neck, a bearing seat |
| P7 bridges | can't judge: no bridge detail | can't judge | can't judge |
| P8 drop-ins | **broken**: pause at 11.2 mm is flush with the 6003's top, no clearance | met: no drop-in | met: no drop-in |
| P9 orientation per part | **broken**: none for sleeve, pinion, pulleys, guard and others | **broken**: none stated beyond yoke bores | **broken**: none for sensor bridge, sleeves, spacers, tyre |
| P11 brims | can't judge: slicer setting | can't judge | can't judge |
| P12 multi-material | met: optional | met | met |
| E5, E7 wiring | met: no circuit, no rule-breaking wiring | met | met |
| C5 simplified parts | met: bearings, screws, inserts, shafts modelled; mate points at CAD | met: same | met: same |
| F6 placed at any spot | can't judge: no frame | can't judge | can't judge |
| **C5** S7 25 mm wiring band | can't judge: no cable run or frame drawn | can't judge | can't judge: cables "along the frame", no width |
| **Off: C1 / C2 / C5** | 0 / 1 (P8, P9) / 0 | 0 / 0.5 (P9) / 0 | 0 / 1 (P6, P9) / 0 |
