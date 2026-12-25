# known-spots-only whole robot: structures

Hand calculations and a 2D contact model of the hook. No FEM: the answers turn on joint geometry, lever arms and unmeasured strengths. The arm is in `../../cad/reviews/structures.md` and is not repeated.

**Loads.** 10 kg (`figures.json` says 11.0, but guesses aluminium and acetal parts as steel). Hang 50 N a hook. Lift: HD Hex stall 0.105 Nm x 27.4 x 0.8 = 2.3 Nm each, 4.6 Nm on the cross shaft. Drive stall about 1.6 Nm a wheel, so tiles slip first (about 25 N a wheel). Hit at 1 m/s stopping in 10 mm: about 500 N. Fall stopping in 10 mm: a 10 cm drop is about 10 g, **250 N a wheel**. **Assumed, none in the inventory:** motor stall, SUS303 yield 240 to 415 MPa, PETG 50 MPa along layers, M3 in a slot nut 600 N, 6061 yield 276 MPa.

## Findings, worst first

**1. Hang hooks swivel in the cross plate (J8).**
"Lower root bears on the rear face" does not work. The rung load turns each hook so its top goes into the slot and its bottom comes away from the plate. The cross screw is at the top (Z 204), and above the slot's bottom there is no shoulder to bear on the plate. Only the slot corners resist, 3.2 mm apart. In the contact model each hook swivels **about 12 deg** before jamming, both upright and pitched. The rung seat moves 19 mm relative to the robot, the rear lip's **undercut falls from 15 to about 3 deg** (holds to about 93 deg of pitch, not 105), and the jam corners carry roughly 0.5 to 1.4 kN, which will dent the aluminium. At the nominal 85 deg end pitch it still holds. With CG z above about 7.3 in (your range goes to 8.0) only friction, or nothing after a bump, keeps the rung in.
Fix: move each tab and cross screw down to Z 178..188 (slot 177.5..188.5), so the hook above the slot bears on the plate's rear face over Z 189..212. Screw load is then about 200 N. Use M3 at Y -129.5 and check the left one against lift motor B (about 0.5 mm). This changes `CUTS` and the plate DXF. Recheck the hang path either way.

**2. Wheel stubs bend in a small drop.**
Each 75 mm wheel is cantilevered on a 5 mm hex stub, about 27 mm outside the gearbox bearing, with no outer support. The stub yields at 3.1 to 6.2 Nm, **115 to 230 N a wheel**. Standing it sees 25 N (SF 4.6 to 9); a 10 cm drop gives 250 N (**SF 0.5 to 0.9**). A table fall is far past it.
Fix: there is no easy one. Cut spare stubs, and never set the robot down hard. A real fix is an outer bearing on a side plate at about |X| 217 (15 mm of width is free), which roughly halves the bending; it needs its own support from the frame.

**3. Motor plates hang from one row of screws.**
Every plate-to-rail screw is at Z 68.5, 7.5 mm from the rail face's edges; the axle is 30 mm below. A wheel's vertical load F puts about 4F of tension on that row (about 2F on each near screw). A side load S at the tile puts about 9S on it. So a screw or slot lip gives at about **300 N vertical or 130 N sideways** on one wheel. Standing and pushing pass (SF above 4); a side hit on a wheel (500 N) or a fall does not. The 5.4 mm plate itself reaches 50 MPa at about 500 N vertical.
Fix: a printed block at each motor's far end (|X| about 55 to 70), tying the can to the deck (front) or rear cross member (rear). The lever goes from 7.5 to about 105 mm, over 10 times less force.

**4. Lift cross shaft and gears at stall (no top stop).**
Bending from the belt on the overhung pulley (15 mm) plus torsion. Stall shared by both slides: about 220 MPa combined, **SF 1.1 to 1.9**. All of it into one jammed side: about 440 MPa, **SF 0.55 to 0.95**. Gear teeth carry about 140 to 170 N, near their limit (`lift/cad/cad.md`). Hanging needs only 40% of stall, and the shaft then has SF above 2.5.
Fix: cap lift power at 60% and set a software top limit. No part change.

**5. Hooks are the rearmost thing on the robot (33 mm behind the frame).**
Backing into a wall lands on two 3.2 mm plates first. Both together: the cross plate passes (about 160 MPa). One corner, 500 N on one hook: the plate's lower strip reaches about 270 MPa, at yield. A side knock on a hook tip bends it at about 175 N.
Fix: stubs or a bumper reaching past Y -231 at the rear corners, if the start length and hang path allow (not checked); otherwise do not reverse into walls.

## Other cases

| Case | Result |
|---|---|
| Full drive against a wall | Tiles slip first. Stub torsion about 65 MPa, motor face screws low. Passes |
| Front corner hit | Carrier slides (about 100 N), then its 6 mm tongue breaks, as the drive notes say. Print spares |
| Lift by rails, cross members or top beam | J1, J2 about 16 N a screw, across the slot. Passes |
| Lift by the two signs or one stub | About 50 N a post; 140 N a shelf screw. Passes |
| Lift by cross plate, arm or hooks with the latch open | **The motors back-drive and the carriages run up before the robot leaves the floor.** Lift by the frame |
| Push on the raised arm | The robot tips at about 10 to 15 Nm, before J3/J4 are loaded much. The fall itself is not analysed; slides are unrated |
| Latch after the match | About 9 N at 85 deg, 35 N at 70 deg. Passes; creep in the PETG ears not checked |
| J11, M4 x 5 into the carriages | Only 1.8 mm of thread, but about 20 N a screw at hang. Passes |

FEM and these sums do not cover fatigue, creep, loosening screws or a poor print.

- **Weakest part:** wheel stubs, 10 cm drop, SF 0.5 to 0.9. For scoring, the hang hooks (finding 1).
- **How sure:** fairly sure of the hook swivel (geometry; the angle depends on slot clearance, taken as drawn) and of the plate's lever arm. Stub strength depends mostly on the real steel; plate joint strength on the slot nut, which is a guess.
- **Break test:** bolt the two cut hooks into the cross plate, hang it from a 25 mm rod and pull down 100 N about where the CG sits. Predicted: each hook swivels about 12 deg (rung seat moves about 19 mm) and the slot corners are marked.
