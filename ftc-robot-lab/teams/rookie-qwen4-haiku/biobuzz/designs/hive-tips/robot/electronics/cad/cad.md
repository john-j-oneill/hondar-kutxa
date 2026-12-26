# Electronics module (stage 5, R3): cad.md

**What it is.** The power and control module: the Control Hub (REV-31-1595) on the deck, the battery (REV-31-1302) in a printed tray with a lid, the main switch (REV-31-1387) in a printed rear panel, a sign post with the top sign, and a rear sign. Printed: tray, lid, rear panel, sign post, two signs (6 parts, 371 g PETG, about 10.5 h, slicer rough). Bought: hub, battery, switch, 22 M3 heat-set inserts (4.0 mm long), 22 M3 screws (4 x M3 x 35, 14 x M3 x 8, 4 x M3 x 10). Units are robot mm, Z = 0 on the tiles.

**Extent (module only).** X -171.5 to 150.0, Y -217.0 to -27.6, Z 77.5 (post screw heads under the deck) to 326.5 (top-sign screw heads); nothing of this module lies behind Y -217.

**Check.** `python3 scripts/cad.py .../robot/electronics`: 116 parts, 38 poses, **0 problems**, 19 s. The 38 poses are `idle` (intake at its start) and `at <pose>` for each of the intake's 37 poses, so the intake is checked in every pose, not only at rest. Overlaps found are only the 12 insert press rings (5.15 mm3 each, 0.1 mm interference, all in OK). Pictures: corner, back and cut views at idle, and at `full_max` and `door_open` of the intake.

## How it goes together

1. Drive: deck, rails, posts and floor (drive module). Its deck needs the holes in `CUTS` (below).
2. Press the inserts: 4 into the deck for the hub, 4 for the tray tabs, 2 for the rear-panel foot; 2 into the post base; 4 into the tray end walls from the top; 4 into the rear panel's outer face; 2 into the column top.
3. Hub: 4 x M3 x 35 down through its holes into the deck inserts (head on the hub top).
4. Tray onto the deck: 4 x M3 x 8 through its tabs (outside the battery) into the deck inserts. Battery in the tray; lid on the end and side walls, 4 x M3 x 8 into the end-wall inserts.
5. Rear panel: 2 x M3 x 10 up through its foot into the deck inserts. Switch pushed from outside through the 27.5 x 10.6 cut-out until its bezel stops on the panel's outer face. Rear sign: 4 x M3 x 8 through its holes into the panel inserts.
6. Sign post: 2 x M3 x 10 up from under the deck (heads under the deck, Z 77.5 to 80.0) into the base inserts. Top sign: 2 x M3 x 8 down into the column-top inserts.
7. Wires last (not modelled, see below).

## Fits and ratios (constants at the top of model.py)

- Clearance holes 3.4 (`M3_THROUGH`); M3 head 5.5 dia, so it is bigger than every hole it sits on.
- Insert: 4.2 OD, 4.0 long, in a 4.0 pocket (0.1 mm press fit); bore 3.1 so the M3 shank (3.0) touches the bore and does not overlap.
- Battery 90.5 x 113.5 x 23 in the tray: 0.4 to 0.5 mm side clearance, walls 3.5 (sides) and 6 (ends).
- Switch: 27.5 x 10.6 cut-out in the 6 mm panel; body 25.8 x 10.3 inside it. The clips are not modelled.
- Hub 0.1 mm from the tray's left wall, lid 0.5 mm from the hub's top corner (X 52 against 51.5).
- No gears, belts, shafts or bearings in this module.

## Changes from interfaces.md and the concept

