# tip-the-hive: build guide

For rookie builders and their coach. **Plan on 6 two-hour practices** with two groups of 2 or 3 (you asked for 4 to 5). That also needs the coach's work between practices, and it has no spare time for reprints or the tests in `../cad/test_plan.md`.

Finished size about 15.7 x 17.2 x 12.8 in (limit 18), about 5.5 kg.

**Nothing has been built or run on real hardware.** Fits, feeding, the shot, shaking and strength come from computer models.

**Always:** eye protection to cut rods or shafts, press inserts, or weld belts, with a coach there. Tie back hair. No hands near a belt, gear or wheel while the robot is switched on.

**Where to look:** shapes in `cad/step/start.step`. Printed intake parts have their names cut into them: L and R are the robot's left and right, seen from behind, facing the way it drives forward. "Front" is the flap end.

**Carry the robot by the two channel walls. Never by the flap rod.**

## 1. Order, then measure

### On the robot

| Buy | Qty | Price $ |
|---|---|---|
| REV-41-1600 UltraPlanetary kit with HD Hex motor | 4 | 200.00 |
| REV-41-3334 servo | 1 | 32.50 |
| REV-41-1820 aluminium double servo arm | 1 | 7.75 |
| REV-41-1267 90 mm grip wheel | 1 | 7.75 |
| REV-41-1190-PK2 90 mm omni wheels (pack of 2) | 1 | 31.00 |
| REV-41-1349-PK4 hex shaft 135 mm (pack of 4) | 1 | 17.50 |
| REV-41-1326-PK12 hex bearing (pack of 12, 6 used) | 1 | 5.00 |
| 8 mm rod, 407 mm, 2-pack (walmart-14691867887) | 1 | 24.49 |
| 608 bearings, 20-pack (10 used) | 1 | 9.69 |
| 5 mm PU round belt, 3 m (780 mm used, rest spare) | 1 | 9.99 |
| M3 heat-set inserts, 420-piece kit (78 used) | 1 | 28.11 |
| M3 screw assortment, 1000 pieces. Check it holds 48 x M3x8 and 43 x M3x12 | 1 | 21.99 |
| **Sum** | | **395.77** |
| REV-31-1595 Control Hub | 1 | 375.00 |
| REV-31-1302 12 V slim battery | 1 | 60.00 |
| REV-31-1387 switch cable and bracket (bracket not used) | 1 | 13.00 |
| Filament: 3 spools PETG (red, white, blue) at 18.99, 1 spool TPU 95A at 41.99 | | 98.96 |

**Not priced:** 12 x M3x4 grub screws, 2 x M3x30 screws, 4 #32 rubber bands, 1 hook-and-loop strap (10 mm), 2 cable ties 4.8 mm, about 20 ties 2.5 mm, CA glue. Motor power and encoder cables (check the kit boxes) and any extensions. The 75 mm hex shaft said to be in each motor box (check; if missing, cut 40, 49 and 49 from spare 135 mm shafts).

**Also needed, not on the robot:** charger REV-31-1299 (39.50), Driver Hub REV-31-1596 (275.00), gamepad REV-31-2983 (26.00), spare 20 A mini blade fuses (4.79). Skip what you already own.

**Tools:** insert iron, 1.5 and 2.5 mm long L keys, hacksaw, file, calipers, belt welder or lighter.

### Measure before the big prints (coach)

| Measure | Expected | If different |
|---|---|---|
| Fit coupons: 608, rod, TPU grip, hex, insert, self-cut hole, screw, head, tab slot | all fit | change the CAD, reprint coupon |
| **Switch coupon: snap the real switch in both holes, and pass its leads through** | 28.5 x 10.6 holds | if only 27.5 holds, set `SW_W` in `drive/cad/model.py` and re-export **before printing the left rear side plate** |
| Smallest and largest POLLEN | 67.3 and 74.9 mm | tell the coach who keeps the CAD |
| Motor plug with its lead bent | under 20 mm (intake), 21 (flywheel) | guard or left sign may foul |
| How far a 5 mm hex goes into a motor, by hand: one with no cartridge, one with cartridges | 10 mm from the end of the round boss | stop: shaft lengths change |
| Grip wheel hub | one face flush, the other 11 in | spacer lengths change |
| Servo arm hub against the servo's round boss | clears (0.7 mm) | tell the coach |
| Motor, encoder and switch lead lengths | see section 5 | order extensions |

