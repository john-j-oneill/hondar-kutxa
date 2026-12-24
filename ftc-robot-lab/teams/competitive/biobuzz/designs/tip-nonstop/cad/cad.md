# CAD: ramp, gate and launcher

**Print only from `robot/cad/print/`.** `model.py` here runs from the channel entrance to the hood exit; on a bench it stands on two 225 mm extrusions and four printed stands. 75 printed parts including two fit coupons: 1386 g, 53.2 h (PrusaSlicer, rough; PETG 1299 g, TPU 88 g). **Holds 4 POLLEN or 2 NECTAR.** Ball path, flywheel position, exit angle and feet are unchanged. What the other modules must leave clear is in `robot/interfaces.md`.

Print `fit coupon PETG` and `fit coupon TPU bore` first and correct the constants at the top of `model.py`. Turn supports on for the two motor braces (about 115 g each).

## Assembly

Screws: **M3x6** 1 (with the horn); **M3x8** 25 (all not listed here); **M3x10** 20 (every motor screw, braces); **M3x12** 20 (feet, band posts, sensor arms, motor caps); **M3x20** 12 (motor plates, hood pins); **M3x25** 3 (stub bracket, tensioner). 57 inserts.

On the robot, `robot/joining.md` rules: rail nuts are loaded first, the funnel goes on before this module, the cheeks before the front wheels.

1. Set inserts. Press bearings into both side plates and the stub bracket from the inner face. Join the hood halves with the strap under the crest (4 x M3x8).
2. All three motors: shaft into the socket, **tighten the M3 set screw**. Stubs 35 mm (flywheel), 30 mm (ramp). Flywheel motors onto their plates (M3x10, 4 of 6 holes).
3. Thread the two gate-beam ties and the colour sensor's tie through the side plates (grooves on the inner faces).
4. Right plate flat: ramp motor on the inner face, tensioner nut, right channel half.
5. Roller shafts (cut 155, 170, 170): finger discs in slots 3-4 (roller 1, **the two 47 mm discs**), 1-2-5-6 (roller 2), 0-3-4-7 (roller 3), from the left, spacers elsewhere, a 6 mm spacer each end. Flywheel shaft (156): wheel spacer; wheels, counterbored face against it; inertia rings; collars, set screws tight.
6. Left plate: left channel half; colour sensor from outside; servo (4 x M3x8, washers), **centred in software**; horn (M3x6); flag (2 x M3x8), standing straight up across the ramp. It opens by tipping **up the ramp**, 95 degrees; check the sign before power reaches it under load.
7. Stand shafts and hood in the right plate, close with the left.
8. Feet. 30T gears on the flywheel shaft, 60T on the stubs, then the motor plates (M3x20). Each **motor brace** on its side plate (4 x M3x10 from outboard), then its cap (2 x M3x12).
9. Motor sprocket, stub bracket, roller sprockets and spacer, right collars, left collars with 0.3 mm float, chains A (inner) and B (outer), tensioner.
10. Hood pins, band posts, bands. Beam sensors, sensor arms (after the tray and colour screws, which they cover), leads, lid.

**Service.** Flywheel shaft: caps and braces off (long driver from outside), both motor plates, 30T gears, loosen the two collars, draw the shaft out to the right. Lid: **the intake's roller cover comes off first** (both pieces).

**Leads:** the right gate sensor's goes through the 5 mm hole in the right plate and out of the big hexagon in the left, where the ramp motor's lead leaves too and the motor backs out.

## Firing sequence (software)

1. Driver holds fire: flywheel to speed, and wait until the encoder reads it.
2. Gate opens; ramp runs, at most half power.
3. **Keep the ramp running until the flywheel's speed dips.** Then close the gate and stop the ramp. No dip in 1 s (assumed): close and stop anyway.
4. Wait for speed; repeat while fire is held.

The gate beam only reports that a ball is waiting or has left; it no longer stops the ramp. At the dip the next small POLLEN is near s 150; the closed flag is clear of anything centred below s 185.

**Full:** front beam blocked for more than 0.3 s (every passing ball crosses it): **reverse the intake about 1 s, then stop.** A third NECTAR goes out; if the fourth POLLEN leaves too, accept 3. Never keep more than 4. The driver can override both beams.

## Drive, fits, watch

- Flywheel 3:1, 60T to 30T: 4140 rpm free, 2370 needed. Ramp 4:1 + 5:1, 317 rpm. Chain A 72 links, B 30.
- Bearing seats 9.1 step to 6.5. Hood radius 109.75, slides 24.5. A POLLEN sags about 1 mm into the hood's 17 mm flag slot.
- **Chain B has no tensioner** (two equal sprockets, exact length) and **chain A wraps roller 2 by only 79 degrees** (about 2 teeth). In test 1 and at each inspection look for skipping or more than 3 mm of slack; replace a stretched chain.
- **Flywheel shake.** Sweep the speed slowly on the bench, note where the motors buzz and keep the shooting speed off it. Balance the wheels with tape.
- **A small POLLEN can rest on the hood's exit lip against the wheels** (9.5 mm deep; big POLLEN 5 mm, NECTAR none). No ridge fits: the spot is in the flight path. The wheels throw it out backwards when they next spin.
- NECTAR squeezes under the intake; third NECTAR: see Full. Band force: start with one thin band per pin.

## To measure or choose

Chain width, break-beam size, colour sensor plug, balls, bands, motor width across flats (38 assumed: the brace saddle and cap fit it).

## Review findings

| Finding | What was done | Still open |
|---|---|---|
| Gate flag swung into the held ball | Opens up the ramp (95 degrees); hood slot covers the sweep with the hood out; halves joined under the crest; channel floor slot gone. Posed at 24, 48, 71, 95 with both sizes, hood in and out | servo direction and timing on the bench |
| Ramp stopped short of the wheel | Stops on the flywheel's speed dip (above) | tune the dip threshold |
| Roller 1 barely held a small POLLEN | Its two discs are 47 mm (8 mm overlap) | test 1 |
| Flywheel motors shake near shooting speed | Braces and caps. CalculiX, Hz before: 25, 34, 38, 53, 56. After: 25, **44, 54**, 104, 105. Up-down modes gone | **Not cured:** two fore-aft modes remain inside 40 to 67 Hz (nearest 10% above 2370 rpm). They are the side plates twisting above the feet; struts, ribs and a cross wall moved them under 8 Hz in trial runs |
| `foot 1 left` blocked the ramp motor | Notched | none |
| Motor screws | All M3x10, 1.2 counterbores | heads 0.2 clear of the 60T gear at worst float |
| Full rule, firing sequence | One rule, above | software |
| Chain 2 to 3, roller 2 wrap | Watch (above) | bench |
| Masses, break-beam halves | Gears, bushes, horn, bands from volume x density; halves count 0.5 | chain, colour sensor, sensors still weighed as steel: no figure |
| Ball resting on the hood | No ridge possible (above) | accepted or software |
