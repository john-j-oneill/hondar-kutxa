# Assembly review: whole robot

"Measured" = from the joined CAD (652 parts, straight 2.9 mm key path along each screw). "Judgment" = my estimate. Times are for an experienced team and are not tested.

## Findings, worst first

**1. No spare motor, and the motors look alike (drive, launcher, intake).** The robot uses 8 UltraPlanetary motors and the team owns 8 (brief-03, figures.json), although cad.md says to carry a spare. There are four builds: drive 3:1+5:1, intake and ramp 4:1+5:1, flywheel 3:1. The first three are the same 110 mm length, so a swap in a hurry can put the wrong ratio on one wheel. *Measured and judgment.* **Fix:** buy 2 motors and keep one built as a drive spare and one as a flywheel spare, each with stub and set screw done. Label every motor with its ratio and position.

**2. The 8 hub pinch screws cannot be reached with a wheel on (drive).** The pinch heads are inside the wheel's 37.2 bore, and the tyre ring blocks a radial key. The plate boss is 0.4 behind the hub. The clamp is all that keeps a wheel from sliding off its shaft. Checking one means 4 x M4x18, turning the axle, then refitting. No thread locker is written anywhere. *Measured; loosening in matches is judgment.* **Fix:** add medium thread locker on pinch screws to the steps, and a between-match check: tug each wheel and look that the shaft end has not moved in the wheel's centre hole.

**3. A lower intake motor screw is under the chain (intake).** The screw at Y 183, Z 220 has the chain across its whole key path. The guard comes off, but the chain cannot, because the motor is pushed up against it to tension it and then tightened. The other lower screw (Y 167) is partly clipped at the top of the slot. *Measured.* **Fix:** the motor face has six holes. Use the ones at 0, 60, 120 and 180 degrees: (Y 191, Z 233.9), (183, 247.8), (167, 247.8), (159, 233.9). Move the cheek slots to match. All four then clear the chain; re-run the clash check for the guard ear near (148, 227).

**4. The battery plug ends up inside the robot (drive).** The battery lead is 150 mm plus a fuse holder (dimensions.csv) and joins a 30 cm extension. From the -X end of the pack, around the tie at X -142 and back to the right, the joint lands near X -30 under the middle cross rail. Sliding the pack out does not bring the plug out. The swap becomes a blind reach under the rails, or lifting the robot. *Judgment from the CAD positions; cables are not modelled.* **Fix:** tie the joint at the left plate notch, outside the plate, and use a 50 cm extension to the switch. Mock it up with the real lead first.

**5. Drive motor and flywheel repairs are too long for a short turnaround (drive, launcher).** *Judgment.*

| Repair | Steps | Mine | cad.md | What makes it slow |
|---|---|---|---|---|
| Battery | latch, slide, unplug | 1-2 min | seconds | finding 4 |
| Wheel | 4 x M4x18 | 3 min | none | nothing |
| Intake roller | guard, link, 4 screws | 4-6 min | 3 | master link |
| Axle | wheel, 2 pinch, collar | 8-10 min | none | pinch screws; 1.5 key from below on front |
| Rear motor | wheel, hub, collar, 4 screws | 8-10 min | 5 | screws can drop into the 16 mm plate gap; plugs |
| Front motor | wheel, hub, link, 4 plate screws, sprocket, 4 screws, re-tension | 12-18 min | 6 | everything is stacked over the motor |
| Flywheel shaft or wheel | 2 motor plates, gears, 2 collars | 15-20 min | 10 | shaft stack must be rebuilt in order |

**Fix:** cheapest is spares that go on as a unit: a motor with stub and sprocket-side parts ready, cut axles, and a built roller. Practise the front motor swap with a timer. If it is over the gap between your matches, play on three wheels for that match and swap after.

