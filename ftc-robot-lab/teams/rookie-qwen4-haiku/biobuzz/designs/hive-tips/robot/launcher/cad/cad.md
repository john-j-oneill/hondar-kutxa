# launcher: stage 5, R3

**Status: the drawn launcher cannot throw.** It passes `scripts/cad.py` (0 problems), but its hood launches from a ball
resting on the wheel top, where the surface moves level. It cannot give a 68 deg exit from there (see below). The
pinch-channel layout that could give 68 deg is below: it is blocked by the feed, and the blocker is measured here.
Nothing in the drawn model is changed for it. The concept's flight.json still holds this drawn hood's exit (7.67 in).

## Pinch layout: the numbers (scratch: scratchpad/qh/m_launcher/pinch.py)

- **Exit point.** A 68 deg exit needs the wheel surface moving at 68 deg. That is the front-lower quadrant at -22 deg
  from the axle's front horizontal, for a CCW wheel (front moving up). Ball centre radius R + r. Exit (wheel at
  Y 152.4, Z 101.6): nominal Y 227.1 (8.94 in), Z 71.4 (**2.81 in**). Smallest 2.65 in ball Z 72.1, largest 2.95 in Z 70.7.
- **Entry and arc.** The ball must enter the channel below the axle, moving up-forward. The floor (Z 16.15) stops the ball
  centre at -35.6 deg for the largest ball. The arc from there to the exit is 13.6 deg = **19 mm**. Raising the wheel to the
  closed gate's underside (Zc 108) gains only about 6 deg.
- **Speed and motor.** A fixed backing halves the ball's speed, so the rim must run at 2 x 228 in/s = 11.6 m/s = **2458 rpm**.
  The REV-41-1600 has 6000 rpm free and 0.105 N m stall: 0.062 N m left at 2458 rpm. Enough for the wheel to run; the
  motor supplies about 16 W during the shot.
- **Energy.** Ball at exit 0.59 J (translation and spin; ball mass 25 g from dimensions.csv). The wheel holds 2.95 J at
  that speed (88 g disc, uniform; assumed). One shot takes 20 % of it: the wheel slows 10.5 %. The wheel must be pre-spun to
  compensate, and recovers in about 0.04 s.
- **Squeeze.** Tangential force over 19 mm = 31 N. With wheel friction 0.8 and backing friction 0.1 (both **assumed**), the
  normal squeeze is **44 N**. With a spring-loaded backing at 10 N/mm (assumed) the squeeze is 4.4 mm; the spring preload
  makes it adjustable. A POLLEN's stiffness is not in the files; the squeeze number above assumes it is rigid.
- **Feed (the blocker).** The ball enters at the front-bottom, so it must come round the front from the gate. A path
  outside the channel needs radius R + 2r + 3 = 119 mm from the axle, which reaches **Y 272 (10.7 in)**. The launcher front
  is Y 216: **56 mm short**. The gate's pocket is at Y 152.4, Z 102 above the wheel top, and the straight drop to the entry
  crosses the wheel. The rear route fails: below -38 deg the ball centre meets the floor (Z 53.6 limit).
- **Smallest changes that would make room (choose one):** (a) move the gate's drop point and the wheel axle back by 56 mm
  (to Y 96), which puts the wheel over the drive's front bar (Y 94 to 103): the bar must move too; (b) extend the robot's
  front by 56 mm, into the start-size limit (check the game limits); (c) a smaller wheel does not help, because 2r alone is 71 mm.
- **Flight at the pinch exit** (scratch copy, height 2.81 in, 68 deg, 228 in/s): tail to wall, least drag in; middle and
  most miss. 3-in gap: least in; middle and most miss. Speeds that go in: middle 232 to 252, most 256 to 284 (tail to wall).

## How it goes together

1. Drive: front bar and floor, with inserts and screws (drive draws them). The base plate (launcher) sits on the bar.
2. Motor on the base top (38 mm square, Z 82.6 to 120.6). Two M3 x 8 from under the base into its bottom (assumed tapped).
3. Wheel on the 5 mm output shaft, which runs out past the wheel's flush face to X -18.5. Collar (REV-41-1327, 13 dia x 8)
   at X -18.5 to -10.5 stops the wheel's -X side. The motor boss (X 8.5) stops the +X side.
4. Hood on its posts. Right post: X 30 to 38, Y 160 to 168, from the motor top; screw M3 x 8 at (34, 165) down into a
   4 mm insert in its top. Left post: X -38 to -30, Y 176 to 184, from the drive floor; screw M3 x 10 at (-34, 180).
5. Sensor plate (X -78 to -70.1, Y 182 to 225, Z 158 to 178) on its post. Two M3 x 8 into plate inserts at Y 187.2 and 219.2.

## Free space, measured (intake model, every pose)

- Gate blade, closed: X -40 to 56, Y 71.7 to 165.1, Z 153.1 up. Open: X 51 to 147. It sweeps over the pocket.
- **Rear stop** (Y 110 to 115, X -22 to 15, Z 153 to 200): blocked by the closed blade, 1,329 mm3. The stop can only sit below
  Z 153, and there it does not reach the ball's equator, so it cannot catch the ball. **Smallest gate move:** the blade's
  Y range must end at Y 110 or less, a move of -55 mm in Y (it is 93 mm wide). That leaves the column ball (Y 39.7 to 110.8)
  only just covered. This is the coach's call. No rear stop is drawn.
