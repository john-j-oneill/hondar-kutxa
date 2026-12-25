# Assembly review: known-spots-only, whole robot

The arm alone is reviewed in `../../cad/reviews/assembly.md` and is not repeated here.

## Sequence, empty table to inspection

Hours are person-hours, judged for students who have built REV before. "(n)" points to a finding.

| # | Step | h |
|---|---|---|
| 1 | Print 41 parts (machine time, below) and the fit coupon. Fit inserts. | 3 |
| 2 | Cut extrusion and shafts. Drill and tap rails and stubs. Tap the four wheel stubs. | 4 |
| 3 | Cut and drill 7 aluminium parts, including the slots in the cross plate (3). | 8 |
| 4 | **Load every slot nut** (2). Screw rails to cross members (12 M3x20). | 1.5 |
| 5 | Motors to motor plates, plates to rails, stubs, wheels. | 2.5 |
| 6 | Decks (flat-head screws before hubs), hubs, strap through tray, tray, switch, stubs, sign posts. Wire and test-drive. | 4 |
| 7 | Lift bench: cubes to beam, bearing blocks, outer plate, pulley hubs, cross shaft and its gear. Motors on the inner plate, then stub gears, then inner plate on (4). Side plates, bulkhead. Check square and travel. | 8 |
| 8 | Lift onto drive (J1, J3). Sensor post. Latch: crank screw in horn, horn on servo, carrier, pin (5). | 2.5 |
| 9 | Arm on bench. Hooks and latch tab on the cross plate (5), then plate to carriages (J11). | 5 |
| 10 | Arm cable loop (1), lift, latch and sensor leads, ties. Swing and lift by hand, then powered. | 4 |
| 11 | Signs, size check, fix what binds, hang 20 kg on the hooks. | 3 |

About **45 person-hours**: three students over five or six 3-hour meetings, if nothing is reprinted. `interfaces.md` budgets 21 h, which I think leaves out the metalwork, wiring and rework. The brief sets no build time.

**Between matches:** battery, strap and plug, no screws; it slides out right with a clear path (measured). Wheel, 1 screw. Drive motor, wheel off then 4 screws, out from underneath (path clear, measured); move its stub across (1 set screw). About 5 minutes. Lift motor, not possible as drawn (4). Stub nose, 1 screw.

## Findings, worst first

1. **The arm cable loop is too short (measured, from CAD positions).** The lowest tie holes on the cross plate are at Z 200 and rise 688 mm to BASKET. The anchor is the tray's rear wall at Z 92, Y -197. That is 798 mm in a straight line, and `interfaces.md` allows 750 free. The first high BASKET pulls the leads out. With the lift down the two ends are about 150 mm apart, so some 600 mm of slack has nowhere defined to go (judgment: it lands on the tiles or snags the hooks). **Fix:** at least 900 free in a sleeve, tied to an elastic cord that takes up the slack. One 36 in extension will not cover the whole run, so plan two in series. Try it by hand through the full lift before powering.

2. **Slot nuts get locked out (measured).** J1 needs 6 nuts in the front slot of the middle drive cross member, whose ends are closed by the rails at step 4. The drive instructions do not list them, so adding them later means taking the frame apart. The top beam needs 16 (6 front, 4 rear, 6 top) before the side plates cover its ends; the lift order puts the side plates before the bulkhead and sensor post. Each rail's outer slot takes 12 in a fixed order. **Fix:** one nut table at the front of the build instructions, slot by slot. No CAD change.

3. **The aluminium cannot be made from the files (measured).** `cross-plate.dxf` lacks the three slots for the hooks and latch tab, which the lift CUTS only in the joined model. There is no DXF or drawing for the bulkhead, two side plates, two hooks or latch tab. The hooks have a 15 degree undercut that holds the robot up. **Fix:** add the slots to `cross_plate()` and export a 1:1 DXF of all seven.

4. **One lift screw cannot be driven, and it blocks a motor swap (measured).** The inner motor plate's foot screw (J7) has its head 3.4 mm under motor A. The motor screws are under the gears, so the motors must be on the plate before the plate goes on, which covers the foot screw. To swap a motor the plate has to come off, and the foot screw cannot be undone with the motor there. **Fix:** delete that screw and foot; the three spacers hold the plate. A swap is then 3 spacer screws, slide the plate right, 4 motor screws. Check by hand that the plate stays stiff.

5. **Two written steps do not go together (measured).**
   - J9 (latch tab): the screw head is 9 mm from the slide once the plate is on its carriages. Fit the tab and hooks to the plate first.
   - Latch: the horn's crank screw is driven from below, 2 mm above the servo, so it goes in with the horn off the servo. The pin carrier overlaps the horn's centre screw, so that goes in before the carrier. The written order is "pin and carrier, horn".

   **Fix:** change the order in `interfaces.md` and the lift `cad.md`.

6. **Look-alike parts (judgment).** Three motor ratios (18.9:1 drive, 27.4:1 lift, arm) share one outside. Mecanum wheels come in two hands (1656 front right and rear left). Left and right motor plates are mirror images. The 5:1 cartridges must come partly from unused kits: the build needs 8 and its 6 motors bring 6. **Fix:** label each gearbox with ratio and position as it is built, and each printed plate L or R. Keep one spare drive motor already geared, with its stub.

7. **The drive stubs rest on an unchecked set screw (judgment).** The end screw holds each wheel to its stub. Only a set screw in the gearbox output holds stub and wheel to the motor, and the CAD marks it assumed. **Fix:** check a real UltraPlanetary output before drilling the plates' key holes. If it has no set screw, the stub needs another stop. Use thread locker here and on screws into metal.

Also: the Control Hub's side ports are behind the right sign (4 screws), and the lift's right side plate covers part of that side. Check with the real hub, or plan on Wi-Fi only.

**Verdict:** fixable. Findings 1 to 5 are a longer cable, one deleted screw, DXF exports and text.

**Worst step:** step 8 onto step 4: offering up the bulkhead and finding no nuts in the closed cross member.

## Shopping list

Beyond `parts.csv`; prices and pack counts are in `../bom.csv`.

- Control Hub, two 240 mm slide kits, two pulley hubs, mecanum set, switch, 2 touch sensors, 3 horns, 2 sheets of 6061.
- M3 and M4 screws, nuts, washers, inserts, zip ties, strap, rubber sheet, PETG (870 g), a little TPU.
- **Not in `bom.csv` at all (measured):** servo, motor, encoder and sensor extensions, wire and connectors. Check also the hub-to-hub data and power leads and the motor leads against what the kit drawers hold.
- Tools (judgment): M3 tap, drills, saw, jigsaw or mill and files for the plate windows and slots, hex keys (2, 2.5, 3 mm, short and long), small spanners, thread locker.

The `motors: 9` in `figures.json` counts two "plug space" boxes; the robot has 7.

**Print time:** 31.6 h, 41 parts, 876 g (PrusaSlicer, `../cad/report.json`; not Bambu's slicer). Longest parts are about 2.5 h, so a failure is cheap.