**Team number (coach):** before printing the signs, set `TEAM_NUMBER` on line 36 of `drive/cad/model.py` (now `00000`). Then run `python3 scripts/cad.py <design>/robot/drive` and `python3 scripts/robot.py <design>/robot`, where `<design>` is `teams/rookie-claude/biobuzz/designs/tip-the-hive`.

## 2. Printing (coach, between practices)

**Robot parts: print only from `robot/cad/print/`.** The same names in other folders are missing holes. The only exceptions are the three test coupons, which are not in that folder. 68 parts, about 2.0 kg, 72 h (Bambu P2S, estimate), so start at least a week ahead. TPU does not feed through the AMS.

| Batch | When | Files | g | h |
|---|---|---|---|---|
| 0, tests | first | `../cad/print/fit-coupon-petg.stl`, `fit-coupon-tpu.stl`; `drive/cad/print/fit-coupon-switch.stl`; `launcher-right-spacer.stl` (try its thin end in a 608) | about 30 | |
| 1 | before practice 1 | `intake-`: 4 channel walls, 2 splices, 4 tension shims, 4 side plates, 6 braces, belt bed, upper roller sleeve, motor shaft cup, intake motor mount, gate finger, gate servo bracket | 1052 | 32 |
| 2 | before practice 1 | all 8 `launcher-`; `intake-`: flap roller, conveyor belt (**scale 99.3%**), floor lip, sprung plate, plate entry ramp, motor gear pulley, upper roller gear, flap pulley, 3 flap spacers, motor end guard | 553 | 25 |
| 3 | before practice 2 | all 22 `drive-` | 400 | 15 |

Print each file the way up it comes, with no supports.

| Parts | Material | Walls / infill |
|---|---|---|
| Channel walls | PETG | 4 / 25% |
| Side plates, braces, flap pulley, motor end guard | PETG | 4 / 30% |
| Splices, sleeve, servo bracket | PETG | 4 / 40% |
| Motor gear pulley, upper roller gear, gate finger | PETG | 5 / 60% |
| Intake motor mount | PETG | 5 / 50% |
| Motor shaft cup / flap spacers / tension shims | PETG | 4 / 60%, 4 / 20%, 3 / 60% |
| Belt bed, sprung plate / entry ramp | PETG | 3 / 20%, 6 / 20% |
| Conveyor belt / floor lip / flap roller | TPU | 4 / 20%, 6 / 20%, 3 / 20% |
| Towers / flywheel spacers | PETG | 4 / 40% (do not print weaker: shaking) |
| Flywheel disc | PETG | 5 / 90% |
| Hood / tie bar / disc guard | PETG | 3 / 15%, 3 / 30%, 2 / 15% |
| Drive rails, beams, tail bar, hub tray | PETG | 3 / 20% |
| Drive hubs, front blocks / collars / omni spacers | PETG | 4 / 25%, 4 / 60%, 3 / 40% |
| Drive wheels (these are the tyres) | TPU | 3 / 15% |
| Signs: red, change to white at 2.0 mm. Blue spare set: same two files, blue then white | PETG | 2 / 15% |

## 3. Cut and prepare (coach, before practice 1; eye protection)

| Stock | Cut |
|---|---|
| 8 mm rod no. 1 | 330 (flap axle) |
| 8 mm rod no. 2 | 123 (upper roller), 99 (lower roller), 99 (tension idler) |
| 135 mm hex, one | 129 (flywheel) |
| 135 mm hex, one | 60 and 60 (omni axles) |
| 75 mm box shafts | 40 (intake motor), 49 and 49 (rear wheels) |

- File flats 0.7 mm deep (7.3 mm left across). Flap axle: 66 to 75 mm from one end; call that end right. Upper roller rod: 43 to 57 mm from the left end, and the last 13 mm at the right end, both on the same side.
- On the flywheel, intake and rear-wheel shafts, mark a line **10 mm from the motor end**.
- Cut the round belt to about 780 mm. Weld it into a loop, and weld one spare.

## 4. Practices

| Practice | Group A | Group B | Coach between, after it |
|---|---|---|---|
| 1 | Inserts into all intake parts (A1) | Gearboxes and labels (B1), launcher build (B2) | Print batch 3 |
| 2 | Intake steps A2 to A5 | Drive inserts, rails, hubs, hub on tray (B3); servo to middle (B4) | |
| 3 | Intake steps A6 to A9 | Finish B; test-fit leads and note extensions | Order extensions |
| 4 | Join: J1 to J3 | Join: J4 to J6 | |
| 5 | Wheels, battery, wiring (J7, section 5) | First power-up (section 6) | |
| 6 | Set gate and belt step, spin-up test, shoot, check for inspection | | |

