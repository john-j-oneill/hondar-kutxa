# tip-nonstop: build guide

About 17.5 x 17.7 x 15.0 in (limit 18), about 11.4 kg (part guesses). **Nothing has been built or run on real hardware.** Fits, feeding, shot, shaking, strength, cable lengths and repair times come from CAD and computer models. Left and right are the robot's own; **front is the intake end**; the launcher shoots out the back.

**Time: about 52 person-hours** (my estimate; a reviewer put an earlier version at 42), plus about 135 h of printing. With three people, about six 3-hour meetings.

Eye protection to cut, drill, tap, press inserts, and whenever anything turns under power. Hands, hair and sleeves away from chains, rollers and flywheels.

## 1. Measure and order first

| Measure | CAD assumes | If different |
|---|---|---|
| Fit coupons (`cad/print/`: PETG, TPU bore; `robot/drive/cad/print/`: switch) | all fit; switch hole 27.5 x 10.6 | fix constants at the top of the module's `model.py`, re-export |
| C270 body, clip off | 73 x 32 x 30 | `drive/cad/model.py`, `CAM_W/H/D` |
| Square tube | 8.0 outside, 6.0 inside | `intake/cad/model.py` |
| #25 chain width | 7.8 | check chain clearances |
| XT30 and motor plug length | 25 behind a sign | sign may foul |
| Break beam body; colour sensor plug; horn | see `robot/measured.md` | arm or plate edit |
| Motor, across flats | 38 | brace and cap fit |
| Battery lead length and XT30 gender (REV's drawing and page disagree) | 150 | order the right extensions |
| What is in the motor boxes (power and encoder cables, length) | nothing | changes the cable order |

To change a printed part (`<c>` = `teams/competitive/biobuzz/designs/tip-nonstop`): run `python3 scripts/cad.py <c>/robot/drive/cad` (or `<c>/robot/intake/cad`, or `<c>/cad` for the launcher), then `python3 scripts/robot.py <c>/robot`.

**Team number, before printing the signs:** set `TEAM_NUMBER` on line 14 of `robot/drive/cad/model.py` (now `00000`), then run both commands for `drive`.

### Shopping: must buy

| Item | Qty | $ |
|---|---|---|
| REV-31-1595 Control Hub (skip if you own one) | 1 | 375.00 |
| goBILDA 3213-3606-0002 96 mm mecanum set (2 of each hand) | 1 set | 169.99 |
| goBILDA 1309-0016-2005 Sonic Hub | 4 | 31.96 |
| REV-31-1387 switch cable | 1 | 13.00 |
| Logitech C270 (960-000694) | 1 | 29.99 |
| REV-31-1557 Color Sensor V3 | 1 | 20.75 |
| Adafruit 2168 break beam (each is an emitter and receiver) | 2 | 11.90 |
| REV-41-1828 servo horn (comes with its screw) | 1 | 7.75 |
| REV-31-1392-PK2 XT30 30 cm (battery to switch) | 1 pack | 9.25 |
| REV-31-1429-PK4 motor joiners; REV-31-1388-PK4 4-pin joiners | 1 each | 13.75 |
| REV-41-1366-PK5 #25 master links (5 chains) | 1 pack | 6.00 |
| Thin rubber bands, #33 | 1 pack | 8.99 |
| M3 heat-set inserts kit (**149 needed**; M3 count in the kit not confirmed) | 1 | 28.11 |
| M3 socket screw assortment (count per length not confirmed; table below) | 1 | 21.99 |
| REV-41-1126 M3 nuts, 100 (31 used) | 1 | 6.00 |
| M3 9 mm washers, 100 (19 used) | 1 | 3.19 |
| 2.5 mm zip ties (REV-41-1161, check the width) | 1 pack | 5.00 |
| 22 AWG wire kit (beam splices) | 1 | 29.99 |
| Filament: 4 PETG, 1 TPU 95A, 3 PLA (red, blue, white) | 8 spools | 169.92 |
| **Priced sum (includes the Control Hub)** | | **962.53** |
| Only if the motor boxes lack cables: REV-31-1413-PK4 x3, REV-31-1408-PK4 x4 (50 cm) | | 76.50 |

**Must buy, not priced in our files:** 8 x 8 x 1 aluminium 6061 square tube (301 long, buy two lengths); 2 x XT30 extension 50 cm (hub to hub, 30 cm is too short); 1 m JST PH 3-pin RS485 cable; **16 x M4x18** plus spares; 1 M3x6 set screw; 2 M3 nylocs; 4 M3 7 mm washers; hook-and-loop strap 15 x 250; medium thread locker; heat-shrink.

Screws used: M3x6 4 (plus the horn's and one set screw), M3x8 72, M3x10 85, M3x12 24, M3x16 32, M3x20 12, M3x25 15, M4x18 16.

**Check you own (not in `parts.csv`, not priced):** Driver Hub, gamepads (rumble wanted), battery charger.

**Tools:** insert iron; M3 tap; 2.5 and 3.4 mm drills; hacksaw, file; chain breaker; soldering iron; calipers; 1.5 and 3 mm keys; 2.5 mm ball-end driver, short L key; 18 in sizing gauge.

### Spares for playoffs

| Item | Qty | $ |
|---|---|---|
| goBILDA Sonic Hub (for the spare cartridges) | 4 | 31.96 |
| Second mecanum set (2 of each hand) | 1 | 169.99 |
| 20 A ATM mini fuse, 5 pack (ATM-20) | 1 | 7.45 |
| #25 master links, second pack | 1 | 6.00 |
| Break beam | 1 | 5.95 |
| **Priced sum** | | **221.35** |
| **Second battery REV-31-1302** (you need it from the first event); spare strap, ties, M4x18, chain | | not priced |

### Already owned (no purchase)

11 UltraPlanetary HD Hex (8 used, **3 spares**), servos (1 used), Expansion Hub, 2 x 90 mm grip wheels, 1 battery, and from the starter kit all gears, sprockets (**all four 15T used: no spare**), #25 chain (258 of 480 links), hex shafts, bearings (20 short, 5 long), 13 collars, 15 mm extrusion (6 of 16 x 420 mm).

## 2. Printing

**Robot parts: only from `robot/cad/print/`** (153 parts, 3.67 kg, 135 h by PrusaSlicer, rough). The coupons are not there.

| Batch | Files | Parts, g, h | Start |
|---|---|---|---|
| 0 | `cad/print/fit-coupon-petg`, `fit-coupon-tpu-bore`; `robot/drive/cad/print/fit-coupon-switch`; then one `intake-finger-disc` | 3+1, about 33 g, 2 h | now |
| 1 | `launcher-*` | 73, 1449, 54 | about two weeks before meeting 1 |
| 2 | `intake-*` | 36, 604, 27 | before meeting 1 |
| 3 | `drive-*` (each sign panel **twice**: red and blue) | 44, 1614, 54 | before meeting 1 |

- Meeting 1 sets inserts in all of them, so print all three batches first.
- `launcher-side-plate-*` are 314 x 323 mm: they only just fit the H2D. No brim on the long side.
- **Supports on for the two `launcher-motor-brace-*` only.** The check's "supports" notes on drive parts are hole ceilings: none needed.
- Sign panels: PLA, change to white at 1.8 mm. Sign holders: a dark colour.
- Before the big launcher prints, consider tests 1 to 3 of `cad/test_plan.md` on a plywood rig. They have not been run.

| Material | Walls / infill | Parts |
|---|---|---|
| PETG | 3 / 20 | funnel halves, channel halves, lid, sign holders, bay roofs |
| PETG | 3 / 25, 3 / 60 | chain guard; wheel spacer |
| PETG | 3 / 40 | roller covers, roller spacers and end spacers, hood strap |
| PETG | 4 / 25, 4 / 30 | hood halves, rear inner plates; side plates, sensor arms |
| PETG | 4 / 40, 4 / 50, 4 / 60 | motor plates, rear strip, switch box; feet, stub bracket; sprocket spacer |
| PETG | 4 / 90 | axle spacers |
| PETG | 5 / 30 to 50 | tray, camera post and cradle, outer plates, hub caps, cheeks, head ties, braces, caps |
| PETG | 5 / 60 | gate flag, bearing blocks, end hubs, rear spacer blocks |
| PETG | 6 / 50, 6 / 80 | sign legs; chain shoes, tensioner shoe |
| PETG | 8 / 80, 8 / 90 | inertia rings, sleeves; front inner plates, battery latch |
| TPU | 3 / 20, 25, 30, 50 | launcher discs, intake discs, intake spacers, floor lip |
| PLA | 3 / 40 | sign panels |

Mark L/R and F/R on the drive plates and bearing blocks as they leave the printer. Bag screws by length.

## 3. Meetings (three people)

| Meeting (step groups below) | Person 1 | Person 2 | Person 3 |
|---|---|---|---|
| 1 | A: cut, tap, drill | B: inserts, bearings | C: motors |
| 2 | D: launcher | E: intake | F: drive frame |
| 3 | D | E, spare roller | G: chains, plates |
| 4 | H: join | I: cartridges | J: hubs, camera, sensor leads |
| 5 | J: wiring, signs | J | spare units |
| 6 | First power-up, spin-up, gauge (all) | | |

## 4. Steps

### What gets buried: do these first

| Do this | Before | Or else |
|---|---|---|
| Rail nuts in every slot; 3 nuts in the intake brace | frame closes; cheeks close | cannot be added |
| Motor set screws: **tight** on 2 flywheel, ramp, intake; **removed** from 4 drive motors | motor is mounted | hidden in the plate |
| Hub pinch screws | wheel goes on | inside the wheel |
| Flywheel motor screws | 60T gears | under the gear |
| Ramp motor screws | chain A, stub bracket | behind them |
| Front motor screws | front sprocket | under the sprocket |
| Lip and funnel screws | launcher goes in | funnel cannot go in later |
| Battery tray screws | battery | the two on the flywheel rail are driven up through holes in the tray floor |
| Side rail screws, launcher foot side screws, head tie screws into the drive plates | launcher goes on the robot | behind the launcher or its plates |
| Cheek screws (two a side), front and rear outer plate screws near the axles | wheels | only with the wheel off |

### A. Prepare

1. Cut 15 mm extrusion: 3 x 298, 2 x 318, 1 x 322.
2. Tap M3: 24 cross rail end holes and 4 brace end holes.
3. Drill 3.4 across each side rail, 8 from the **front** end, through both slots.
4. Cut hex shaft: 72 x 4 and 37 x 2 (from 90s); 156, 155, 170, 170, 360 (from 400s); stubs 35 x 2, 30, 25. Cut a spare set for section 8.
5. Cut the square tube to 301. Deburr every end.
6. Cut chain with the master link counted: 72, 30, 56, 56, 44 links.

Check: each shaft rolls flat on a table and slides into a bearing.

### B. Inserts (149) and bearings

| Parts | Inserts each |
|---|---|
| Side plate right / left | 17 / 20 (both faces; left has 4 servo, 1 colour sensor seat) |
| Channel halves; lid | 3; 4 |
| Hood halves (2 pins, 2 strap); motor braces (caps) | 4; 2 |
| Head ties | 1 |
| Funnel halves (underside); cheeks right / left; roller covers; right end hub | 3; 2 / 4; 1; 1 |
| Front inner plates (cheek 6, funnel 2, outer plate 4, lap 2, shoe 1) | 15 |
| Rear inner plates left / right (outer plate, hub, cap, roof, head tie; right also switch) | 14 / 16 |
| Camera post; battery tray; sign holders | 4; 1; 4 |

1. Set all inserts flush. Let them cool.
2. Press short bearings: side plates (5 each), stub bracket (1), front inner plates (2 each), rear inner plates (1 each), front outer plates (1 each, the blind motor seat).
3. Press long bearings into all 4 outer plates **from the inner face**, flange inward.

Check: a screw starts by hand in every insert; every bearing sits on its step.

### C. Motors

1. Build six motors **4:1 + 5:1** (4 drive, ramp, intake) and two **3:1** (flywheel). Label each.
2. Remove the set screw from the four drive motors. Bag them.
3. Mark every motor-end shaft **10 mm** from its end.
4. **By hand, check each motor takes its shaft 10 mm** from the end of the round boss (2 flywheel, ramp, intake, 2 front motor shafts, 2 rear axles). If it stops short, stop: something will not line up.
5. Flywheel (35 stubs), ramp (30) and intake (25): shaft fully in, **set screw tight**. Pull the shaft: it must not move.

Check: labels match, the four drive motors have no set screw.

### D. Launcher, on the bench

Details in `cad/cad.md`. To stand it up, use two 225 mm extrusions with the `bench stand` prints from `cad/print/`, or blocks.

1. Join the hood halves with the strap (4 x M3x8). Check: no insert has bulged the ball face.
2. Screw each flywheel motor to its motor plate: 4 x M3x10.
3. Thread the two beam ties and the colour sensor tie through the side plates.
4. Right plate flat: ramp motor inside (4 x M3x10 from outside), tensioner nut, right channel half (3 x M3x8).
5. Rollers, slots counted from the left: roller 1 (155 shaft) discs in 3, 4 (**the two 47 mm ones, `finger-disc-1-*`**); roller 2 (170) in 1, 2, 5, 6; roller 3 (170) in 0, 3, 4, 7; spacers elsewhere; an end spacer each end.
6. Flywheel shaft (156): wheel spacer, wheels with the counterbored face against it, inertia rings, collars. Tighten set screws.
7. Left plate: left channel half (3 x M3x8); colour sensor from outside (1 x M3x8, tie).
8. Servo from outside (4 x M3x8 with 7 mm washers). Power it and centre it in software (`software.md`).
9. Horn on the spline, centre screw, **then** the flag (2 x M3x8), standing straight across the ramp.
10. Stand shafts and hood in the right plate. Close with the left plate.
11. Feet, 3 a side (side screw M3x12). `foot-1-left` is the notched one.
12. 30T gears on the flywheel shaft, 60T on the stubs, motor plates (4 x M3x20 each).
13. Motor braces (4 x M3x10 each, from outside), then caps (2 x M3x12 each).
14. Ramp sprocket; stub bracket (2 x M3x25); roller sprockets and spacer; right collars; left collars with 0.3 mm float.
15. Chain A (72), chain B (30), tensioner shoe (M3x25, 9 mm washer, nut).
16. Hood pins (4 x M3x20), band posts (4 x M3x12), one thin band per pin.
17. Beam sensors (receivers **left**), full-sensor arms (2 x M3x12 each), leads, then the lid (4 x M3x8).

Check: rollers turn together by hand, chain slack under 3 mm; hood pushes out and springs back; flag tips **up the ramp** 95 degrees without touching; flywheel spins free.

### E. Intake, on the bench

1. Slide 3 nuts into the brace's top slot (at X -90, -12, 90 from the middle, left negative).
2. Lip on the two funnel halves: 6 x M3x8 from below. It makes one part.
3. Roller: right end hub on the 360 shaft, square tube into it, left hub.
4. Snap on 20 discs and 4 spacers (`intake-roller-spacer-8, 11, 12, 15`), each turned 90 degrees from the last.
5. Press bearings into the bearing blocks (**short left, long right**), put blocks on the shaft.
6. Right collar; push the right hub against its bearing, set screw M3x6 on a flat; collar against the block.

Check: fingers free, shaft straight, right end has no rattle. Cheeks, motor and chain go on in H.

### F. Drive frame

1. Load rail nuts. Flywheel and middle rails: 2 top, 2 bottom. Rear rail: **4 top**, 2 bottom. Each side rail: 5 inner slot, 2 outer.
2. Battery tray to the flywheel and middle rails (4 x M3x8). The two at the flywheel rail go up through the holes in the tray floor, screw and driver both. Latch (M3x10, must still turn), strap.
3. Drive motors to the inner plates: 4 x M3x10 each, set screws out.
4. Front axle collars into their pockets, set screw down.
5. **On a flat table:** lap front to rear plate (2 x M3x8 a side). The lap is behind the middle rail.
6. Cross rails: **4 x M3x16 per end**.
7. Side rails: they cover the upper end screws. Per side 5 x M3x10 (washers at the 30 and 70 positions from the middle), and at the front hole an M3x25 through the rail with washer and nyloc.
8. Rear rail strip (2 x M3x8), camera post (2 x M3x8).

Check: frame flat on the table without rocking, diagonals equal, every rail screw tight.

### G. Chains, outer plates, head ties

Per side:
1. Put the 15T sprocket on the 37 shaft and push the shaft through the inner bearing into the front motor.
2. Loop the 56-link chain round that sprocket and a second, loose 15T at the axle position: upper run **above** the middle post, lower run below. Close the master link now.
3. Chain shoe (M3x10), low.
4. Front outer plate: 4 x M3x10.
5. Rear: spacer blocks and top spacer, rear outer plate, 5 x M3x25.
6. Head tie to the inner face of the rear inner plate: 2 x M3x8, L key.
7. Raise the shoe (up to 5 mm) until the chain is snug.

Check: motor turns the chain by hand without ticking; loose sprocket hangs near the axle hole.

### H. Join

1. Funnel (with lip) straight down between the front inner plates: 4 x M3x6, heads sunk. It is a zero-gap fit: file the tabs if tight.
2. Launcher straight down, past funnel and head ties. 6 x M3x12 into the nuts (2 in the rear rail). The right middle one sits 5 mm further out than the rest, clear of chain A: slide its nut to match. Use a driver under 180 mm long there (roller 1's shaft is above).
3. One M3x10 down through each side plate tab into its head tie. L key, long arm pointing outward (a band post is above). **Feet tight first, ties last.**
4. Cheeks: 6 x M3x10 a side. Thread locker sparingly, on the thread in the brass only (it can crack some plastics).
5. Brace between them: 4 x M3x10.
6. Intake motor to the left cheek, low in the slots: 4 x M3x10. Label it.
7. Roller and blocks in from the front: 4 x M3x8. Cover not on yet.
8. 10T sprockets, 44-link chain, motor up to tension, tighten.
9. Chain guard (2 x M3x8).
10. Roller cover, last: right piece 2 x M3x8 into brace nuts, left 1; one M3x10 through each cheek.

Check: all rollers free by hand; fingers touch nothing hard; launcher does not rock.

### I. Wheel cartridges (4, plus 4 spares)

1. Hub on the outer end of a 72 shaft, **end flush** with the hub face.
2. Pinch screws tight with thread locker.
3. Long printed spacer (`axle-spacer-wheel`), then wheel, 4 x M4x18 from the inner side with thread locker.
4. Wheel hands: **top rollers form an X seen from above** (front left and rear right are file `3606-0000`; front right and rear left `3606-0100`).
5. At each corner put the short bore spacer in the outer plate's recess from the inner side. Hold the collar (rear) or let the chain hold the sprocket (front), and slide the cartridge in.
6. Tighten the collar from below (1.5 key).

Check: each wheel spins free, no more than a little end play, shaft end flush.

### J. Hubs, switch, camera, signs

1. Control Hub flat on the right rear plate, **USB up**; Expansion Hub on the left, **servo ports up**; motor and XT30 end rearward. 4 x M3x16 each.
2. Snap the switch into its box, leads through the plate window, box to the right rear plate (2 x M3x10).
3. Wire (section 5).
4. Bay roofs: peg in, 1 x M3x10 from outside. Hub end caps: 2 x M3x8.
5. Camera in its cradle with 2 ties; cradle on the post (4 x M3x8), pitched 48 degrees up.
6. Signs: build holder, legs and panel on the bench (8 x M3x8 a robot). Fit each sign 85 mm forward, slide back, 1 x M3x8 per leg. **The rear leg screw sits right at the tyre's rim:** turn the wheel to a roller gap and use the ball-end driver from just above. If it will not go, pull that cartridge, tighten, refit.

## 5. Wiring (switch off, battery out)

| From | To | Path | Cable |
|---|---|---|---|
| Battery | Switch | lead looped to the left notch, **joint tied outside the plate there**, under the middle rail | 2 x 30 cm XT30 |
| Switch | Control Hub XT30 | on the right plate | switch's lead |
| Control Hub XT30 (second) | Expansion Hub XT30 | forward to the plate holes, across under the launcher | 2 x 50 cm |
| Hubs RS485 | | same holes, along the rear rail | 1 m |
| Drive FL, FR, RL, RR | **Control** motor + encoder 0 to 3 | motor end to the **right** plate hole, back along the hub | 50 cm |
| Flywheel left / right | **Expansion** motor + encoder 0 / 1 | right one crosses to the left | 50 cm / 2 x 50 joined |
| Ramp / intake | Expansion 2 / 3 | left side plate hexagon / down left cheek | 50 cm / 2 x 50 joined |
| Gate servo | Expansion servo 0 | over or through the left rear plate | own lead |
| Colour sensor | Expansion I2C 1 | through the plate hole | 50 cm 4-pin |
| Gate beam / full beam | Expansion digital 0-1 / 2-3 | see below | spliced 4-pin |
| Camera | Control Hub USB-A | coil the spare | own lead |

- Each emitter takes power from **its own receiver's port** (R607/R608). The receiver's signal goes on one channel of that port: write down which.
- Gate emitter lead: through the 5 mm hole in the right plate, out of the big hexagon in the left.
- **Not designed:** the paths of the right full-sensor emitter lead and the right flywheel cables. Suggest the emitter lead back along the arm and across the middle rail, and the flywheel cables with the XT30 pair.
- Tie every 100 mm. Nothing inside the intake's finger circle, within 10 mm of a chain, behind the hood (middle, top rear), across the battery notch or ramp motor hole, or behind the rear wheels.
- Splices insulated; added 12 V leads red and black.

## 6. First power-up (battery in, **wheels off the ground** on blocks)

One person holds Stop and says "going". One motor at a time, low power, 2 s. Directions are in `software.md`; fix wrong ones in code, not wires.

| Test | Look for |
|---|---|
| Each drive motor | tops of wheels go to the front; right encoder counts; chain quiet |
| Intake | underside of fingers moves into the robot; guard quiet |
| Ramp | finger undersides move up the ramp; no chain skip |
| Gate | finds closed and open in small steps, no buzz |
| Flywheel motors, **one at a time at very low power**, then both | tops of wheels go to the front, the two help each other |
| Sensors | each beam reads both states; colour reads red, blue, yellow |

**Flywheel spin-up.** Motor braces, caps and head ties fitted, feet tight, no balls. **Nobody in line with the wheels or the hood** (in front of, above or behind them); nobody touches the robot. Film from the side. Sweep slowly from 0 up in steps of 100 rpm and note where it buzzes or shakes. If clear, run at **2100 to 2700 rpm**. **Do not hold 2800 to 3250** (computed resonances near 2980 and 3030; one near 1900, so pass it briskly). Stop at any blur, rattle or smell; check inertia rings for cracks; balance with tape.

**Size check:** 18 in gauge, gate closed, **cables and ties included.** Only about 7 mm spare in length. Trim tie tails.

Then 100 balls through, and recheck screws and chains.

## 7. Pit card (print this page)

### Between matches (10 checks)

1. Charged battery in, strap across the latch, give it a tug.
2. Right colour sign panels and number.
3. Shaft ends flush with the hubs; tug each wheel.
4. Chains on, slack under 3 mm (two drive, intake, launcher).
5. Turn wheels, rollers and flywheel by hand: nothing rubs or clicks.
6. Fingers and discs whole; no ball left anywhere on or in the robot.
7. Plugs home, nothing loose or near a chain; push each sign and watch for power loss.
8. Flywheel motor braces, caps and head ties tight.
9. Camera not knocked (hub shows the tags).
10. 4 POLLEN pre-load, gate closed, right AUTO selected, gamepads on.

Before each event: wheels off, check cheek, outer plate and motor screws.

### When it breaks: swap now, repair later

Times are a reviewer's estimates, untimed. **"No" = do not start it between matches.**

| Failure | Quickest way back | Min | Fits? |
|---|---|---|---|
| Dead or low battery | strap, latch, slide out left, unplug at the notch | 1 to 2 | yes |
| Blown fuse | change battery, then find the cause | 1 to 2 | yes |
| Wheel, axle or hub (`cad.md` says 4 to 6) | collar screw from below (**catch collar**), pull cartridge, put in a spare (move the wheel, 4 x M4, or use a spare wheel of that hand) | 3 to 10 | usually |
| Intake roller, finger shaft | guard, master link, 4 block screws, pull forward; spare roller in (cover stays) | 4 to 6 | usually |
| One finger disc | pry off, snap on | 2 | yes |
| Rear drive motor | cartridge, 4 screws through outer plate, unplug, 16 mm inward, down | 8 to 10 | **no** |
| Front drive motor | cartridge, chain, outer plate, sprocket, 4 screws. **Play on three wheels, fix later** | 12 to 18 | **no** |
| One flywheel motor | **play on the other** (driver's flywheel encoder switch) | 0 | yes |
| Flywheel motor, repair | caps, braces, motor plate off, spare unit on | not timed; likely 10 or more | **no** |
| Flywheel shaft or wheel | caps, braces, plates, 30T gears, 2 collars, shaft out right | 15 to 20 | **no** |
| Ramp motor | left sign, chain A, sprocket, stub bracket, motor out left | **not timed: practise it** | assume no |
| Intake motor | left cover, guard, 4 screws, chain off sprocket | not timed | practise it |
| Hubs | sign off (2 screws, 85 forward), 4 screws, straight out | 4 to 6 | usually |
| A sensor or the camera | driver override / wall shot; fix later | 0 | yes |
| Lid off (ball stuck under it) | both cover pieces, 4 screws | not timed | try it |

## 8. Spare units to build

| Unit | Contents |
|---|---|
| 4 wheel cartridges | 72 shaft, spare Sonic Hub pinched, long spacer. All four alike |
| 2 spare wheels of each hand | the second mecanum set |
| 1 intake roller | shaft, tube, end hubs, 20 discs, 4 spacers, both blocks with bearings, collar, set screw, 10T sprocket |
| 1 drive / intake / ramp motor (all six are one build: 4:1 + 5:1) | **set screw out**, kept bare, with a 25 and a 30 stub and the set screw bagged |
| 1 flywheel motor | 3:1, 35 stub, set screw tight, on a spare motor plate with a 60T |
| 3rd spare motor | second drive spare |

Also print: front and rear outer plate of each side, a front inner plate of each side, 2 motor shafts (37), 10 finger discs of each kind, 4 roller spacers, 2 end hubs, 2 bearing blocks, lip, chain guard, both roller cover pieces, a sign leg of each, camera post, battery latch, chain shoe, hub cap.
