# Electronics module (stage 5, R3): cad.md

**What it is.** The power and control module: the Control Hub (REV-31-1595) on the deck, the battery (REV-31-1302) in a printed tray with a lid, the main switch (REV-31-1387) in a printed rear panel, a sign post with the top sign, and a rear sign. Printed: tray, lid, rear panel, sign post, two signs (6 parts, 371 g PETG, about 10.5 h, slicer rough). Bought: hub, battery, switch, 18 M3 heat-set inserts (4.0 long), 22 M3 screws (4 x M3 x 35 hub, 14 x M3 x 8, 4 x M3 x 10). Units are robot mm, Z = 0 on the tiles.

**Extent (module only).** X -171.5 to 150.0, Y -217.0 to -27.6, Z 77.5 (post screw heads under the deck) to 326.5 (top-sign screw heads). Nothing of this module lies behind Y -217.

**Check.** `python3 scripts/cad.py .../robot/electronics` (full run, 25 s): 326 parts, 38 poses, **10 problems**, all of them the drive's duplicates listed below. With those drive lines removed (checked in a scratch run that drops them), the module gives **0 problems**. The 38 poses are `idle` (intake at its start) and `at <pose>` for each of the intake's 37 poses. The drive's real parts come in through `neighbours()` at rest. The only overlaps kept are press rings and the hub screws' passage through the drive's insert, both in OK.

## Who draws what (agreed split)

- **Electronics draws:** the hub's four M3 x 35 screws, the sign post's two base inserts and their two M3 x 10 screws from under the deck, the tray tab, rear foot and lid inserts and screws, the rear sign's and top sign's inserts and screws. Also every printed part.
- **Drive draws:** the deck halves and every deck insert, including the four hub inserts (interfaces: insert side deck).
- **Length agreed:** hub screws are **M3 x 35**, not the drive's M3 x 30. The M3 x 30 tip stops at Z 84.6, inside the insert's top 0.5 mm, which holds almost nothing. The M3 x 35 tip reaches Z 79.6, 4 mm into the insert (81.1 to 85.1) and 1.5 mm below it, in the clearance I cut under the insert.

## Mismatches the drive owner has to fix (`drive/cad/model.py`)

1. Remove the four `M3 x 30 screw hub` lines (around line 454). Electronics draws the hub screws.
2. Remove the `insert M3 in sign post base` lines (around line 151). Electronics draws the post base inserts.
3. Remove the `M3 x 8 screw sign post` lines (around line 456). Electronics draws the post screws, M3 x 10, from under the deck.
4. The hub inserts (`insert M3 in deck front/rear hub`) are drawn solid, with no bore. Give them a 3.1 bore like mine, or leave it: my OK entry already passes the screw through it.

Nothing else of the drive's collides with this module. Checked: rails, cross-members, rear bar (Y -186 to -170, under the deck, clear of the post bolt heads at Y -190.5), the deck splice bar (X -20 to 10, far from every screw), and the front deck split at Y -40 (the nearest screw, the tab insert at Y -34.7, is 2.9 mm clear of it).

## Cuts for the drive's deck

`CUTS` aim each hole at the half that holds it: `drive: deck front` for Y above -40, `drive: deck rear` below. They are: a 3.4 clearance under each hub insert (Z 79 to 81.1, for the M3 x 35 tip), 4 insert pockets for the tray tabs (two front, two rear), and 2 for the rear foot. The post bolt holes at (-93.9, -190.5) and (-83.9, -190.5) are already cleared by the drive (`clear_z`, Z 79 to 86), so no cut is needed for them.

## How it goes together

1. Drive: deck halves, rails, posts, floor. The deck's four hub inserts are in.
2. Electronics inserts: 4 tray tabs and 2 rear foot inserts into the deck pockets; 2 post-base inserts; 4 tray end-wall inserts from the top; 4 rear-panel inserts on the outer face; 2 column-top inserts.
3. Hub: 4 x M3 x 35 down through its holes into the deck inserts.
4. Tray onto the deck: 4 x M3 x 8 through its tabs into the deck inserts. Battery in the tray; lid on the walls, 4 x M3 x 8 into the end-wall inserts.
5. Rear panel: 2 x M3 x 10 up through its foot into the deck inserts. Switch pushed from outside through the 27.5 x 10.6 cut-out until its bezel stops on the panel. Rear sign: 4 x M3 x 8 into the panel inserts.
6. Sign post: 2 x M3 x 10 up from under the deck into the base inserts. Top sign: 2 x M3 x 8 down into the column-top inserts.
7. Wires last (not modelled, see below).