Screws: M3x8 and M3x12 are socket heads. Snug, then a quarter turn. Do not crank screws into plastic.

### A1. Inserts (78 in all; iron at insert temperature, coach, eye protection)

Press each one straight until flush. Let it cool before a screw goes in.

| Part | Inserts |
|---|---|
| Each front channel wall | 2 |
| Each rear channel wall (splice, launcher, and bracket on L or motor mount on R) | 6 |
| Each of 6 braces (2 in each end) | 4 |
| Belt bed (2 each side edge) | 4 |
| Each rear side plate, in the step where the front plate laps | 2 |
| Each of 4 side plate pieces, inside face, low down (**the drive needs these**) | 2 |
| Left plates, inside, for the hub tray (2 rear, 1 front) | 3 |
| All 4 plate pieces, outside, for the signs | 1 |
| Servo bracket | 2 |
| Upper roller sleeve, upper roller gear, flap pulley | 1 each |
| Hood (2 each end), right tower outer face (2). **Do these first**, group B needs them | 6 |
| Each drive rail, on the face against the side plate (group B, practice 2) | 2 |

Check: every hole in the list has an insert, flush, and a screw starts by hand.

### B1. Motors

1. Fit cartridges: two motors **4:1 + 5:1**, one **5:1**, one **none**.
2. Label them DL, DR, IN, FLY.
3. **On each motor, find the small set screw in the round boss.** Back it out until the shaft slides in. It is hidden once the motor is mounted.

Check: by hand, DL and DR turn hardest, FLY turns easiest.

### A. Intake

**A2. Walls.** (L and R walls are alike unless said.)
1. Press 608 bearings into the walls and front side plates.
2. Join each wall's front and rear with its splice: **4 M3x8** per wall.
3. Screw the 3 braces to each wall (NOSE, LOW, HIGH), heads inside the channel: **6 M3x12** per wall.
4. Press the shaft cup into its 608, then into the right wall.

Check: walls are flat and straight; no screw head sticks into the channel.

**A3. Rollers and belt.**
5. In the left wall, fit the lower rod and the idler rod.
6. Put one shim above and one below each idler bearing (this is "middle" tension).
7. Fit the upper rod with its sleeve. Tighten **1 grub** onto the sleeve's flat. The long end goes right.
8. Fit the floor lip's tabs and the belt bed. Put the conveyor belt round all of them.

**A4. Close the channel.**
9. Glue the entry ramp onto the sprung plate (CA glue, coach, eye protection).
10. Put the plate's tabs in the left wall slots. Close with the right wall.
11. Screw the bed from outside: **4 M3x12**.
12. Screw in the band pegs (they cut their own thread): **4 M3x8**. Add the 4 bands.

Check: rollers spin by hand; the belt does not rub the walls; the plate lifts and springs back.

**A5. Gate.** Do step 15 only after group B has put the servo at its middle (B4).
13. Screw the servo into the bracket, **2 M3x8** on a diagonal.
14. Screw the bracket to the left wall: **2 M3x8**.
15. Push the metal arm onto the servo spline, pointing left to right. Fit the arm's centre screw (no deeper than 6 mm).
16. Screw the finger to the arm through the open-topped wall slot: **2 M3x8**.

Check: with power off, the finger lies across the channel and nothing rubs it.

**A6. Intake motor.**
17. Push the 40 mm shaft into motor IN up to the 10 mm line.
18. **Tighten the boss set screw now.** Pull the shaft by hand: it must not move.
19. Screw the motor to the motor mount: **2 M3x8**.
20. Slide the motor gear pulley on the shaft, and loop the round belt on it.
21. Screw the mount to the right wall, shaft end into the cup: **2 M3x30**.
22. Fit the upper roller gear and tighten **1 grub** on its flat.

Check: turn the gear by hand; belt and pulley turn, gear teeth do not bind.

**A7. Rear plates.**
23. Screw each rear side plate to its HIGH brace: **4 M3x12** in all. The right one slides over the motor.
24. **Plug the power and encoder leads into the motor.**
25. Screw on the motor end guard (no inserts): **2 M3x8**.

**A8. Flap roller.**
26. Put the flap rod into the left front plate, flat end to the right.
27. Thread on: spacer with 1 groove, flap roller (middle), spacer with 2 grooves, flap pulley, spacer with 3 grooves.
28. Tighten the pulley's **grub** on the flat. Loop the round belt over the pulley.
29. Put the right front plate on the rod.

