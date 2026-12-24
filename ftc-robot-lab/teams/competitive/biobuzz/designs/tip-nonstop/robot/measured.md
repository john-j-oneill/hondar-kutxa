# tip-nonstop: real part sizes against the CAD

Compared with `cad/model.py` (not edited). Sizes are from the maker's own files: "model" is the STEP, "drawing" the PDF, "page" the product page. Addresses are in `inventory/library.csv` and the `source` column of `inventory/dimensions.csv`, which now describes each part well enough to draw it. X right, Y forward, Z up. Clash checks used the real STEP, or a plain ring or cylinder of the real size, against the CAD's solids. Proposed fixes are **not** modelled or re-checked unless a row says so.

## Stops the finished CAD from being built

| # | Part | What the CAD has | Real size (source) | What has to change (module) |
|---|---|---|---|---|
| 1 | Gears REV-41-1332 and 1335 | 7.5 wide, x 63 to 70.5 | 15 long: 11 of teeth, 2 of hex boss each side (model). From x 62 they end at 77 | Flywheel: the plates' thrust boss on the wheel axis (71.5 to 79) runs into the 30T: shorten to 77.5 or delete. Flywheel shaft +/-71 to about +/-78. Motor stub: only 17 between side plate (62) and motor face (79), gear 15 + collar 8 = 23. Drop that collar and shim 2, or move the motor plates out 6 or more |
| 2 | Sprockets REV-41-1338 | 8 wide; chain planes x 67.5 and 76.5 (9 apart) | 15 long, hex bosses about 9 dia (model). Two on one shaft need planes 15 apart | Chains: planes x 69.5 and 84.5. Spacer on roller 3 x 62 to 77. Delete the motor sprocket collar. Right shaft ends about R1 85, R2 100, R3 100. Ramp stub bracket from 78 to 79 or further (bearing flange is 2). Lengthen the tensioner shoe to about 74: its washer at 72 would be inside the chain. Sprockets and new outer collars checked clear of everything else; the chain, shoe and bracket not checked |
| 3 | Shaft collar REV-41-1327 | 10 dia x 5 | 13 dia x 8, 6 round bore, one M3 set screw (drawing) | Flywheel and rollers: **no room inside the plates**. Rollers have 6 between disc stack (48) and bearing flange (54); the collar hits the end spacer or disc. Use 6 long spacers there and put the locating collars outside the plates (left shafts then about 8 longer, x -70, with a washer). Flywheel: 5 between ring (49) and flange (54): counterbore each inertia ring 14 dia x 3.5 |
| 4 | Gate servo REV-41-3334 ears | Two holes, +/-23.8 from case centre on the centre line | **Four** holes 4.5 dia, at +/-24.75 along the case and +/-5 across; open slots to the ear ends; none on the centre line (drawing). The CAD screws would meet nothing | Side plate (left), gate: 4 inserts at t = -34.75 and 14.75, n = +/-5; M3 washers under the heads. Ears are 2.8 thick. The real servo body clears every CAD part |
| 5 | Colour sensor REV-31-1557 | 16 x 16 x 8 block outside the left plate, ears 30 apart, 10 hole | 41.5 x 15 x 16.8; 3 thick flange, holes 32 apart; **optics look out of the face away from the flange** (model). Mounted as drawn it looks away from the balls | Side plate and channel half (left): rectangular hole 20.5 x 13.5 (long side along the floor normal) through plate and wall; flange on the plate's outer face on 2 spacers, body inward; ears at +/-16; M3x8. Window then 0.2 behind the channel face. Trim 1 mm off the left full-sensor arm where the flange touches it. The cable appears to leave one end of the body, along the flange's long axis |
| 6 | Gate flag horn | "Metal horn", 20 dia x 2.5, two holes 90 degrees apart at radius 7.5 | See "Which horn" below. **REV-41-1828, 40 dia**, hits the left hood half when the hood is pushed out (about 340 mm3) | Gate, hood |

## Other differences, most serious first