- **Pocket** (X -37 to 37, Y 117 to 188, Z 146.6 to 222): closed blade 10,760 mm3; magazine front wall 1,654 mm3 (its
  underside Z 217 is above the pocket ball at Y 117 to 135 by about 8 mm, not touching). Free with the gate open.
- **Left side guide** (X -41 to -39, Y 165 to 200): free in every intake pose, lift flights included.
- **Right side guide** (X 39 to 41): 1 mm3 against the closed blade at Y 165. The hood is clipped to Y 165.1 / Z 153.1, so it
  is clear.
- **Exit path** (X -37 to 37, Y 165 to 215, Z 150 to 230): free in every intake pose.

## Hood, exit and flight

- The ball's centre runs at radius 55.6 - r from a centre at (Y 152.4, Z 202.2). It rests on the floor at radius 55.6, the
  floor starts at 15 deg (its outer face clears the wheel by 0.76 mm), and it ends at 68 deg.
- Exit (CAD): nominal 2.8 in ball, lip at Y 171.0 (6.73 in), Z 194.7 (**7.67 in**), angle 68. Smallest 2.65 in ball: Z 194.0
  (7.64 in). Largest 2.95 in ball: Z 195.4 (7.69 in). Speed 228 in/s is the wheel's, unchanged.
- The concept's 7.2 in at 68 deg is the limit of a sharp corner (no bend). Any real bend raises the exit: 0.375 x the
  ball-centre radius. The ball centre starts 7.22 in high, so the bend is the cost.
- **flight.json**: height_in 7.2 to **7.67** (nominal). Angle 68 unchanged. Result: `flight.py` **exits 1**, as it did before:
  the most-drag case misses at both stands (242 to 272 in/s and 240 to 268 in/s). The least and middle cases now pass at
  228 (least 210 to 230, middle 218 to 240 in/s, both in).
- **Sensor line of sight:** window at X -53.3, Y 203.2, Z 167.6 (layout x 8.0, y 2.1, z 6.6). Closest approach is 6.4 mm from
  the ball's surface at the lip, 7.7 mm at 'against hood'. It never touches the ball in the modelled poses. Whether it counts
  a ball at that range is untested (unproven #2).

## Wheel hold

- Turns: 5 mm hex on the shaft and in the wheel bore (dimensions.csv); drawn round at 5.0 mm, so the flats are not modelled.
- Sliding, both ways: +X, the hub boss meets the motor's output boss (X 8.5). -X, the collar (REV-41-1327) sits on the
  wheel's flush face. Each has an M3 x 6 set screw onto the shaft (assumed, not priced). Axial hold is by set screws and
  friction, so it is weak; a second collar would help.

## Fastening (every joint, with its screw or what carries it)

- Base to bar: drive's three M3 x 16 screws and inserts (drive draws them; the base holes are 4.0 mm).
- Motor to base: 2 x M3 x 8 into its bottom (assumed tapped; measure). Collar, hub: M3 x 6 set screws, assumed.
- Hood to right post: M3 x 8 through a 3.6 mm hole in the hood floor into a 4.0 mm insert. Hood to left post: M3 x 10,
  same. Both heads sit on the hood's ball-side face, so they are in the ball's path only out at X ±34, clear of the ball.
- Sensor to plate: 2 x M3 x 8 through the flange into plate inserts (4.0 mm).
- **Not screwed yet:** the right post on the motor top (contact only), the left post on the drive floor (contact only; needs a
  hole in the drive's floor), and the sensor post on the intake's block top (contact only; the intake draws the block).

## Changes from the last revision, and why

1. Hood added: floor and guides, at 68 deg. Guides and floor clipped to the closed blade's sweep (Y 165.1, Z 153.1).
2. Wheel held both ways, with a collar on the -X side. The shaft now runs out to X -18.5.
3. Sensor and carriers added. The left post stands on the drive floor, the sensor post on the intake block, because the
   intake's inboard bearing block and shaft sit where a post from the floor would go.
4. Ball centre X moved from 2 to 0, the concept's centre line (the intake's pocket ball is also at X 0).

## Open

- **Supports:** the hood has 573 mm2 of underside in the air in its best orientation (-90 deg about X). The guides' inner
  faces and the outer arc need supports, or a split. I did not split it; the check only notes it.
- **Ball between the wheel and the hood:** from 0 to 15 deg the ball has no floor. It leaves the wheel and flies straight
  until the floor catches it at 15 deg. Real speed is 5.8 m/s on a 20 mm radius, so the ball will not follow the arc. The
  catch point and the exit angle are not proven.
- **Sideways and rearward:** with the closed blade the pocket has no side guide below Y 165, and no rear stop. The ball is held
  only by the wheel and friction. The gate move in "Free space" (-55 mm) is the smallest that would allow a rear stop.
- **Right and left post screws and the sensor post's hold** are as above.
- **The intake's launch-pocket ball** (intake model, gate open) is at X 0 and touches the wheel at the same height.

## Measure before printing or buying

- REV-41-1600 (0 cartridges): real outline (38 AF hex, 43.6 across corners, drawn as a 38 mm square), and its bottom M3 holes.
- REV-41-1267 bore and hub holes (the 12 x 3.4 pattern), against REV-41-1267-DR.pdf.
- Ball diameter: 2.8 in (field.md) or 2.9 in (dimensions.csv, search result).
- Set screws M3 x 6 and M3 x 8 truss (FIT0224 is electronics-grade). M3 x 10 is cut from a 16 mm socket screw (assumed).
- Sensor body: REV-31-1557 raised face and window position against the drawing (the layout's y 2.4 and 2.1 do not agree).
