# tip-nonstop: joining

Robot as drawn: 652 parts, 17 poses, 0 overlaps (`scripts/robot.py`), 17.48 x 17.72 x 14.97 in. Below: parts moved in steps in CAD, every screw probed along its axis. mm; X right, Y forward, Z up. **A** assumed.

## Cannot be built as written

| Problem | Owner | Change |
|---|---|---|
| **Funnel goes in too late** (step 6, after the launcher). Lip joins the halves into one 298 wide part: lowered, it hits the side plates, roller 3 and its discs (up to 2.2 cm3); from the front, its tabs (\|X\| 146..149) hit the front axle collars (from 148) | drive, intake (order) | Lip on halves, funnel to the front inner plates (4 x M3x6) **before the launcher**. Unit drops in and the launcher then lowers past it: 0 hits both ways |
| **Nuts have no way in**: rail ends close against the plates at step 3; a 5.5 nut will not enter the 3.5 mouth. Tray nuts are fetched at step 4 | drive (order) | Before step 3 load 10: flywheel and middle rails 2 on top (launcher feet, X +/-73) and 2 underneath (tray, X -112, -35) each; rear rail 2 on top (camera post, X +/-16) |
| **RS485 50 cm does not reach**: ports at Y -88, \|X\| 190, Z 184 right, 129 left. About 700 by the rear rail, 530 by the flywheel rail | drive (buy) | 1 m cable, along the rear rail |

## Launcher

| Problem | Owner | Change |
|---|---|---|
| **Ramp motor cannot come out**: left middle foot overlaps its way out by 4 (Y -17.8..-13.8, Z 113..123) | launcher | Cut from `foot 1 left`: \|X\| 62..86, Y below -13.4, Z 106..124. Side screw keeps 4.7 of wall, down screw (head top 102) untouched. Until then: take that foot off (2 x M3x12) |

## Intake

Nothing to redraw. A cheek change needs that front wheel off (it covers the screws at Y 150 and 190).

## Drive

| Problem | Owner | Change |
|---|---|---|
| **Rear axle cannot be pulled**: the motor's set screw is inside the boss pocket (\|X\| 150.7), no access. A bent axle costs a motor removal | drive (order) | **Leave the set screws out of all four drive motors.** Rear: collar and socket floor (144.8, shaft end 145) hold the axle both ways. Front motor shaft: held by the blind outer bearing |
| **Signs cannot go straight on or off**: the leg's foot (Z 92) passes 4 below the rear wheel's top (96) | drive (order) | 2 leg screws, slide the sign **85 forward**, then out; fit in reverse. 0 hits |
| **Plugs at the hubs**: 20.5 between hub face (\|X\| 190.5) and sign back (211); XT30 (Y -200..-207) and motor ports are behind the sign. A 16 AWG XT30 with its bend may want 25 to 30 (**A**) | drive | Measure a plug. Legs 4.5 longer, sign \|X\| 215.5..222: 25 of room, width unchanged (level with the wheels). Not enough: angled leads |
| Front motor: "6 inward" catches its shaft | drive (text) | 16 inward, then down. Shaft stays in the plate. Rear: the same |
| Battery's XT30 joint ends up under the middle of the robot | drive (cables) | Loop the 150 lead back to the left notch; 2 x 30 cm extensions from there to the switch (path about 410). Unplug at the side |
| Front motor lead is about 520 if run square along the structure, 380 direct; cable is 500 | drive (cables) | Run it diagonally from the motor to the plate hole |
| M3 will not reliably self-tap the 2.5 end holes (12 cross rail, 4 brace) | drive, intake | Tap them M3 before assembly |

## Whole robot

| Problem | Owner | Change |
|---|---|---|
| Nothing exceeds owned stock, but there is **one battery** | owner | Buy a second, or there is no swap between matches |
| Not in `bom.csv`: motor, encoder, XT30, RS485 cables, joiners, 4 more #25 master links, spare 20 A fuses. Beam sensors are priced as 4 pairs for 2 (11.90 over) | drive | Add to the shopping list |
| `TEAM_NUMBER` is 00000 | owner | Set before printing sign panels |
| Mass 11.16 kg is high by about 0.6: brace, gears and others weighed as solid steel | scripts | Give them masses |

## Checked and right

- Screws: each lines up with its insert, nut, motor or hole; heads cover their holes; no motor screw goes past 5.3 of 7; no tip bottoms (hood pins and strap screws end flush with their inserts). Each has a straight or L-key path at its step. Foot screw under the ramp chain: 27 above its head. Camera post heads are drawn 1 high (harmless).
- Order: launcher lowers between cheek positions and lifts out between the bay roofs (only the intake's soft discs 4 and 20 are brushed by the full sensors). Cheeks go on from the side before the front wheels.
- Repairs: battery (latch turned) slides out left; roller and blocks pull forward (fingers bend past the brace); front motor, rear motor, both axles, wheel and hub come out; flywheel shaft draws out right and its wheels lift; **hubs lift straight up with the signs on** (4 screws). Ramp motor: after the row above, and the left sign.
- Collar set screws: turn the wheel until they face down.
- Ports face the hubs' real sides; USB on the Control Hub is on top, clear of the roof. Other cable lengths reach.
- Stock used / owned: HD Hex 8/11, servo 1/11, grip wheels 2/4, short bearings 20/24, long 5/24, collars 13/40, 10T 7/8, 15T 4/4 (**no spare**), 30T 2/4, 60T 2/8, 420 extrusions 6/16, 400 shafts 3/4 (4th is the spare roller's), 90 shafts 4/12, 75 shafts 2/8, chain 258/480 links, hubs 1/1.
- No two parts drawn twice; the launcher's own cross rails, stands and keep-outs are dropped. Everything in `concept.json` is drawn or listed above (the fuse is in the battery's lead). A 67 ball dropped beside the launcher cannot fall below Z 190.