| Part | What the CAD has | Real size (source) | What has to change (module) |
|---|---|---|---|
| Grip wheel REV-41-1267 | 25 wide disc, hex right through | Hub **off centre**: flush with one tyre face, 11 inside the other (boss to 9 inside); bore 13.5 long; 9 dia x 2.5 counterbore on the flush face (model) | Flywheel: fitted flush face inward (against the spacer), the wheel can slide 9 toward the ring. Give each ring a boss about 14 dia x 9 reaching back to the wheel boss |
| Bearing REV-41-1326 | Flange 11 x 1; barrel as long as the plate (6) | Flange **13 x 2**, barrel 9 dia x **3**, overall 5 (drawing) | Constants: BRG_FLANGE 13, 2. Flange then spans x 54 to 56 (collars, row 3). Motor stub shafts start at 56: start at 54 so the whole bore is used |
| Metal horn and spline | Spline 5.9 x 5; horn face at x -46 | Spline 25T, 6.0 x 4.2; tip at x -47.7 with ears on the plate. Horn disc x -47.7 to -44.2, boss to -51.2 (drawings) | Gate: flag's horn face moves 1.8 to x -44.2. Flag screws **M3x6** (M3x8 pokes 1.7 out behind the horn). Centre screw: M3, at most 6 into the servo |
| Motor REV-41-1600 socket | 8 deep, "assumed" | 9 dia mouth 2 deep, hex to about 10.2 from the boss end (row): about 4 past the motor face | Set MOTOR_SOCKET 10; hex engagement is then 8. Present stub shafts fit |
| Motor set screw | Not drawn | M3, radial, 4.3 from the boss end (row). Hidden inside the plate bore once mounted, both flywheel and ramp motors | Assembly: tighten before mounting, or leave a radial access hole |
| Ramp motor exit hole | 39 across flats | Motor 38 AF, end cap 38.8 dia (row) | None, but only 0.1 a side: open to 39.5 |
| Hex shafts REV-41-1347, 1348, 1349, 1362 | "check shaft steel" | 5.0 AF, **stainless SUS303** (REV's shaft page). No strength figure given | None to the shape. Review finding S4: treat them as soft stainless |
| Chain REV-41-1365 | Pitch 6.35; 7.8 x 5.8 envelope | No model file. Pitch 0.25 in = 6.35 is the #25 standard, also on REV's page | Width and height stay "assumed" |

## Which horn

| | REV-41-1820 double arm | REV-41-1828 round |
|---|---|---|
| Tapped M3 (drawing, model) | only +/-8, opposite each other; clearance at +/-16 | many, including (0, -8) and (6.9, -4), 60 degrees apart |
| Flag | flange must reach both sides of the axis | fits: move the two holes to (t, n) = (0, -8) and (6.93, -4) and extend the flange from n -10.5 to -11.5 |
| Space: 3.5 disc at x -47.7 to -44.2 about the gate axis | 40 x 13: hits the left hood half at every arm angle tried (0 to 175 in 5 degree steps; least about 73 mm3) | 40 dia: hits it |

**Use REV-41-1828.** Only a radius of 13.5 or less clears the hood at full travel. So either turn or file the horn to 27 dia (keeps every hole within radius 9.3), or slot the left hood half at x -48.5 to -43.5, radius 20.5 about the gate axis with the hood out (about 6.5 deep, through the shell; no ball reaches that strip). REV sells the horn with its screw (`prices.csv`). The 25T spline clocks in 14.4 degree steps, so set the servo's centre position in software to land the holes. The other checks found no clash with the 1828 except the hood.

## Matched

Motor REV-41-1600 (38 AF, 100 and 110 long, boss 22 x 6, 32 circle M3 x 7 deep, M3x8 gives 5.2 of thread; 1603 and 1604 agree); grip wheel 90 x 25; bearing seat 9 (printed 9.1); gear module 0.75 and 30T to 60T centres 33.75; sprocket pitch diameter 20.55; 30 link loop between two 10T at 63.5; chain pitch 6.35; extrusion REV-41-1431 15 x 15 x 225 (slot drawn close: real mouth 3.5, lips 1.2, 5.7 wide to 4.0 deep, groove to 5.5); servo case 40 x 20 and ear span 54.

## Parts for the mechanisms not drawn yet

**Mecanum wheel 3213-3606-0002** (model; 207 g from the page)
- 96 dia, **37.2 wide** overall. the early layout has 101.6 x 40.6.
- **Axle height is 48, not 50.8.** If the frame hangs from the axles as laid out, every Z in the CAD (RAIL_TOP 91.2 and up) is 2.8 high against the TILES. Settle this before the drive base: it moves intake, FLOWER reach and launch height.
- Centre: 14 dia bore through a 12 thick web; eight 4.0 holes at radius 11.31 (includes the 16 x 16 pattern) and four at (+/-16, +/-16). Side plates open to 37.2 dia, so the hub sits inside the wheel.
- Slant (top roller seen from above): file `..._3606-0000` runs along y = -x: **front left and rear right**. File `..._3606-0100` runs along y = x: **front right and rear left**. Together an X. This is the usual mecanum layout, taken from me, not from a goBILDA instruction.
- With the wheel centres of the early layout (+/-201.9) the outer faces are 441 apart (17.36 in).

**Hub 1309-0016-2005** (model; page: aluminium, 14 g, "dual clamping", tapped 16 mm M4 pattern)
- Matches the wheel: four M4 at (+/-8, +/-8), and its 14 x 2 boss registers in the wheel's bore.
- 5.0 hex bore, 10 long. Body 25.4 x 32 x 8. Mounted on the web it reaches 14 from the wheel's mid plane, 4.6 inside the wheel face.
- Screws: M4 from the far side of the web. 12 web + up to 8 hub: M4x16 gives 4 of thread, M4x18 gives 6, no longer than 20.
- Clamp: two M4 pinch screws, at 45 degrees to the hole square, 6.4 off the axis, 4 from the back face, heads at opposite ends. Whether a hex key reaches them with the hub inside the wheel was **not settled**.

**Drive chain, sprocket REV-41-1339** (model): 15T, pitch dia 30.54, 15 long, six 3.4 holes on a 16 circle. the early layout has the two 127 apart, which needs **55 links, an odd number**. Use 123.8 (54 links) or 130.2 (56), or a half link.

**Rear direct drive:** by the early layout the motor face is 38 from the wheel's mid plane and its boss ends 32 from it, while the hub is at 4 to 14. The shaft overhangs about 18 past the boss: put a bearing in an outer plate. The motor's socket takes 10 of shaft at most.

**Other parts** (sizes in `dimensions.csv`)
- Gear REV-41-1331: 15T, 12.75 outer, 15 long (model).
- Bearing REV-41-1329: barrel 9 x 9, flange 13 x 2, overall 11 (drawing).
- Pillow block REV-41-1317: 36 x 15, holes 24 apart, seat 9.1 with axis 8.5 above the mounting face, two 1 high nubs underneath (drawing).
- Hex hub REV-41-1147: 21 dia x 3.2 flange, 5.05 hex, two 3 dia pins and two 2.49 holes alternating on a 16 circle, 9 dia boss reaching 7 (drawing).
- Extrusions REV-41-1432 (420) and 1568 (120): same section as 1431; 2.5 holes at the centre and (+/-5, +/-5) of each end.
- Expansion Hub REV-31-1153 (drawing, model): 143 x 103 x 29.5, four M3 holes on 88 x 128, ports as the Control Hub. Motors and XT30 on one short end, sensors on the other, servos on one long side, and only a mini USB on the other long side.
- Core Hex REV-41-1300 (drawing): 95.7 x 36.5 x 34.5, 5 hex right through, M3 on a 16 circle both faces. This design does not list it.
- Control Hub, battery, switch REV-31-1387: existing rows used as they are.

## Please add (sizes not checked)

| Part | Why | What the CAD or layout assumes |
|---|---|---|
| Logitech C270 webcam | `www.logitech.com` is refused by this session's network. `dimensions.csv` records only 960-001063 (66.6 x 31.9 x 72.9 with clip, a search result); `prices.csv` records 960-000694 as the US store number of the same model | the early layout and the keep-out: 63.5 wide x 25.4 x 35.6. Check against the real one, with its clip, before the camera mount |
| Adafruit 2168 break beam | `www.adafruit.com` is refused | 10 x 20 x 8 blocks on two clips and two arms, and their holes. Measure the pair, or allow the site |

## The files could not settle

- The roller arrangement above, from a goBILDA instruction.
- Hex key access to the hub's pinch screws inside the wheel.
- Chain width.
- Which way round the colour sensor's cable plug sits.
- REV's drawing file for REV-41-1362 is the wrong sheet (a hex hub adapter); the model was used.
