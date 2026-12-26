# hive-tips: intake and lift (stage 4 CAD, round 5)

**What it is.** The path of one POLLEN from the FLOWER opening to the S1 gate, on a bench stand: grip wheel and intake shaft, #25 chain lift with six paddles, transfer ramp, magazine column with side port, S1 blade, nose colour sensor, the side door and its stop. Source: `model.py`.

**Status.** Fast and full runs: `0 problems`. 238 parts, 37 poses, 56 printed parts, 2021 g, 68 h (rough). **Not finished:** the ball does not reliably land on the ramp (open item 1).

**How it goes together.**
1. Bench: board (stand-in), base plates on posts. Base B relieved under the bottom paddle's swing.
2. Intake: Core Hex with two flanged bushes (REV-41-1326) in 9.3 mm seats; motor flanges clamp both motor faces; grip wheel and sprocket between collars.
3. Lift bottom: tall inboard block (bush, four M3 with feet) and outboard standoff block (bush). Chain 2 from the intake sprocket.
4. Lift top: inboard block (bush, collar, and a tie screwed to the left floor rail) and outboard block (two bushes; the outboard one sits in a recess in the +Y plate).
5. Paddles: each is screwed (two M3 x 12, nut behind) to a #25 attachment link whose foot sits on the chain's outer face.
6. Side plates, magazine, bracket to the -Y plate, S1 servo on a shelf bar with bosses, horn, crank, pin in the blade slot, door on knuckles held by rail tabs and a floor bridge.

**Key sizes.** Chain 8.6 mm wide, plates 5.8 mm (measured.md). Bush: barrel 9.0 x 3.0 mm, flange 13.0 x 2.0, seat 9.3 mm. Collar bore 6 mm round, grub screw onto the hex. Insert: AndyMark 4.2 OD x 4.0 long, 4.0 mm hole (search result, not checked on the page). Attachment-link tabs: 3.8 holes, 16 mm apart, 3.0 mm tab (assumed).

**Review answers.**

*Round 5 (the coordinator's list)*
1. Bushes: fixed. Flanged bushes, barrel 9.0 in a 9.3 seat, flange against the block face; a collar (new on the intake, lift-bottom and lift-top inboard sides) or the +Y plate recess holds the flange.
2. Chain: fixed. 8.6 wide, 5.8 plates; strands, wrap rings and the ball's contact face moved to match.
3. Paddles: fixed. Each paddle is screwed to an attachment link (flight group moves together; sweep checked at 0.5 in).
4. Insert: fixed. Chose the 4.2 x 4.0 insert; holes 4.0 mm; the insert is drawn at hole size.
5. Ball on the ramp: **open.** The ball leaves the lift top at lane y 4.0; the ramp's high edge is at y 3.58, and it sits inside the paddle band (y 3.55 to 4.45) near the top sprocket, so it cannot be widened without hitting paddles. Not re-laid in this pass.
6. Top inboard block: fixed. The block is held by a tie that touches the left floor rail's end, with two M3 x 20 tapped into it.

*Earlier review (rounds 1 to 4): structures, assembly, mechanism*
- Top block screws: six M3 from the +Y plate into inserts (five now, one dropped for the bush recess); top inboard bearing added. Load not re-run.
- Top shaft cantilever, intake pinch, lift-bottom SF 0.44: partly; bearings at both ends; the 1 N m current cap is software, not coded, so SF is still open.
- Inboard tall block pull-out: four M3 with feet.
- Servo shelf screwed to the -Y plate; servo ears on bosses; magazine bracket screwed; standoff screws offset in x and z.
- Screw lengths computed from stacks; no screws from under the board; shafts reach their outboard bushes.
- Crank arm vs blade: clear over the gate's travel (hub 1.1 in outboard).
- Chassis clash: deck and side rail L moved to x 1.2 (see below); flights swept clear.
- Wrap flight: paddle on a link, no inward nut.
- Wiring, battery, switch: not modelled.

**Positions that moved (the rest of the robot must follow).**
- Chassis deck plate and side rail L end at x 1.2 (layout had 3.0).
- Servo hub at layout (8.0, -3.6): 1.1 in outboard of round 3.
- Lift shaft ends: intake and lift-bottom to y 7.39; lift top from y 2.5 to 7.62.
- Collars at y 7.24 (shaft ends) and the new inboard bush collars at y 2.16, 0.66 and 2.76.
- Top outboard block inner face at y 4.69; top inboard and outboard blocks widened to x T0-1.1 to T0+0.5 so the bush axis is inside them.
- +Y plate upper has a 13.3 mm recess at the top bush (y 7.60 to 7.68).
- Paddles: 1.8 in tall, bottom at 0.8 in from the chain axis line; return paddles now reach 2.6.

**Still open (plain).**
1. The ball does not reliably land on the ramp (review 5). The ramp needs re-laying, and the drop test is not done.
2. Top inboard block with its ramp has 299 mm2 of flat underside in the air (the tilted ramp); split the ramp off with a screw joint.
3. Bush bores are drawn as 5.77 mm round, coincident with the 5.77 round shafts; the real shaft and bore are hex (5.0 across flats).
4. Tapped screws are drawn in clearance holes; the printed pilot holes are not drawn.
5. The attachment link's tab thickness is assumed; the link's real shape and price are not known (andymark not on the allowlist).
6. Fifth ball, current caps (1 N m, software), wiring, battery and switch: not modelled.
7. Bench posts and base plates have no fasteners (bench only).
8. Tool reach not checked systematically.

**Sizes to measure before printing.** Chain roller and plate sizes on the kit chain. POLLEN diameter and mass (one ball). Insert hole for the bought insert. Attachment-link tab thickness and hole position. Bush bore (hex).

**Buy.** Count from the model's BOM (`report.json`). Includes: M3 x 12 for the paddles (kit); M3 x 16 and M3 x 20 (tie and floor bridge); M3 x 35 (board feet, bench only); heat-set M3 inserts (AndyMark, 4.0 hole); six attachment links (am-chain-attachment-link-25); seven REV-41-1326 bushes; REV-41-1327 collars.

**Bench stand.** Base plates and posts: 13 printed parts, about 12% of the print.

Script, full run, last lines: `238 parts, 37 poses {'printed_parts': 56, 'grams': 2021, 'hours': 68.0}`; `supports: top inboard block with transfer ramp has 299 mm2 of flat underside in the air`; `0 problems`.