**A9. Front plates.**
30. Screw the front plates to the NOSE and LOW braces: **8 M3x12**.
31. Screw each front plate to its rear plate: **4 M3x8** in all.

Check: rest the intake on two blocks. Turn the gear: flaps, both belts and rollers all move, and nothing jumps off.

### B2. Launcher (on the table)

1. Push the 129 mm shaft into motor FLY up to the 10 mm line.
2. **Tighten the boss set screw now.** Pull the shaft: it must not move. If it stopped short of the line, stop and get the coach.
3. Seat the motor in the recess on the left tower's outer face, flats front and back. From the inside face: **4 M3x8**.
4. Slide on the long spacer, then the grip wheel, **round hub boss to the left**.
5. Press a 608 into the right tower from outside, up to its lip (it stands 2 mm proud).
6. Slide on the stepped spacer, thin end out.
7. Hold the tie bar and hood against the left tower, then add the right tower. **4 M3x8** through the hood slots, hood in the middle of the slots.
8. Push on the disc, small boss against the bearing. Drop **1 grub** through the hole in the rim and tighten it onto a shaft flat.
9. Screw on the disc guard: **2 M3x8**.

Check: the wheel spins freely by hand and does not touch the hood or towers. No end rattle.

### B3. Drive parts

1. Press **2 inserts** into each rail.
2. Lay a rail outer face down. Drop a rear collar into its nose hole.
3. Push a 49 mm shaft into motor DL (or DR) up to the 10 mm line. **Tighten the boss set screw** on a shaft flat. Pull the shaft: it must not move.
4. Feed the shaft through the collar and seat the motor. From outside: **2 M3x8** in the diagonal holes.
5. Slide a hex bearing over the shaft into its seat in the rail, from outside.
6. Turn the shaft until the collar's hole faces the slot below. Tighten **1 grub** through the slot.
7. Stretch each tyre onto its drive hub.
8. Sit the Control Hub on the tray ledges between the end stops: flat back to the tray, motor ports to the rear, USB side up. Fasten with **2 ties**.

Check: each shaft turns (stiffly, through the gears) and does not slide in or out.

*Step 3 differs from `drive/cad/model.py`'s order, which adds the shaft after the motor. Done that way the set screw cannot be reached.*

### B4. Servo to middle

1. Coach and the programmer connect battery, switch and Control Hub on the table, with the servo on servo port 0 and no arm on it.
2. Command position 0.5. Switch off and unplug the servo.

### J. Join

**J1. Hub tray.** Screw it inside the left side plates: **3 M3x12**. **The hub goes in before the launcher.**

**J2. Launcher.** Lower it straight down over the channel walls (gate can stay on). From outside, **4 M3x8**; use a short L key on the left, by the hub.

**J3.** Tie the flywheel motor's leads to the left tower with 2 ties. Check: wheel still spins freely; round belt does not touch the right tower.

**J4. Rails.** Slide the front beam, rear beam and tail bar into one rail, then add the other. Lift the unit in from below. Each side: **2 M3x12** low, from inside; **2 M3x12** high, from outside through the side plate (8 in all).

**J5. Front wheels** (each side).
1. Put a hex bearing into the front block (inner side) and one into the side plate (outside).
2. Screw the block to the plate from inside: **2 M3x12**.
3. Push a 60 mm shaft in from outside, through an inner collar. Tighten its **grub**.
4. Add the thin spacer, omni wheel, outer collar. Tighten its **grub**. No glue.

Check: omnis spin freely and have almost no side play.

**J6. Switch and signs.**
1. From outside, feed the switch leads through the hole in the left rear plate, then snap the switch in.
2. Screw on the signs: **2 M3x8** each.

**J7. Rear wheels and battery** (practice 5; wheels go on last, they cover screws).
1. Slide each drive hub with tyre onto its shaft. Tighten **1 grub** through the hole in the tyre.
2. Slide the battery in from the back, lead end rearward and on the left. Lower it between the two lips. Close the strap.

To remove the battery: open the strap, lift the back end 6 mm, slide out.

## 5. Wiring (switch OFF, battery unplugged until the end)

