# Frame: assembly review

Sources: the frame's build123d solids, PrusaSlicer 2.7.2, REV pages (links below). Nothing has been printed. **measured** = from the solids, the slicer or a vendor drawing; **judgment** = my estimate. Order: build stoppers, musts, annoyances.

## Findings, worst first

**1. BUILD STOPPER: the Servo Hub cannot be screwed down. measured**
- [REV's drawing](https://www.revrobotics.com/content/docs/REV-11-1855-DR.pdf) shows the screw heads sitting on 6.4 mm flanges. `model.py` puts them on top of an 18.3 mm block and uses M3 x 25.
- On the real hub the screw would end 6.1 mm outside the robot (seat y 18.9, length 25). It bottoms in the insert hole (bottom at y 4) with the head still about 10 mm above the flange, so the hub is loose.
- Fix: M3 x 12 with the washer (4.1 mm in the insert). Change the hub solid.
- Same drawing: servo ports are on the two **long** edges (top and bottom as mounted), with RS485, USB-C and power at one short end. The CAD reserves plug room at both ends. Redo the room and the cable runs.

**2. BUILD STOPPER: no stock cable makes the RS485 run; A6 fails. measured**
- `model.py` gives 1059 mm (1009 with no slack). The longest [3-pin JST PH cable](https://docs.revrobotics.com/duo-control/control-system-overview/cables-and-connectors/jst-ph-sensors-and-rs485) is 100 cm (REV-31-1565). The competition Expansion Hub has the same run.
- Fix, no reprint: Servo Hub on the back side, battery cradle on the left (both use the common hole pattern). RS485 becomes 681, hub power 525, switch lead 830.
- The Servo Hub takes [bare wire in WAGO terminals](https://docs.revrobotics.com/rev-crossover-products/servo/servo-hub.md), not XT30. So its power is a [stock XT30 extension](https://docs.revrobotics.com/duo-control/control-system-overview/cables-and-connectors/xt-30-power-cable) with one end cut off and stripped. The docs must say so, with polarity (915 as drawn needs two 50 cm, REV-31-1394).

**3. MUST (F1): nothing sets the frame square while it is built. measured faces, judgment on error**
- At each corner the butt face is only 272 mm2 (6 to 12 wide, z 83 to 118). Below z 83 the two arms do not meet.
- The bow tie has 0.2 a side over 12 mm and the key screws sit in 3.4 holes, so an unseated joint can rock about 1 to 2 deg. A 0.1 mm print error on the 12 mm face is 0.5 deg: about 5 mm difference between the two diagonals.
- The module lugs (0.15 a side) locate better than the keys, but step 2 tightens the keys before any module is in.
- Fix: keys finger tight, all four modules in and screwed, check the diagonals agree within 2 mm on a flat table, then tighten the keys. No geometry change.

**4. Fails "battery stays in when bumped": the catch lets go at about 3 g. measured sizes, judgment (E 2000 MPa)**
- The finger is 3 x 16 x 68 mm with a 1.6 hook (1.35 once the pack moves back). The load is off the finger's centre line, so it bends open at about 14 to 16 N on a 567 g pack. A thinner pack than REV's 23 maximum lets go sooner.
- `strength.py` checks only that it does not break. Tipping upside down at rest is fine; a drop or hard knock while inverted is not.
- Fix: finger 4.5 thick and hook 2.5 (about 60 N to force it, about 5 N to pull back). Print the cradle and try it with a real pack.

**5. MUST (A2, A6, S2): the cables have lengths but no home. measured routes, judgment**
- Zip-tie windows exist only on the straight walls (x 117 to 283). Over each corner the bundle lies loose on the arm tops for about 100 mm, about 9 mm from the motor pulleys and drive belts. Fix: carry the fin and its windows onto the arms.
- On the walls the bundle (up to 6 cables) sits outboard of the fin, 0.2 from the perimeter. Kids will grab it, and a zip-tie head there sticks out (S2). Fix: run it inboard of the fin, or move the fin to the outer edge.
- Stock lengths round up. A 915 mm [PWM cable](https://www.revrobotics.com/PWM-Cables/) (REV-11-1130) on a 300 mm servo lead (assumed) leaves up to 665 mm spare, and no place is drawn for coils.
- A module swap is more than "4 cables, 4 screws": cut its ties; unplug motor and encoder under the motor (z 10 to 25, robot tipped); unplug the servo mid-wall; pull the soldered sensor cable (331 to 955 mm) out from the hub. Fix: join the sensor at the module face with a [4-pin joiner](https://docs.revrobotics.com/duo-control/control-system-overview/cables-and-connectors/jst-ph-sensors-and-rs485) (REV-31-1388).

**6. MUST (C7, C4): a rookie has no build document. measured**
- There is no frame PRINT.md: no table of walls, infill, supports, brim and orientation per file, no coupons (bow tie, switch cut, insert), no parts list with REV numbers and cable lengths, no port-to-corner map. Step 1 sets 36 inserts while the text says "inserts 20" (ledge inserts are counted in the module list).
- Fix: write it, taken from the code, with the order from finding 3 and the cable table below.

**7. Annoyance: the side part needs a brim. measured**
- 244 x 112 x 113 on a 12 x 200 first layer (2395 mm2). Its centre of mass ends about 6 mm outside that strip, and PrusaSlicer warns "low bed adhesion". Long PETG: the ends may lift.
- Fix: 5 mm brim (254 of 256), clean bed, no draughts. No supports needed (arms at 37 deg). A failure costs about 7 h.

**8. Annoyance: open to fingers, and the switch is deep inside. judgment**
- Belts, pulleys and gears are open from above and at every outer corner; the frame cannot add side guards at the corners (the modules already reach the 400 edge). The fin and cradle finger are things to grab.
- The switch faces the middle, about 60 mm in from the back edge and 45 below the module tops. Fix: a printed top cover or corner lids on the arm M3 points; turn the rocker upward or outward where it can be seen.
- Battery XT30 pair and fuse holder are not modelled in the 35 x 43 bay, open only from the top. Draw them, or park the plug above the wall so a volunteer can unplug it.

## Cables to buy (with finding 2 not yet applied)
| Run (mm, route + 50) | Cable |
|---|---|
| motor 921, 915; encoder 909, 902 | 100 cm: REV-31-1526, REV-31-1409 |
| motor 531, 525; encoder 518, 512 | the [HD Hex kit's 50 cm pair](https://www.revrobotics.com/rev-41-1600/) is 31/25 and 18/12 short of route + 50; 100 cm if the slack is wanted |
| servo 328 to 940 | own lead, plus REV-11-1130 on three corners |
| sensors 331 to 955 | cut 50 or 100 cm 4-pin, one per corner |
| switch 440 | switch's 12 cm plus 50 cm XT30 (30 cm is too short) |

[Motor cable lengths](https://docs.revrobotics.com/duo-control/control-system-overview/cables-and-connectors/jst-vh-motor-power). Four sensors fit: the Control Hub has [four I2C buses](https://docs.revrobotics.com/duo-control/sensors/i2c), the IMU on bus 0 has another address than the AS5600. The Servo Hub needs [app 10.0 or later](https://docs.revrobotics.com/rev-crossover-products/servo/servo-hub/configuring-the-servo-hub-with-a-control-hub.md) and data over RS485.

## Build order, counts, time
- Frame: print; 36 inserts; four sides and keys (loose); switch and cradle; hubs; modules; square and tighten; wire; battery. 9 steps, plus 7 per module. No step is blocked in by an earlier one.
- Printed: frame 9, robot 81. Frame-only fasteners: 20 screws, 20 inserts, 4 washers. Whole robot: 156 screws, nuts, washers and inserts (4 x 28 plus 44).
- Could go: the two lower cradle screws and inserts (the tongues and upper pair hold it; also removes the two key holes in the front wall). Keep the washers. Print one corner key file four times, not four files.
- Time, judgment: frame 1 h inserts, 1 h mechanical, 3 to 5 h wiring and sensor soldering. Modules about 4 h each. Printing 35.5 h frame plus 62 h modules.
- Repair: module 4 screws (plus the cable work in 5); battery none; a broken corner of a side is a 7 h reprint and a strip of that side.

## Fine
- Screws from above on all 16 ledge points: a 6 mm straight path is clear of module and frame. Hub and cradle screws are reached across the open middle; iron reaches every insert.
- Wall, key and arm inserts have 2 mm or more of plastic. Ledge inserts have about 1 mm (ledge 1: 1.2 round a cylinder), as the module already accepts.
- Modules lift straight up (CAD check: 0 problems). Nothing in the CAD as drawn crosses the 400 square.
- Control Hub USB faces up (A4). Battery comes out by hand, pinched by its ends.
- Keys and cradle print without supports; only short bridges and slopes. Control Hub M3 x 16, keys M3 x 8 and cradle M3 x 8 countersunk (3.0 in the insert, at the J6 limit) work as drawn.
- S7 (25 mm band) is missed, as cad.md says.

## Assumed
Control Hub flange 9.6 and port positions; battery size and lead exit; MG995 lead 300; sensor cable cut near one plug; switch cut and switch lead bend; PETG E; the module's three test prints pass.

## Verdict
**Fixable.** **Worst step:** wiring (no RS485 cable, loose corners, metres of spare). **Missing from the inventory:** the cables above, frame screws and inserts as counted. **Print time:** 35.5 h, 1022 g for the frame (`report.json`); PrusaSlicer's stock speeds gave 15 h for one side, so a slow printer may take twice as long.