**6. Frame screws hidden behind the wheels (drive, intake).** Only with a wheel off can you tighten the 10 rear outer plate screws, the 4 front nose screws and 4 of 6 cheek screws (1.9 and 14.7 mm of room). The two rear-most rail-end screws (Y -202.5) are also under the rear outer plates. These take the hits, in inserts or self-tapped aluminium. *Measured.* **Fix:** thread locker on the rail-end screws, a lock washer or nylon-patch screws elsewhere, and a wheels-off torque check before each event.

**7. Look-alike screws and shafts (all).** There are 7 M3 socket head lengths (6, 8, 10, 12, 16, 20, 25), plus M4x18 and a set screw. Drive and intake motors take M3x10. Flywheel and ramp take M3x8. An M3x10 in a flywheel motor goes about 7.2 into a 7 deep hole; an M3x12 in a drive motor bottoms out, and an M3x16 goes into the gearbox. Front axles are 50 mm and rear 54 mm; a 50 in a rear corner leaves only about 6 of 10 mm in the motor socket. *Measured.* **Fix:** make all four axles 54 (145 to 199; checked, the longer front one clashes with nothing). Counterbore the flywheel and ramp motor screws 1.2 deep instead of 3.2 so every motor takes M3x10, then re-check head clearance (launcher). Also engrave L/R and F/R on the mirrored drive plates and bearing blocks. Short and long bearings, and the two mecanum hands, need labelled bags.

**8. The front motor boss pocket may sag (drive).** The front inner plates print with a 22.4 ceiling, 6.2 up, with the shaft hole and screw holes starting in mid-air. The motor boss is 6, so there is 0.2 to spare. Normal sag would hold the motor off its face and tilt the shaft. *Measured; sag is judgment.* **Fix:** deepen the pocket to 6.8, or print that corner as a coupon first.

## Flat undersides and supports

All the flat undersides on the drive plates are hole ceilings: counterbores (6.4), bearing recesses (13.2 and 9.1), the collar pocket (14) and the motor boss pocket (22.4). **No supports are needed on the H2D**, and the biggest plate (220 x 185 x 12) fits. Ream the bearing seats and check finding 8. No single part takes a day: the longest is a launcher side plate, about 6.6 h.

## Order, empty table to inspection

No step needs a part that is already blocked in, apart from finding 3.

| Step | Work | Person-hours (judgment) |
|---|---|---|
| 0 | Fit coupons, correct constants, clean up prints | 3 |
| 1 | Cut and deburr 6 extrusions, the square tube and about 16 stainless shafts; bag and label screws | 4 |
| 2 | Press 117 inserts and the bearings; build 8 motors, set screws tight | 3 |
| 3 | Launcher on its bench (cad.md order) | 8 |
| 4 | Drive side plates, motors, collars, frame flat on the table, tray | 5 |
| 5 | Chains, shoes, outer plates | 2 |
| 6 | Set launcher on the rails; cheeks, funnel, roller, chain, guard | 5 |
| 7 | Hubs and wheels, pinch screws first | 2 |
| 8 | Switch, camera, 8 motor and 8 encoder leads, servo, sensors, ties, roofs, signs | 7 |
| 9 | Hub configuration, motor directions, chain tension, sizing and inspection check | 3 |
| | **Total** | **about 42** (first build; the module budgets add to 15) |

With three people in parallel that is about five 3-hour meetings, after printing. The brief sets no time limit.

- **Verdict:** fixable.
- **Worst step:** tensioning the intake chain and tightening the motor screw under it (finding 3).
- **Shopping list:** 2 spare UltraPlanetary motors with cartridges; XT30 extensions (one 50 cm), motor and encoder cables and joiners, RS485 cable, 5 master links (interfaces.md); square tube; M3 and M4x18 screws, 117 inserts, extrusion nuts, washers, zip ties, thread locker; wheels, hubs, camera, sensors and the other items priced in robot/bom.csv.
- **Print time:** 108 h and 2842 g for one set of 132 parts (PrusaSlicer, robot/cad/report.json; rough), before spares.