| Cable | Plugs into | Path, tied where | About mm |
|---|---|---|---|
| Left drive motor, power + encoder | motor port 0, encoder 0 | under the rear beam, behind it, up the left side to the hub's rear end | 260 |
| Right drive motor | motor 1, encoder 1 | same, from the right | 330 |
| Intake motor | motor 2, encoder 2 | out of the guard rearward, round behind the right rear plate, above the wheel. Tie it at the plate hole (128 mm behind the middle, 100 mm up). Then under the rear beam, to the left | 540 |
| Flywheel motor | motor 3, encoder 3 | 2 ties on the left tower, down behind the hub | 210 |
| Gate servo | servo port 0 | down inside the left wall to the hub's bottom | 110 (lead is 300) |
| Battery to switch | switch input | from the rear of the battery, round to the switch | 170 (battery lead 150, plus the switch's) |
| Switch to Control Hub | hub XT30, rear end | from the switch forward to the hub | measure |

Use 10 ties (2.5 mm) on the holes in the rear beam, rails, side plates, tray and left high brace. Leave a little slack. Keep every wire away from wheels, both belts, the gate finger and the sprung plate (lift it to check).

## 6. First power-up (coach; eye protection)

Set the robot on two blocks so **all four wheels are off the ground**. Remove balls. Hands off. One person holds the Stop button and says "going". Code and motor names are in `software.md`.

1. Switch on. The hub light comes on; the Driver Station connects. If anything smells hot, switch off.
2. Run one motor at a time, at low power, for 2 seconds.

| Motor | Right direction | Also look for |
|---|---|---|
| Left drive, then right drive | top of the wheel goes forward | no ticking or rubbing; encoder number goes up |
| Intake | bottom of the flaps goes backward; ramp belt top goes up toward the back | belts stay on; nothing gets warm |
| Flywheel | top of the wheel goes forward | no rubbing, disc guard quiet |

3. Wrong way: fix it in the code, not by swapping wires.
4. Gate: find the closed and open positions in small steps. Stop if it buzzes against something.

**Flywheel spin-up (practice 6).** Robot held on its blocks. **Nobody in front of, behind or above the wheel and hood.** Everyone stands off to the sides. Do not touch the towers. Set a phone on a tripod at the left side, filming the top of the left tower in slow motion with a ruler behind it. Run 2000 rpm, then up in steps of 200 to 3000. Stop at once if the tower blurs, buzzes or walks. The models predict little movement, but the margin is small. If it shakes, do not run it: check the disc, screws and print settings.

## 7. Before every match

1. Charged battery in, strap closed, pull it gently.
2. Signs: right colour, right number, screws tight.
3. Grubs tight: rear wheels and 6 collars.
4. Screws tight: drive motors, launcher to walls, hood.
5. Both belts on, no cracks. Round belt weld sound.
6. Hub ties tight, plugs pushed in, no loose wire.
7. Turn each wheel and the flywheel by hand: nothing rubs.
8. Guards on. Nothing loose inside, including balls in the side bays.
9. Gate closed; no more than 4 pre-loaded balls.
10. Switch on, gamepad connected, right program chosen.

## 8. Repairs and spares

Switch off first.

| Breaks | Swap | Spare to have |
|---|---|---|
| Rear wheel or tyre | loosen 1 grub, pull off | 2 drive hubs, 2 tyres |
| Bent rear shaft | wheel off, loosen collar grub and 2 motor screws, motor out with shaft, loosen boss set screw | 2 shafts of 49 |
| Omni or front shaft | omni collar grub, wheel off; then inner collar grub, shaft out | 2 shafts of 60, 2 collars, 1 spacer |
| Gate finger | 2 M3x8 on the arm | 1 finger |
| Round belt | weld in place (practise once) | 1 welded loop and cord |
| Conveyor belt, or intake motor | **not between matches**: launcher off (4), right omni off, right side plates off with rail and sign, guard, bed screws, 2 M3x30, upper gear, right wall | 1 belt |
| Rubber bands | loop on new ones | 8 |
| Flywheel disc grub | guard off (2) | grubs |
| Battery or switch | strap; or unplug and unclip | charged battery, switch |

## Still open: know these

| Risk | What to do |
|---|---|
| A NECTAR can reach the flaps (15 to 17 mm overlap): penalty risk | Test it; drivers keep NECTAR away from the mouth |
| A 5th ball can sit under the flaps | Driver stops at 4; short reverse pulses |
| The mouth is narrow (catches about 12 to 16 mm off centre) | Practise lining up |
| A dropped ball can rest in the hood mouth or side bays | Stay out from under a tipping HIVE; check after. Coach decides on covers |
| Towers may shake | Spin-up test above |
| Grubs and hub ties can loosen; motor screws can creep | Checks above; retighten motor screws after the first practice |
| Switch snap fit untried | Coupon; check it has not popped out |
| Lead lengths unknown | Measure in practice 3 |
| Printed wheel hex may wear | Watch for wheel wobble or slip |
| Inspection may ask about the servo | Bring REV's REV-41-3334 spec sheet |