- **Battery moved** to X 55.5 to 146.0, Z 88.1 to 111.1 (interfaces: X 53.7 to 144.7, Z 85.1 to 108.1). The tray floor (3 mm) lifts it, and the walls need the room. Hub clearance kept.
- **Hub top is Z 114.6**, not 111 as the interfaces' assembly note says (box 29.5 tall on the deck at 85.1). The magazine bottom (Z 157) still clears it.
- **Second sign on the rear face** (Y -211 to -208), not the left side as the concept has it. A 165 mm flat cannot stand on the 20 mm post, and the left side is the intake's lift lane (X -113 to -90). Top and rear faces are 90 degrees apart, as the rules require (robot-54).
- **Top and side panels** are the lid and the tray walls. The hub is left open: its ports face up.
- **Switch at Y -208** (coach fix: nothing of this module behind Y -217). The rear panel's outer face is at Y -208 (bezel -210 to -208), the rocker reaches Y -216.5 and the body goes to Y -188.6. Height Z 292 kept, so it is still reached from behind and seen at the top of the panel.
- **Post** is 20 x 20 at X -99 to -79, Y -200.5 to -180.5 (interfaces Y -191), with the J4 bolts kept at Y -190.5.
- **Rear panel** moved forward with the switch: plate Y -208 to -202, Z 85.1 to 306, X -85 to 85, on the deck. Its foot runs Y -202 to -195 from X -77 to 85, clear of the post base (X -79). Foot screws at Y -198.5. Top sign moved to Y -217 to -141, centred on the bolts at Y -190.5 so nothing is behind Y -217.

## Drive stand-ins and cuts for the drive module

The drive module is not written. This module carries its own stand-ins, named as the robot will name them: `drive: deck` (section 2 outline with holes already cut), `drive: side rail right`, `drive: post right` and `drive: floor`, the last three only to tie the deck to the intake's feet for the floating check. They are dropped when the robot is joined. The intake's own placeholders for the deck, rails and drive motors are not used (they are layout stand-ins, not interface numbers). Nothing from the launcher is near (its volume starts at Y 94; this module is at Y below -20).

`CUTS` for `drive: deck` (the drive owner must name its deck so, or the robot join will report "no part of the robot"): 4 insert pockets 4.0 x 4 under the hub (plus 3.4 through holes), 4 pockets under the tray tabs, 2 under the rear-panel foot, and 2 x 3.4 through holes for the post bolts.

## Sizes and parts to check before printing or buying

- **Switch cut-out:** product page says 27.5 x 10.6; print a test piece, the body is 25.8 x 10.3.
- **Insert length:** prices.csv's only M3 insert (94459A140) is 5.7 mm long, too long for the 5.1 mm deck. The model uses 4.0 mm (dimensions.csv row, not priced): a 4.0 mm insert needs a listing.
- **Screws:** M3 x 8 and M3 x 10 are not in prices.csv. The priced M3 x 35 (G5346327) is marked "bench only" in prices.csv, so confirm it can go on the robot, or change the hub screws. M3 x 16 and x 20 are priced but too long for these joints.
- **Hub and battery** outlines are from dimensions.csv; the hub is a box with its holes through the full height, the ports and the bottom details are not drawn.

## What still worries me

- **Wiring is not modelled.** The battery lead leaves the tray's left wall through a notch (X 50 to 56, Y -158 to -150, Z 96 to 103) and must reach the hub's XT30s on its top: about 80 mm and a climb over the hub. Check the 150 mm lead on the bench. Tie anchors are not drawn.
- **Battery lead gauge:** the supplied lead is 16 AWG; the team's own leads are 18 AWG (robot-137). COTS-supplied wire is exempt, so this is for the coach to confirm.
- **Top sign** is cantilevered on two M3 screws, 17 mm behind the post on the -Y side and 39 mm beyond it on the +Y side. Check the wobble before relying on it for the 12 ft read.
- **Sign colour and numerals** are not modelled. The sign must be a solid red or blue rectangle (robot-60): choose the filament for the alliance.
- **M3 x 35 tip** sits 0.4 mm below the deck's underside, in the deck's 3.4 hole.
- **Not run:** the full robot join (`scripts/robot.py`), since the drive and launcher modules are not written. The `CUTS` above will show there until the drive module exists.
