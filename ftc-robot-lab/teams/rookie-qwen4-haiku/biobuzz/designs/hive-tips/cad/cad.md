# hive-tips: intake and lift (stage 4 CAD, with the frame and fasteners)

**What it is.** The path of one POLLEN from the FLOWER opening to the S1 gate, on a frame that stands on a bench board: grip wheel and intake shaft, #25 chain lift with flights, transfer ramp, magazine column with side port, S1 blade, nose colour sensor, the side door and its stop. Launcher, drive, deck and electronics are field parts where they meet it. Source: `model.py`. Full run: 188 parts (44 printed), 17 poses, `0 problems`.

**How it goes together, in order.**
1. Bench: board (stand-in), base plates A and B bolted to it with M3 x 25. Base B is relieved under the FLOWER lower ring.
2. Intake: Core Hex on a printed cradle under it, bolted to the motor's output face with two M3 (16 mm circle, REV-41-1300 drawing). Inboard bearing block carries the 5 mm shaft. Grip wheel and sprocket between collars.
3. Lift bottom: inboard block (tall, bolted to base), outboard block with a standoff bolted to the +Y side plate. Chain 2 to the intake sprocket; intake outboard block slotted to the base for tension.
4. Lift top: one block, two bearings 2.0 in apart (y 4.9, 6.9), slotted and bolted to the +Y plate (two M3 with nuts). The sprocket overhangs only 0.35 in past the inner bearing.
5. Side plates: +Y (7.6 in long, 13.75 in tall, two halves joined by a splice bar with two M3; two M3 from its base flange into the board) and -Y (carries the magazine bracket, same joints). Both outboard of the door's swing (door open reaches y 7.55).
6. Magazine: side walls, rear and front walls joined by M3 through the side walls. Bracket from wall R to the -Y plate, two M3 into inserts.
7. S1: servo ear on a post (one M3 into an insert; second ear not supported). Crank (2.55 in) on the horn, with a boss bolted to the horn's 3.2 mm hole. Pin in the blade tab's slot.

**Fasteners and shafts.** 44 M3 screws (x 8, 10, 12, 25), 20 nuts, 7 heat-set inserts (named `insert ...`, each with plastic round it), 9 REV-41-1327 collars. Every shaft, wheel and sprocket is held by collars on both sides or by a bearing block; bearings are press fits (seat = bearing OD). Flights: two M3 along the chain normal through the flight into each carry and return strand (nut behind).

**Chain tension.** Top block: two M3 through slots 0.5 in long along the chain direction. Chain 2: intake outboard block on two M3 through a slot along x (approximate; chain 2 runs at about -154 deg).

**Hand-overs (poses).**
- 1, pickup: grip wheel holds POLLEN from the FLOWER.
- 2, `handover_lift_entry`: wrap flight swings through and touches the POLLEN on the grip top (pushing flight at -21 deg, rest at -35 deg).
- 3, `handover_top` and `top_over`: carry flight 3 pushes POLLEN up the carry run, then goes over the top sprocket with it (flight at 50 deg, POLLEN at 95 deg on the wrap).
- Then `handover_ramp`, `handover_port`, `full`, `open`. Min and max POLLEN checked in the column, the lift and on the ramp.

**Key fits and ratios.** Shaft bore 5.9 mm (assumed) for the 5.77 mm hex; bearing seat = 9.0 mm; door pin bore = pin (5.77); M3 holes 3.6 mm; collar bore = shaft. Grip 3.8 in/s, lift 1.2x (pitch radius 0.6 in against 0.5 in). Crank 2 x 2.55 x sin 45 = 3.6 in of blade travel.

**Changed from the concept, and why.**
- Frame added (base, two side plates, bearing blocks, brackets). The layout had no structure.
- Top shaft: inboard support impossible (column and ramp take that side). Now two outboard bearings 2.0 in apart, not 0.6 in.
- Intake and chain-2 sprockets moved to y 5.75 (they cut into the POLLEN on the grip at y 4.6).
- Knuckles moved from y 4.0 (inside the channel) to the door plane, y 5.9. Pins 1.2 in, cut from 75 mm.
- Servo moved to (5.9, -3.6, 6.1) so the crank drives the blade (the layout horn could not).
- Column stack rests on the blade and the rear wall.
- Port relief at the ceiling and cap corner (the largest POLLEN on the ramp hit them).
- Carry flight 3 is the top hand-over flight; no extra top flight is added to the layout.

**Sizes to measure before printing.** #25 chain width (6.35 mm assumed). REV-41-1326 bore (5.9 mm assumed). Horn bolt holes (from the library STEP). POLLEN diameter per ball (2.65 to 2.95 in assumed; field.md gives 2.8). FLOWER middle ring, lower ring outer diameter (5.0 in assumed), opening depth. Servo ear holes.

**Still open (not fastened in this pass).**
1. Ramp: a small bracket touches the ramp's high corner and the top collar; no fastener drawn.
2. Magazine bracket touches wall R; the bracket is screwed to the -Y plate, not to the wall.
3. Wrap flights (bottom and top): no screws drawn; the chain link at the sprocket is not modelled.
4. Door pins are held by the knuckle bores only; the chassis end-retainer is not drawn.
5. Servo: second ear unsupported.
6. Fifth POLLEN: with four in the column a fifth on the ramp overlaps the top ball (2.2 in against 2.8 in). Count control stays in software.
7. The return flights run below the carry floor and cannot hold POLLEN; the lift holds three on its carry run and the wrap.
8. Shared motor: a stalled chain stops the grip too (driving review, not changed here).

**Bought for this mechanism (`teams/rookie-qwen4-haiku/biobuzz/prices.csv`).** Shafts, bearings, collars, sprockets, chain, grip wheels, hinge pins and the servo and motor are in the starter kit lot (REV-45-3529, $695, not additive). Beyond the kit: M3 fasteners (DFRobot FIT0224, $11.95; its M3 x 8, 10 and 12 cover the screws, not M3 x 25; inserts and M3 x 25 have no price in the file); one REV-31-1557 colour sensor (no price in the file); about 2 kg PETG at $13.99 per kg (2 rolls, $27.98).

**Print.** 44 printed parts, 1759 g, 61 h (PrusaSlicer, rough). Each part's print orientation was searched for flat bed contact and no unsupported underside; all fit the 256 mm bed.

Script, full run, last lines: `188 parts, 17 poses {'printed_parts': 44, 'grams': 1759, 'hours': 61.2}`; close: magazine side wall L (port cut t 9.1-12.1) to S1 blade and side tab, 0.0 mm; close: magazine rear wall to S1 blade and side tab, 0.0 mm; close: magazine front wall (1 of 2) to S1 blade and side tab, 0.25 mm; `0 problems`.
