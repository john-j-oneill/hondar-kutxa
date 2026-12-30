# Ring-drive test pieces (the "Print first" tests)

`model.py` makes `print/` (`python3 model.py`); `test-pieces.png` shows the pieces. They match the module in `designs/ring-drive-axis-sensor/cad/`; the flange and ledge are cut from it. PETG, 0.4 nozzle, 0.2 layers. Load each STL as it lies; don't turn or scale it. Dry filament. Strengths behind the numbers are **assumed** (PETG 50 MPa along layers, 30 across), and so are the GT2 groove shape, the hex shaft's strength and the screw preload.

## Print

| File | Walls, infill | Supports | Time, weight (rough) |
|---|---|---|---|
| 1-neck-lever | 4, **100 %** | **Yes**, build plate only, 30 deg. Paint a blocker on the thin groove near the tip. None in the slot or bores | 106 min, 49 g |
| 2-clutch-pulley (hub down) | 4, **100 %** | **Yes**, build plate only (screw notch, relief under the hub) | 12 min, 4 g |
| 3-frame-flange (flange down) | 4, **100 %** | **Yes**, under the foot, build plate only | 57 min, 28 g |
| 4-frame-ledge | 4, **100 %** | none | 22 min, 7 g |
| 5-spacer-1p2, 6-spacer-10 | 4, 100 % | none | 5 min, 2 g |
| 7-vise-pad, **two** | 6, 40 % | none | 66 min, 33 g both |
| 8 and 9 torque jaws | 4, 100 % | none | 25 min, 10 g |

The module's neck and flange columns must later be printed the same way (solid), or these tests say nothing about it.

**Also needed:** 3 x 6003-2RS; 5 mm hex shaft **45 mm** long, ends filed; a 160 mm GT2 6 mm belt; epoxy or retaining compound; 2 heat-set inserts M3 x 5.7; M3 x 12, M3 x 16, two M3 x 20 with two nylocks; a bolted-down bench vise (opens 50 mm); C-clamp; luggage scale; weights to 60 kg; two cords good for 150 kg each; a screwdriver; calipers, ruler, paper strip.

## Safety

Safety glasses. Weights hang **at most 5 cm above the floor**, over nothing you care about. Feet and hands out from under them. Add weight gently, from the side. Printed parts snap without warning.

## Before testing

Check the scale against a known weight. Measure the printed neck across, both ways (drawn 16.9). The bearings must slide on; if they need force, write it down and don't sand below 16.85. Check the belt seats fully in the pulley's teeth.

## Test 1: neck (needs prints 1, 5, 6, 7)

1. Put epoxy (or retaining compound) on the 45 mm shaft, as in the module. Lay it in the lever's slot, push it up into the neck with a screwdriver until its lower end is at the end of the slot, and let it cure fully.
2. From the thin tip, slide on: 6003, thin spacer, 6003, long spacer, 6003.
3. Pads round the **upper two** bearings (the rib goes between them), in the vise, neck level. The third bearing stays free. Tighten firmly.
4. Loop cord through the hole, hole level. Hang 2 kg, measure the eye's height. Add up to **33 kg**, wait 10 s, unload to 2 kg, measure again.
- **Pass:** no crack or white mark, and back within 2 mm. **Do test 2 next.**
5. Afterwards load from 30 kg in 1 kg steps until it breaks. Expected about **34 kg**; 46 kg would meet the 350 N target. A side hit can come from any direction, and the sums put the weakest one at about **31 kg** (308 N, under 1.3 x 250), which this pull does not test.
- **Write down:** passed or not, set in mm, breaking weight, where it broke.
- **If it fails:** the neck does not carry a 250 N kick with 1.3 in hand. Don't build the module as drawn: it needs a harder core shaft or a lower load target (a 6003 allows no thicker neck).

## Test 2: clutch (lever still in the vise, prints 2, 8, 9)

1. Melt an insert into the side hole away from the notch. Set the pulley on the top bearing; put the M3 x 16 in from the notch, through the neck's groove.
2. Push a screwdriver through the lever's eye and rest its end on a box, so the neck can't turn.
3. Jaws round the teeth from two sides, two M3 x 20 and nylocks. **Leave a little rattle:** tight jaws squeeze the pulley and spoil the result.
4. Arm level, scale in its end hole (100 mm from the axis), pull straight down until it slips. Reading in kg is about the torque in N m. Tighten the pinch screw until it slips at **1.73 kg**.
- **Pass:** 20 slips all within **1.43 to 2.01 kg**, and a week later (leave it clamped) still at least 1.43 kg.
- **Write down:** all 20 readings, the week-later one, screw turns, any cracking round the insert.
- **If it fails:** friction on one screw can't be trusted as the snag clutch; the design needs another way to hold and give.
- Don't test with the belt pulled by both ends of its loop: that puts no torque on the pulley.

## Test 3: frame joint (prints 3, 4)

1. Melt an insert into the ledge from its flat top. Screw flange to ledge with M3 x 12, snug (short arm of the key), the small lug in its notch.
2. Clamp the flange's foot on a table, the column's face flush with the table edge, ledge hanging just past the edge.
3. A cord down through each ear hole, each end tied round a short nail so it can't pull through. Both cords to one weight, near the floor.
4. Load to **44 kg** and try a paper strip between flange and ledge. Then load to **57 kg**.
- **Pass:** paper won't go in at 44 kg; no crack and the insert hasn't moved at 57 kg. (The most this screw sees in the module is 429 N = 43.7 kg; 57 kg is 1.3 times that.)
- **Expected:** a gap at about 51 kg (assumed screw preload 500 N). The column is good for at least 62 kg by the module's cautious rule (95 kg if only the stretched side counts), so the insert, whose strength is not known, may give first.
- **Write down:** weight where a gap opens, where anything cracks, whether the insert moved.
- **If it fails:** a gap or a pulled insert means the screw joint is too weak (bolt and nylock, or more screws); a cracked column means a thicker column.
