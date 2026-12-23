# BIOBUZZ field layout

Units are inches unless said otherwise. Fact ids refer to `facts/field.jsonl`.

## Axes

- Origin: field centre, on the top surface of the TILES. Z is up.
- X is to the audience's right, Y is away from the audience (main overhead view, Figures 9-2, 9-17, 10-2). Red ALLIANCE AREA is at -X, blue at +X (field-24).
- "Audience side" means -Y. "Far side" means +Y.
- Field inside walls: X and Y from -72 to +72 (field-03, field-04). 36 TILES of 24 x 24 x 0.59 (field-05 to field-08). TILE seams are at -48, -24, 0, +24, +48.
- Manual TILE names (Figures 9-4, 9-5): seams V..Z are X = -48..+48 and seams 1..5 are Y = -48..+48. Tiles A..F run from -X to +X, tiles 1..6 from -Y to +Y.
- Tolerance: +/- 1 on CAD measurements and on manual dimensions unless noted (field-01, field-02).

The layout repeats under rotation for the FLOWERS, LOADING ZONES and GARDENS. The HIVE start state also matches a 180 degree rotation (red up on the audience side, blue up on the far side).

## Field elements

Positions marked "~" come from a label plus the picture. See the two sections further down.

| Element | Position | Size | Faces | Alliance | Facts |
|---|---|---|---|---|---|
| ALLIANCE AREA, red | outside the -X wall, Y ~ -48.5 to +48.5 | 97 along wall x 54 out | into field (+X) | red | 11-14 |
| ALLIANCE AREA, blue | outside the +X wall, Y ~ -48.5 to +48.5 | 97 x 54 | -X | blue | 11-14 |
| LOADING ZONE, red | against -X wall, X ~ -72 to -61, Y ~ +24.5 to +47.5 | 23 along wall x 11 out | +X | red | 15-18 |
| LOADING ZONE, blue | against +X wall, X ~ +61 to +72, Y ~ -47.5 to -24.5 | 23 x 11 | -X | blue | 15-18 |
| GARDEN, red | audience-left corner, along -Y wall, X ~ -72 to -49, Y ~ -72 to -70 | 23 x 2 | +Y | red | 19-23 |
| GARDEN, blue | far-right corner, along +Y wall, X ~ +49 to +72, Y ~ +70 to +72 | 23 x 2 | -Y | blue | 19-23 |
| FLOWER, far | +Y wall, ~(-24, +69) | see FLOWER below | -Y | none | 51-69 |
| FLOWER, right | +X wall, ~(+69, +24) | same | -X | none | 51-69 |
| FLOWER, audience | -Y wall, ~(+24, -69) | same | +Y | none | 51-69 |
| FLOWER, left | -X wall, ~(-69, -24) | same | +X | none | 51-69 |
| HIVE frame | centred on (0, 0) | X 49.46 (~ -24.7 to +24.7) x Y 38.95 (~ -19.5 to +19.5) | legs in two triangles at +/-X | shared | 25, 27-32 |
| HIVE pivot axis | parallel to X, Y = 0, Z = 43.95 | | | | 29, 32 |
| HIVE, red | centre X = -12.75 | 42.91 long | CELLS face +Y and -Y | red | 26, 34-37, 41 |
| HIVE, blue | centre X = +12.75 | same | same | blue | same |

Zones and AREAS are infinitely tall. Tape is 1 or 2 wide (field-09, field-10), and zones and AREAS include their tape. The GARDEN is two 1 wide strips (field-22, field-23).

### CELL

- A five-sided prism: flat floor, two upright sides, two sloped roof faces meeting at a peak.
- Opening 20 wide x 14 to the peak (field-42, field-43, field-45, field-46). Upright sides reach 7.61 above the floor (field-47).
- Depth along the arm 12.04 (field-35; text says 12, field-44).
- The two CELLS of a HIVE are 18.84 apart, inner end to inner end (field-34; text says 18.8, field-33).
- Each CELL's opening is at its outer end, facing away from the field centre along +/-Y (from Figure 9-10 heights and Figure 9-15 "Front of Cell").
- Inside X range: red -22.75 to -2.75, blue +2.75 to +22.75 (worked out below).

### FLOWER

- Upright tube of four pipes on the wall. Top ring opening diameter 4.0 (field-52, field-59), top face at Z = 21.5 (field-53, field-61).
- Backstop 1.25 above the top ring (field-54, field-62), on the wall side of the opening (Figure 9-12, matched to the square extrusion). Opening centre to backstop: 1.89 straight across (field-67), 1.94 to the angled segments (field-68). Centre to the opposite ring edge: 2.40 (field-66).
- Retrieval Opening at the bottom: 3.55 from TILES to the underside of the middle ring (field-55, field-63), 3.57 deep to the square extrusion (field-56, field-64). Open toward the field.
- Lower ring on the TILES: hole diameter 2.79 (field-58, field-60), 0.43 thick in the figure (field-65), about 0.4 in the text (field-57).
- Scoring volume: between top ring and middle ring (field-69).

### Scoring elements and staging

| Element | Size | Total | Facts |
|---|---|---|---|
| POLLEN (yellow, holed ball) | diameter ~2.8 | 40 | 70, 72 |
| NECTAR red | diameter ~3.6 | 8 | 71, 73 |
| NECTAR blue | diameter ~3.6 | 8 | 71, 74 |

Balls are not perfectly round and vary in size.

Start: 4 POLLEN in each FLOWER (field-75); 4 in each GARDEN, in a line from the corner nearest that ALLIANCE AREA, touching the +/-Y wall (field-76, field-77); 4 with each ROBOT (field-78); 3 NECTAR in each upward CELL (field-79); 5 NECTAR in each ALLIANCE AREA (field-80), drawn in a tray against the outside of the wall near Y = 0.

