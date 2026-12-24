# fill-the-garden: blocky layout

13 poses, 81 parts, 0 overlaps or floor faults (`scripts/layout.py`). Start 17.7 L x 15 W x 10.6 H; largest 18.3 L (gate mid-swing). d = inches behind the cheek tips. A clean result does not show the mechanism works.

## Fits, closest first (in)

| Where | Clearance |
|---|---|
| Largest NECTAR (3.75) between back bar and lowered flap | 0.05 |
| Gate flap to each cheek, sideways | 0.10 |
| Pen cheek to the 4th staged POLLEN at setup | 0.10 |
| Rear (left) wheel to the 17.7 start length; to the 18 limit | 0.13; 0.43 |
| 4 oversize POLLEN (2.95) across the 12.0 pen, total | 0.20 |
| Gate arms over the back bar | 0.30 |
| Raised flap behind the cheek tips (bottom 8.6 high) | 0.37 |
| Front omni wheels under the deck | 0.46 |
| Staged ball (2.95) ahead of the body front | 1.50 |
| Robot side to the -X wall at the end of AUTO | 2.50 |

Motors (placeholder 1.75 dia x 4.35) sit 1.05 apart along the robot, 3.0 between ends.

## Doesn't fit

- **Gate swing against a wall:** mid-swing the flap reaches 0.60 past the tips (concept: 0.56). Raising 2 in short leaves 1.4. At setup the tips touch the wall, so the gate must already be up when placed and stay up unpowered before INIT; otherwise raising it hits the wall (if the wall is over about 4.9 high; height not given).
- **Pen against the GARDEN at setup:** the pen reaches X -48.2, 0.8 past the strip's end at -49. The 4 pre-loads can all sit inside the strip or partly in it, up to 0.55 past.

## Parts the concept didn't place (my choice)

- Servo on the right hinge, pivot bolt on the left; hinge posts and servo mount.
- Switch on the deck at the rear edge (there is no rear plate).
- Battery under the hub, both on a tray and shelf, d 8.2 to 13.8.
- 8 bearings: 2 in each of the 4 outer blocks. The front omnis also got a printed inner support each, which is not in the printed list.
- Signs outboard of the side rails and bearing blocks, inside the 15 width.

## Text and sketch

- Cheeks "3.2 high": the sketch draws them 0.25 to 3.2 above the tiles (2.95 tall). Modeled that way.
- The offset rear axles (d 13 and 15.8) are not needed at the placeholder length: two 3-cartridge motors in line would take 10.0 of about 12.2 between the wheels. A common axle would also remove the scrub the concept notes.

## Depends on placeholders or assumptions

Motor size (side-by-side fit and the offset finding), servo ears, switch box, wall height (gate clipping). Rail, block, mount and plate thicknesses are all mine. Not modeled: wires, fuse, screws, driver station, the 0.1 feeler.
