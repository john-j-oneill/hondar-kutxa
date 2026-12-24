# Structures review: tip-nonstop ramp, gate and launcher

Hand calculations only. No FEM: the two open questions (insert pull-out and how much the lid stiffens the frame) are joint behaviour that a mesh would not settle. Geometry is from `model.py`.

**Assumed, none in the inventory:** PETG 45 MPa in the layer plane, 25 MPa across; M3x4 heat-set insert pull-out 400 N (could be 250 to 600); mechanism mass 3 kg with its centre about 155 mm above the rails; robot 12 kg; HD Hex stall 0.105 Nm before reduction (0.3 Nm at 3:1, 2.0 Nm at 4:1 x 5:1); servo stall 1.3 Nm; 5 mm hex shaft yield 250 MPa or better.

## Load cases

| Case | Load | Result |
|---|---|---|
| Collision, 3 g sideways on the mechanism | 88 N at 155 mm = 13,700 Nmm, 3,400 per foot | Feet at their limit (finding 1) |
| Collision, 5 g fore and aft | 150 N, about 135 N shear per foot screw | Holds |
| Robot lifted by one flywheel motor | 120 N, about 3,900 Nmm per right foot, less with the lid as a strut | Marginal (finding 1) |
| Robot lifted by the lid | 120 N on the lid | Marginal (finding 5) |
| Ramp motor stalled on a jam | 2.0 Nm, 195 N chain pull | Shafts marginal (finding 4) |
| Flywheel motor stalled | 0.3 Nm, 13 N tooth force | Holds |
| Flywheel at 4140 rpm | critical speed about 13,000 rpm (7,600 if the shaft is aluminium) | Holds |
| Gate servo stalled | 1.3 Nm; bar shear about 12 MPa | Bar holds; spline joint does not (finding 3) |

## Findings, worst first

**1. The four feet are too small for the height they hold.** The launcher is 244 mm above the rails. Each foot has one side screw 11 mm up and one down screw 5 mm in from its outer edge.
- Plate tipping outward: the foot pivots on its outer edge, so the down screw sees 3400 / 5 = 680 N and the 5 mm base sees about 49 MPa. Safety factor 0.9.
- Plate tipping inward: the side screw pulls its insert with 3400 / 11 = 310 N. Safety factor 1.3 (0.8 to 1.9 over the pull-out range).
- These take each plate as a plain cantilever. The lid and its four screws share some of the load, at best halving it. The two channel halves do not help: they are not joined at the centre.
- The down screw (M3x8 through a 5 mm base) also reaches only about 1.8 mm into the 2.4 mm nut.
- **Fix:** foot base 16 to 24 mm wide and 5 to 8 mm thick, screw left where it is (lever 5 to 13 mm), M3x12. Base stress falls to about 20 MPa. Make the upright 32 mm tall and raise the side screw and its insert from 11 to 25 mm. Both screw forces then fall by more than half (to about 260 N and 140 N).

**2. The hood strap inserts leave 0.5 mm of skin on the surface the ball runs on.** The four 4 mm holes are 6 mm deep, starting 0.5 mm outside the running surface, in a 4.5 mm shell (checked on the solid at 26 and 38 degrees, x = 12). A squeezed ball's contact patch reaches about that far. Heat-setting will bulge or melt through it, and each insert then has almost nothing over its end.
- **Fix:** add a 2 mm pad on the back of the hood under the strap (shell 6.5 mm there), and start the holes and strap that much further out.

**3. The gate flag is only pushed onto the servo spline.** A smooth 5.8 mm bore on an assumed 5.9 mm 25T spline, 5 mm engaged, no screw and no teeth. The fit is within ordinary print error: it may slip from the start, or round out after a jam or many cycles. The gate then stops following the servo.
- **Fix:** bolt the flag to the servo's metal horn, or model the 25 teeth and add the spline's centre screw (needs a hole through the boss and room for the head).

**4. Roller shafts 2 and 3 bend if a ball jams the ramp.** The R2 to R3 chain runs 16.5 mm outboard of the right bearing. At stall, 195 N x 16.5 = 3,200 Nmm on 5 mm hex, about 250 MPa; R2 also carries the motor chain, up to about 350 MPa if the two pulls line up. Safety factor 0.7 to 1.0 on the assumed 250 MPa, about 2 if the shaft is good steel. A jam is plausible: a big NECTAR clears the roller hub by only 0.7 mm, and ball sizes are assumed. The printed TPU hub has about 1.5 mm of wall at the hex corners and may round out first.
- **Fix:** cap ramp motor power at about half in software (halves every number above). Check the shaft material.

**5. The lid is an easy handle and is thin where it is slotted.** 3 mm PETG, 112 mm span, only 44 mm of material across a slot row. At 120 N in the middle: 25 to 50 MPa depending on how stiff the tabs are. Safety factor 0.9 to 1.8. A hand also spreads onto the solid strips, so this is the low end.
- **Fix:** lid 3 to 5 mm (stress falls to about a third), and tell the team to carry the robot by the frame only.

Checked and not a concern: flywheel shaft and inertia rings, gear teeth, flywheel motor plates and standoffs (under 50 N per screw with a motor used as a handle), gate paddle and its print direction, hood pins, chain strength.

FEM and these sums say nothing about creep or loosening. PETG clamped under the band posts, hood pins and feet will relax: check those screws after the first practice sessions.

## Verdict

- **Weakest part:** the foot base (all four), sideways hit of about 3 g: safety factor about 0.9, up to about 1.8 if the lid shares the load well.
- **How sure:** fairly sure the feet are the weak point, not sure of the number. The inputs that matter most are how hard the robot really gets hit (mass and g assumed) and how much the lid stiffens the frame; then insert pull-out.
- **Break test:** print two feet with the real settings, fit them to one side plate (or a flat PETG stand-in 6 mm thick with the same holes) on a clamped rail, and pull sideways with a luggage scale 155 mm above the rail. Outward, the foot base should yield at about 40 N (4 kg). Inward, an insert should pull out at about 55 N (35 to 85 N). With the fix, both should pass 100 N.