### AprilTags

- 36h11 family, 3.25 square, four to a cluster, one cluster per CELL (field-81 to field-83).
- On the underside of the CELL floor, facing down, bottom edge toward field centre (field-84). The plane is tilted 30 degrees with the CELL.

| CELL | IDs | Left to right in the overhead view | Facts |
|---|---|---|---|
| Red, far (+Y) | 30-33 | 33 32 31 30 | 85, 89 |
| Red, audience (-Y) | 34-37 | 34 35 36 37 | 86, 90 |
| Blue, audience (-Y) | 38-41 | 38 39 40 41 | 87, 91 |
| Blue, far (+Y) | 42-45 | 45 44 43 42 | 88, 92 |

Within a cluster: tag centres at +/-2.75 and +/-6.5 from the cluster centre (field-94, field-95). Two 0.5 Reference Holes at +/-7.0 sideways and 2.75 toward the field centre from the tag centreline (field-96 to field-98). The hole line is 9.938 from the front (outer end) of the CELL (field-99).

## What moves

Each HIVE rocks on its own pivot, independently of the other. It has two stable states (field-48), each with one CELL up and one down, arm tilted 30 degrees (field-37). It stays put until enough POLLEN or NECTAR are launched into the up CELL (field-49). A TIP counts when it reaches the other state and the previously free damper touches the frame (field-50).

| State | Up CELL (opening) | Down CELL (opening) |
|---|---|---|
| Lower edge of opening, Z | 53.5 (field-39) | 30.6, lowest point of HIVE (field-38) |
| Upper edge of opening, Z | 65.6 (field-40) | ~42.7 (worked out) |
| Lower edge, distance from Y = 0 | ~19 | ~16.5 |
| Upper edge, distance from Y = 0 | ~12 | ~23.5 |
| Opening leans | faces outward and 30 degrees up | faces outward and 30 degrees down |

| HIVE | Start: up CELL | Start: down CELL |
|---|---|---|
| Red | audience (-Y), tags 34-37 | far (+Y), tags 30-33 |
| Blue | far (+Y), tags 42-45 | audience (-Y), tags 38-41 |

Check from the manual: at the start, the CELL that "points at" a FLOWER is the down one (Section 10.3.1).

Nothing else on the field is drawn as moving. Balls stack in the FLOWERS and can be taken from the bottom.

## Worked out

- HIVE centres: 25.5 / 2 = +/-12.75 in X (field-41).
- CELL inside X range: 12.75 - 20/2 = 2.75 and 12.75 + 20/2 = 22.75. Inside gap between red and blue CELLS = 5.5.
- CELL centre to centre along the arm: 18.84 + 12.04 = 30.88. Outer end from the middle of the HIVE: 42.91 / 2 = 21.46 along the arm.
- Opening height span: 14 x cos 30 = 12.12. This agrees with 65.6 - 53.5 = 12.1.
- Opening lean in Y: 14 x sin 30 = 7.0.
- Down CELL upper edge: 30.6 + 12.12 = 42.7.
- Tag cluster centre from the CELL front: 9.938 - 2.75 = 7.19.
- Tag cluster centre height, rough (ignores floor thickness and lip): up CELL 53.5 - 7.19 x sin 30 = 49.9; down CELL 30.6 + 7.19 x sin 30 = 34.2.
- Tag spacing: outer centres 2 x 6.5 = 13.0 apart; gap between inner tags 5.5 - 3.25 = 2.25; between outer and inner tag 3.75 - 3.25 = 0.5.
- LOADING ZONE X edge: 72 - 11 = 61. GARDEN: 72 - 23 = 49, 72 - 2 = 70.
- Consistency check: the same outer floor edge swinging from +30 to -30 degrees would drop 42.91 x sin 30 = 21.46, but the labels give 53.5 - 30.6 = 22.9. The 1.4 difference is within two +/-1 tolerances; the two labels may also be taken to slightly different points.

## Read off the picture

All approximate, judged to about +/-1 to 2.

- FLOWER centres: scaled from Figure 9-17 (inner walls = 144). Each sits on a TILE seam, about 3 inside its wall.
- LOADING ZONE and GARDEN corners: Figures 9-2 and 9-3 put them between a wall and a seam. The 23 length is taken as centred between seams for the LOADING ZONE.
- ALLIANCE AREA Y range: centred on Y = 0 (Figure 9-6). Depth starts at the perimeter wall, so the outer edge is about 126 from X = 0 plus wall thickness.
- HIVE pivot axis direction and HIVE colour sides: Figures 9-8, 9-10, 9-17.
- Distances of CELL opening edges from Y = 0: scaled from the side view in Figure 9-10 (about 9 pixels per inch at 200 dpi), and cross-checked against the overhead outline in Figure 9-17.
- Which way FLOWER backstops and Retrieval Openings face: Figures 9-12 and CAD Reference 10-4.

## Not given

- Perimeter wall height and thickness.
- Coordinates of FLOWERS, HIVE CELLS or AprilTags from the field centre.
- Height of the CELL floor or tag clusters above the TILES.
- How many balls, or how much weight, tips a HIVE. Ball masses.
- Middle ring height (top face) and thickness, so the length of the FLOWER scoring volume and of the backstop.
- How far a FLOWER projects from the wall, and pipe diameter and spacing.
- Frame member sizes, the clear space under the frame crossbar and graphic panels.
- Size and position of the NECTAR tray in the ALLIANCE AREA.

The manual points to the CAD model, Field Setup Guide and Field Acceptance Checklist for more dimensions (Section 9.1). They were not read. Some events raise the field on platforms, with ALLIANCE AREAS at ground level (Section 9.2).