## Fits and ratios (constants at the top of model.py)

- Clearance holes 3.4; M3 head 5.5 dia, bigger than every hole it sits on.
- Insert: 4.2 OD, 4.0 long, in a 4.0 pocket (0.1 mm press fit); bore 3.1 so the M3 shank (3.0) touches the bore and does not overlap.
- Battery 90.5 x 113.5 x 23 in the tray: 0.4 to 0.5 mm side clearance; walls 3.5 (sides), 6 (ends).
- Switch: 27.5 x 10.6 cut-out in the 6 mm panel; body 25.8 x 10.3 inside it. Clips not modelled.
- Hub 0.1 mm from the tray's left wall, lid 0.5 mm from the hub's top corner.
- Screw clear of splits: hub screws at Y -35.1 and -163.1, 2.9 mm and 123 mm from the deck split. Splice bar at X -20 to 10, far from all of them.

## Changes from interfaces.md and the concept

- **Battery moved** to X 55.5 to 146.0, Z 88.1 to 111.1 (interfaces: X 53.7 to 144.7, Z 85.1 to 108.1). The tray floor (3 mm) lifts it, and the walls need the room.
- **Hub top is Z 114.6**, not 111 as the interfaces' assembly note says.
- **Second sign on the rear face** (Y -211 to -208), not the left side as the concept has it: no 165 mm flat fits the 20 mm post, and the left side is the intake's lift lane (X -113 to -90). Top and rear faces are 90 degrees apart (robot-54).
- **Top and side panels** are the lid and the tray walls. The hub is left open: its ports face up.
- **Switch at Y -208** (coach fix: nothing of this module behind Y -217). The rear panel's outer face is at Y -208 (bezel -210 to -208); rocker tip Y -216.5; body to Y -188.6. Z 292 kept.
- **Rear panel** at Y -208 to -202, with its foot at Y -202 to -195 from X -77 to 85, clear of the post base (X -79). Foot screws at Y -198.5. **Top sign** at Y -217 to -141, centred on the bolts at Y -190.5.
- **Post** is 20 x 20 at X -99 to -79, Y -200.5 to -180.5 (interfaces Y -191), with the J4 bolts kept at Y -190.5.

## Sizes and parts to check before printing or buying

- **Switch cut-out:** product page says 27.5 x 10.6; print a test piece (body 25.8 x 10.3).
- **Insert length:** the priced M3 insert (94459A140) is 5.7 mm, too long for the 5.1 mm deck. The 4.0 mm insert from dimensions.csv has no price; it needs a listing.
- **Screws:** M3 x 8 and M3 x 10 are not in prices.csv. The priced M3 x 35 (G5346327) is marked "bench only" in prices.csv: confirm it can go on the robot. M3 x 16 and x 20 are priced but too short for the hub and too long for the rest.
- **Hub and battery** outlines are from dimensions.csv; the hub is a box with its holes through the full height. Ports and bottom details are not drawn.

## What still worries me

- **Wiring is not modelled.** The battery lead leaves the tray's left wall through a notch (X 50 to 56, Y -158 to -150, Z 96 to 103) and must reach the hub's XT30s on its top: about 80 mm and a climb over the hub, on a 150 mm lead. Check on the bench. Tie anchors are not drawn.
- **Battery lead gauge:** the supplied lead is 16 AWG; the team's own leads are 18 AWG (robot-137). COTS-supplied wire is exempt; the coach confirms.
- **Top sign** is cantilevered on two M3 screws: 17 mm behind the post on the -Y side, 39 mm beyond it on the +Y side. Check the wobble before relying on it for the 12 ft read.
- **Sign colour and numerals** are not modelled. The sign must be a solid red or blue rectangle (robot-60): choose the filament for the alliance.
- **M3 x 35 tip** sits 1.5 mm below the insert, in the 3.4 clearance I cut under it (`CUTS`, Z 79 to 81.1). If the drive owner's deck does not take that cut, the tip clashes with the deck.
- **Not run:** the full robot join (`scripts/robot.py`), since launcher and drive are not all final.
