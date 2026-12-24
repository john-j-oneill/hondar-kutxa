# Assembly review: whole robot (intake, launcher, drive)

Joined model: 325 printed and bought parts, 91 inserts, 97 screws (2 of them M3x30) and 10 grubs. Battery, drive motor and drive wheel swaps are good: the battery slides 150 mm out the back clear of everything (strap open), a drive motor comes out after 1 wheel grub, 2 face screws and 1 collar grub, and a wheel after 1 grub.

## Findings, worst first

1. **The disc insert cannot be fitted** (measured; launcher). It seats radially on the hub, 3.5 to 7.5 mm from the axis. The only way in is the 4.0 mm hole through the rim, and the insert is 4.6 mm. A 4.6 mm sweep outward hits 136 mm3 of disc. **Fix:** delete the insert and cut the thread straight into a 2.7 mm pilot, as the drive's grubs do. The 1.5 mm key also shaves 0.4 mm off the web: move the hole 0.5 mm inboard. The guard must be off to reach this grub.
2. **A belt or intake motor change will not fit between matches** (screws counted from the procedures; intake, drive). The right wall still comes off, now with 3 launcher screws, 4 rail screws, 2 sign screws and the rear wheel (it covers the D3 screw) on top of intake's 16: about 26 fasteners, plus cable ties. **Smallest fix:** no redesign. Pack a spare round belt and weld gear, practise welding it in place, rehearse the wall removal once, and inspect both belts at every match. If welding in place fails in rehearsal, intake must make the right wall removable on its own.
3. **Two print folders with different parts** (measured; intake). `cad/print/` still holds side plates and rear walls without the launcher and drive holes; the STL files differ from `robot/cad/print/` (e.g. left rear plate). Printing the wrong set wastes up to about 16 h on 6 parts. Only the launcher's cad.md warns of this. **Fix:** say "print only from `robot/cad/print/`" at the top of intake's and drive's cad.md.
4. **Swapping an omni breaks a glued cap; drive wheels hang on a thread in plastic** (measured from model.py; drive). The end cap is pushed on with CA and is the omni's only stop. Each rear wheel is kept on by one M3 grub in PETG, with nothing on the shaft end. **Fix:** give the omni cap an M3x4 grub instead of glue. Pack two spare hubs and check the grubs before each match, or add the same cap to the rear shafts.
5. **Motor leads are not proven to reach** (measured routes, lead lengths unknown; drive). Flywheel is short. Left drive is about 340 mm, right drive about 420 mm, and the intake lead (from X 180, round the back and across) longer still. REV lists power and encoder cables with the motor but no length here. Battery to switch needs about 190 mm, also unmeasured. **Fix:** lay string along the routes and measure the leads before step 8. Add extensions to the order.
6. **Three gear ratios in identical cans** (judgment; drive, or the build sheet). Flywheel 1:1, intake 5:1, drive 4:1+5:1 (two). No sequence has a step for building the cartridges, and a mix-up shows only when driven. **Fix:** add that step first and label each motor "FLY", "IN", "DL", "DR" with its ratio.
7. **The time budget is about double** (judgment). About 17 student-hours of work against 8 to 10 (table below). **Fix:** two groups (A: intake then launcher; B: inserts, motors, drive front ends), and an adult pre-cuts rods and shafts and welds the round belt. That is about 6 practices, still over 5.
8. **Some screws need a short L key, in order** (measured; launcher, drive). The left tower's 3 wall screws face the hub with 64 mm of room. The flywheel motor's 2 face screws are driven from the 40 mm gap to the wheel: tighten them before the wheel goes on. The front block screws have 96 mm. Motor face and rear high rail screws sit under the drive wheels. **Fix:** write these into the sequence (done below) and buy long-arm 1.5 and 2.5 mm L keys.

## Sequence and hours (judgment; rookie students)

| Step | Do | h |
|---|---|---|
| 0 | Coupons checked (printed beforehand). Cut 8 mm rods and hex shafts, sort and label parts | 1.5 |
| 1 | Build and label motor cartridges. All 90 inserts (disc one deleted), one iron | 2.5 |
| 2 | Intake, cad.md steps 1 to 7, no feet; weld belt, glue ramp, bands | 5 |
| 3 | Stand the intake on blocks and bench-test (feet are dropped, their inserts are reused) | 0.5 |
| 4 | Launcher: motor screws first, shaft, spacer, wheel, bearing, hood, tie bar, towers, disc and grub, guard | 1.5 |
| 5 | Set launcher on the walls, 6 screws. Before the hub | 0.3 |
| 6 | Drive: collar, motor, bearing, shaft into rails; beams; rails to plates; front blocks, shafts, omnis | 2.5 |
| 7 | Hub on tray, tray in, switch, signs (team number first), then rear wheels, battery, strap | 1.5 |
| 8 | Cables and ties, checked through full gate and plate travel | 1 |
| 9 | Hub configuration, motor directions, size and inspection check | 1 |
| | **Total** (brief: 8 to 10 h) | **17.3** |

## Verdict

**Verdict:** fixable. Finding 1 is a one-line model change; the rest can be handled by procedure.

**Worst step:** closing the intake's right side round the shaft cup, gear and both belts, and doing it again for every repair.

**Shopping list:** `parts.csv` is empty, so all of `robot/bom.csv`. Still unpriced or unchosen: 2 omni wheels, 6 hex bearings, 135 mm hex shafts, M3x4 grubs, 2 M3x30, servo horn and screw, #32 bands, strap, cable ties. Not listed: CA glue, motor lead extensions, spare round belt. Tools: insert iron, 1.5 and 2.5 mm long L keys, hacksaw and file, belt welder or lighter, calipers. Check the screw assortment holds 45 M3x12 and 50 M3x8.

**Print time:** 70.7 h, 1.94 kg, 68 parts (`robot/cad/report.json`, PrusaSlicer; rough for the P2S).
