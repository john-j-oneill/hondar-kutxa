# tip-the-hive robot: mechanism review

Swept a 67.3 and a 74.9 ball through the joined CAD, gate open and plate up, from gate to 150 mm past the hood exit: it meets only the wheel (and 1 mm of hood lip). No hand-over gap, no packaging clash found. Worst first; **S** sourced, **C** computed, **A** assumed.

**1. The gate closes on the next small ball if "one ball-length" means 74.9 mm (launcher/software).**
The lead ball rests at s 221.5 (small) or 217.4 (large) (C). The wheel first touches it at s 267 / 251, after 46 / 34 mm of belt (C). A small queue stepped 74.9 puts ball 2 at s 229, its front at 263, past the finger at 253..259: about 10 mm overlap (C). The servo pushes into it or stalls. The software cannot tell sizes.
*Fix:* a fixed step of 60 mm, written in `interfaces.md`. Small balls then reach s 281 (3.5 mm squeeze), large ones pass the wheel contact, and ball 2 stays behind the gate. Keep it between 55 and 67.

**2. The towers may sway at flywheel speed (launcher).**
The flywheel turns at 2200 to 2700 rpm = 37 to 45 Hz (C). Wheel, disc, hood and a 340 g motor (A) hang on two 6 mm plates, about 50 mm wide at the neck, 93 mm above the top wall screw (C). Rough beam estimate: 21 Hz with free tops, 43 Hz if hood and tie bar hold the tops parallel (E 2 GPa, 0.75 kg, A). The walls behind the towers raise this by an unknown amount. Unproven, but the range covers the running speed; shake would scatter shots and loosen screws.
*Fix:* if it shakes, a flange rib up each tower's outer face (right side has 5 mm to the round belt), or a fourth wall screw a side higher up.

**3. Drive torque goes through a printed 5 mm hex (drive).**
Each wheel passes 0.65 to 0.9 Nm when grip-limited and up to 1.7 Nm stalled (19:1, C) into about 14 mm of PETG hex bore with 0.15 clearance. Forward and reverse driving tends to round such a bore; the grub only holds the wheel on.
*Fix:* bought 90 mm traction wheels with a hex bore (REV-41-1354, S, needs price), or a REV hex hub bolted to the printed wheel.

**4. Each motor's two face screws lie along the axis its weight bends about (launcher, drive).**
Both pairs are level (Y -56/-24 at Z 277; Y -181/-149 at Z 45), so only the face's edge, about 19 mm below, resists the motor drooping: 8 to 11 N per joint static, about 80 to 110 N in a 10 g knock (C, A), on a counterbore floor about 3 mm thick. Drive motors are 400 g and 110 long, unsupported behind.
*Fix:* use four of the six face holes (the two at 60 degrees above and below, S drawing) in place of the level pair.

**5. The flywheel's right end runs on a 1.1 mm PETG sleeve (launcher).**
The right spacer's 7.95 end sits in the 608's 8.00 bore round the hex: 1.1 mm wall at the corners (C). A 0.1 print error makes it either not fit or rattle at 2500 rpm; it also carries half the wheel load.
*Fix:* print a fit coupon first; if it cracks or rattles, use a metal 5 mm hex to 8 mm sleeve.

**6. The battery may not reach the switch (drive).**
The run is about 190 to 200 mm, the battery lead 150 (S), the switch's pigtail unknown, and the lead's exit end unknown. It fails if the pigtail is under about 50 mm, more if the lead leaves the front.
*Fix:* measure both before printing; move the switch bracket down and forward if short.

**Also checked, OK:** flywheel drop per shot 3 to 22% for a 10 to 40 g ball (A), back to speed within 80 ms (C). Drive about 1.5 m/s; the wheels can give 1.4 g at stall but the front lifts near 1.0 g, so keep the planned acceleration ramp. Size 392 x 446 x 325 mm. Not judged: shot accuracy with 6.3 to 13.9 mm squeeze.

**Verdict:** fix

**Most likely failure:** with a fixed step sized for a large ball, the gate finger closes onto the next small POLLEN and the feed stalls.

**Cheapest test that would settle it:** on the bench (intake plus launcher), run the flywheel slowly from 2000 to 3000 rpm with a finger on a tower, then fire 4 small and 4 large balls with a 60 mm step.
