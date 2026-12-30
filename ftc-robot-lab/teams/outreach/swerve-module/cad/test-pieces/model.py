"""The "Print first" test pieces of the ring-drive-axis-sensor swerve module, in build123d. Millimetres.

    python3 model.py        writes print/<piece>.stl and .step, each in its print orientation on z = 0

Sizes marked "design" come from designs/ring-drive-axis-sensor (gen.py, design.md), "module" from its cad/
(printed.py, layout.py), "measured" from games/swerve-module/measured.md, "assumed" are neither. The frame flange
and ledge are cut from the module's own solids. The module's cad/ in turn imports this file for the features it
shares (neck profile, clutch pulley, spacers, torque jaws, FZ, LEDGE_Z0, LEDGE_FACE, LUG_H): keep those names.
Three frames are used:
  lever and pulley: Z along the neck axis, Z = 0 at the hook hole, X = the way the test pulls, Y = print up
  flange and ledge: the module's own x, y (from the robot's outer corner) and z
  torque jaws:      the pulley's frame
"""
import math, sys
from pathlib import Path
from build123d import *

# ---- fits
HEX_PRESS = 5.05           # design: bore for the steel core, across flats
HEX_RELIEF = 0.8           # measured: corner relief diameter
INSERT_D = 4.2             # measured
INSERT_DEEP = 7.0          # measured (blind)
INSERT_L, INSERT_OD = 5.7, 4.6
M3_CLEAR = 3.4             # assumed clearance hole
M3_HEAD_D, M3_HEAD_H = 5.5, 3.0

# ---- the neck (design; z = height above the floor = above the hook hole)
FOOT_Z, FOOT_R = 67.0, 10.5        # deck top face, foot
LOW_R = 9.75
SEAT_Z0, SEAT_Z1 = 72.30, 73.60    # 45 degree seat: a 0.3 bore chamfer on the ring's 6003 rests at Z_RING
NECK_R = 16.9 / 2
TIP_R = 7.0
Z_RING, Z_LOW = 73.25, 84.45       # undersides of the ring's 6003 and of the lower frame 6003
Z_UP = Z_LOW + 20
NECK_TOP = Z_UP + 10
GROOVE_Z0, GROOVE_Z1, GROOVE_R = 115.95, 119.55, 5.3     # module: 3.6 wide round the pinch screw
MAG_Z0, TIP_Z = 129.5, 132.0
MAG_D, MAG_POCKET = 6.0, 6.15
FLAT_Y = -(NECK_R - 1.1)           # the print flat: 1.1 deep
CORE_Z0, CORE_Z1 = 61.2, 106.2
CORE_AF, CORE_L = 5.0, 45.0

# ---- the lever's bar and eye (test only)
BAR_X = 8.5                        # half width along the pull (17)
BAR_Y0, BAR_Y1 = -10.5, 9.5        # 20 thick; the bottom is level with the foot, so it lies on the bed
EYE_R, HOOK_D = 14.0, 14.0
SLOT_Z0, SLOT_W = 15.0, 6.2        # the core is laid in here and pushed up into the neck

# ---- GT2, 2 mm pitch
PITCH, PLD = 2.0, 0.254
T_NECK = 30
PR = T_NECK * PITCH / (2 * math.pi)
ROD = PR - PLD                     # pulley outside radius
# standard GT2-2 groove: (along the rim, depth below the outside)
GROOVE = [(-0.747183, 0), (-0.647876, 0.037218), (-0.598311, 0.130528), (-0.578556, 0.238423), (-0.547158, 0.343077),
          (-0.504649, 0.443762), (-0.451556, 0.53975), (-0.358229, 0.636924), (-0.2484, 0.707276), (-0.127259, 0.750044),
          (0, 0.764474)]
GROOVE += [(-x, d) for x, d in reversed(GROOVE[:-1])]
TOOTH0 = 6.0                       # degrees: puts a groove at +Y and -Y
BELT_BACK, BELT_W = 0.63, 6.0

# ---- the clutch pulley (design)
HUB_R = 13.5
HUB_Z0, HUB_Z1 = NECK_TOP, 121.0
TEETH_Z1, RIM_Z1, RIM_R = 128.0, 129.0, 10.5
BORE_R = 14.05 / 2
SLIT = 1.0
CY, CZ = -7.4, 117.75              # the pinch screw's line, along X
SEAT_X = 6.0                       # under its head
SCREW_L = 16.0
CB_W = 5.8                         # head notch width
SEAL_R0, SEAL_R1, SEAL_DEEP = 11.3, 13.6, 0.4    # module: relief under the hub, over the upper 6003's seal
INS_DEEP_PINCH = 5.9               # through insert: a deeper 4.2 hole would break into the bore

# ---- the frame joint (module: flange 2 of the fixed deck and its ledge; module coordinates)
MODULE_CAD = Path(__file__).resolve().parents[2] / "designs" / "ring-drive-axis-sensor" / "cad"
FX = (0.0, 10.0)
FY1 = 99.9                         # the flange's outer face
COL_Y = (80.0, 91.85)              # its column
FS = (5.0, 95.4)                   # flange screw
FZ = (118.0, 126.0)                # ledge top, seat under the screw's head (read by the module)
COL_Z0 = 99.0                      # the column is cut off and clamped here (test only)
FS_L = 12.0
LUG_H = 3.0                        # read by the module
LEDGE_FACE = 92.0                  # read by the module
LEDGE_Z0 = 106.0                   # read by the module
EAR_X = (-12.0, 22.0)              # test only: ears for the two cords
EAR_Y = (88.0, 104.0)
EAR_HOLE_X = (-6.0, 16.0)          # symmetric about the screw
CORD_D = 6.0
FOOT_X = (-10.0, 20.0)             # test-only clamping foot
FOOT_Y0, FOOT_T = 40.0, 6.0

# ---- vise pads and torque jaws (test only)
PAD_Z = (84.65, 114.25)
PAD_GAP, PAD_HALF_H, PAD_T = 2.0, 23.0, 23.5
CRADLE_R = 17.6
RIB_Z, RIB_R = (94.75, 104.15), 16.1
ARM_Z = (121.6, 127.6)
ARM_R = 100.0                      # axis to the pull hole
ARM_SCREW_U = 14.0
ARM_DEEP = 8.0                     # each jaw's ears, from the pulley's axis
ARM_MID = 12.5                     # and behind the teeth
ARM_SCREW_L = 20.0

LABEL_H = 0.6

# ------------------------------------------------------------------ helpers
def block(x, y, z):
    return Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0])

def cyl_z(r, z0, z1, x=0.0, y=0.0):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(r, z1 - z0)

def cyl_x(r, x0, x1, y=0.0, z=0.0):
    return Pos((x0 + x1) / 2, y, z) * Rot(0, 90, 0) * Cylinder(r, x1 - x0)

def cyl_y(r, y0, y1, x=0.0, z=0.0):
    return Pos(x, (y0 + y1) / 2, z) * Rot(90, 0, 0) * Cylinder(r, y1 - y0)

def revolve_z(pts):
    """Solid of revolution about Z from (r, z) points."""
    face = make_face(Polyline(*[(r, 0, z) for r, z in pts], close=True))
    return revolve(face, axis=Axis.Z)

def prism(pts, z0, z1):
    return extrude(Pos(0, 0, z0) * make_face(Polyline(*pts, close=True)), amount=z1 - z0, dir=(0, 0, 1))

def hex_prism(af, z0, z1, relief=0.0):
    r = af / math.sqrt(3)
    pts = [(r * math.cos(math.radians(60 * i)), r * math.sin(math.radians(60 * i))) for i in range(6)]
    s = prism(pts, z0, z1)
    if relief:
        for x, y in pts:
            s += cyl_z(relief / 2, z0, z1, x, y)
    return s

def label(text, size, at, normal, xdir, height=LABEL_H):
    """Raised text on a flat face; it sinks 0.1 into the part so that the two fuse."""
    n = Vector(*normal)
    plane = Plane(origin=Vector(*at) - n * 0.1, x_dir=xdir, z_dir=n)
    sk = Text(text, font_size=size, font="DejaVu Sans", font_style=FontStyle.BOLD)
    return extrude(plane * sk, amount=height + 0.1)

def one(s, name):
    solids = s.solids()
    assert len(solids) == 1, f"{name}: {len(solids)} solids"
    return solids[0]

# ------------------------------------------------------------------ GT2 outlines
def _rot(r, t, a):
    return (r * math.cos(a) - t * math.sin(a), r * math.sin(a) + t * math.cos(a))

def gt2_points(radius, toothed=lambda deg: True, sx=1.0, sd=1.0):
    """Outline of a 30-tooth GT2 wheel of outside `radius`; grooves only where `toothed`."""
    pts = []
    for i in range(T_NECK):
        deg = TOOTH0 + i * 360 / T_NECK
        a = math.radians(deg)
        half = math.asin(0.747183 * sx / radius)
        if toothed(deg % 360):
            for x, d in GROOVE:
                pts.append(_rot(math.sqrt(radius ** 2 - (x * sx) ** 2) - d * sd, x * sx, a))
        else:
            pts.append((radius * math.cos(a - half), radius * math.sin(a - half)))
            for k in range(1, 4):
                b = a - half + 2 * half * k / 4
                pts.append((radius * math.cos(b), radius * math.sin(b)))
            pts.append((radius * math.cos(a + half), radius * math.sin(a + half)))
        end, nxt = a + half, a + 2 * math.pi / T_NECK - half
        for k in range(1, 4):
            b = end + (nxt - end) * k / 4
            pts.append((radius * math.cos(b), radius * math.sin(b)))
    return pts

# ------------------------------------------------------------------ 1. neck lever
def neck_lever():
    neck = revolve_z([(0, 62), (8.5, 62), (8.5, 65), (FOOT_R, 66.5), (FOOT_R, 67.6), (LOW_R, 68.35),
                      (LOW_R, SEAT_Z0), (NECK_R, SEAT_Z1), (NECK_R, NECK_TOP), (TIP_R, NECK_TOP),
                      (TIP_R, GROOVE_Z0), (GROOVE_R, GROOVE_Z0), (GROOVE_R, GROOVE_Z1), (TIP_R, GROOVE_Z1),
                      (TIP_R, TIP_Z - 0.5), (TIP_R - 0.5, TIP_Z), (0, TIP_Z)])
    neck -= block((-20, 20), (-30, FLAT_Y), (SEAT_Z1, NECK_TOP))
    bar = block((-BAR_X, BAR_X), (BAR_Y0, BAR_Y1), (0, 66.5))
    s = neck + bar + cyl_y(EYE_R, BAR_Y0, BAR_Y1)
    joint = [e for e in s.edges().filter_by(Axis.Y) if 5 < e.center().Z < 20 and abs(abs(e.center().X) - BAR_X) < 0.1]
    s = fillet(joint, 6.0)
    # hook hole, chamfered both ends
    s -= cyl_y(HOOK_D / 2, BAR_Y0 - 1, BAR_Y1 + 1)
    for y, d in ((BAR_Y0, 1), (BAR_Y1, -1)):
        cone = Solid.make_cone(HOOK_D / 2 + 1.5, HOOK_D / 2, 1.5, Plane(origin=(0, y, 0), z_dir=(0, d, 0)))
        s -= cone
    # core bore and the slot that loads it
    s -= hex_prism(HEX_PRESS, SLOT_Z0, CORE_Z1, HEX_RELIEF)
    s -= block((-SLOT_W / 2, SLOT_W / 2), (-HEX_PRESS / 2, BAR_Y1 + 1), (SLOT_Z0, CORE_Z0))
    # magnet pocket
    s -= cyl_z(MAG_POCKET / 2, MAG_Z0, TIP_Z + 1)
    s += label("T1", 6.0, (0, BAR_Y1, -11.0), (0, 1, 0), (1, 0, 0))
    return one(s, "neck lever")

# ------------------------------------------------------------------ 2. clutch pulley
def clutch_pulley():
    s = cyl_z(HUB_R, HUB_Z0, HUB_Z1)
    s += prism(gt2_points(ROD), HUB_Z1 - 0.01, TEETH_Z1 + 0.01)
    # top flange: 45 degrees underneath, above the belt
    s += revolve_z([(0, 127.6), (ROD, 127.6), (RIM_R, 127.6 + RIM_R - ROD), (RIM_R, RIM_Z1), (0, RIM_Z1)])
    # bore, with a chamfer at both ends
    s -= cyl_z(BORE_R, HUB_Z0 - 1, RIM_Z1 + 1)
    s -= Solid.make_cone(BORE_R + 0.4, BORE_R, 0.4, Plane(origin=(0, 0, HUB_Z0)))
    s -= Solid.make_cone(BORE_R, BORE_R + 0.4, 0.4, Plane(origin=(0, 0, RIM_Z1 - 0.4)))
    outer = s.edges().filter_by(GeomType.CIRCLE).filter_by(lambda e: abs(e.radius - HUB_R) < 0.01 and abs(e.center().Z - HUB_Z0) < 0.01)
    s = chamfer(outer, 0.4)
    s -= cyl_z(SEAL_R1, HUB_Z0 - 1, HUB_Z0 + SEAL_DEEP) - cyl_z(SEAL_R0, HUB_Z0 - 2, HUB_Z0 + SEAL_DEEP + 1)
    # slit
    s -= block((-SLIT / 2, SLIT / 2), (-20, -5.0), (HUB_Z0 - 1, RIM_Z1 + 1))
    # pinch screw: notch for the head (+X), clearance to the slit, insert from -X
    s -= block((SEAT_X, 20), (CY - CB_W / 2, CY + CB_W / 2), (HUB_Z0 - 1, HUB_Z1))
    mouth = -math.sqrt(HUB_R ** 2 - CY ** 2)
    s -= cyl_x(M3_CLEAR / 2, mouth, SEAT_X + 0.01, CY, CZ)
    s -= cyl_x(INSERT_D / 2, mouth - 3, mouth + INS_DEEP_PINCH, CY, CZ)
    s += label("2", 5.5, (0, 11.2, HUB_Z1), (0, 0, 1), (1, 0, 0), height=0.4)
    return one(s, "clutch pulley")

# ------------------------------------------------------------------ 3. frame flange and ledge, from the module
def _module():
    """The module's printed.py and layout.py (they import this file again, under another name)."""
    if str(MODULE_CAD) not in sys.path:
        sys.path.append(str(MODULE_CAD))
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    import layout, printed
    sys.dont_write_bytecode = keep
    assert layout.FLANGE_SCREWS[2] == FS, f"the module's flange 2 screw has moved to {layout.FLANGE_SCREWS[2]}"
    return layout, printed

def frame_flange():
    """Flange 2 and its column, cut out of the fixed deck (screw hole, counterbore, U-shaped lug, chamfer and all),
    with a foot added below the column to clamp to a table."""
    _, printed = _module()
    s = printed.deck() & block(FX, (COL_Y[0], FY1 + 1), (COL_Z0, 140))
    s += block(FOOT_X, (FOOT_Y0, COL_Y[1]), (COL_Z0 - FOOT_T, COL_Z0))
    s = one(s, "frame flange")
    root = [e for e in s.edges().filter_by(Axis.X) if abs(e.center().Y - COL_Y[0]) < 0.1 and abs(e.center().Z - COL_Z0) < 0.01]
    s = s.fillet(2.0, root)
    s += label("T3", 6.5, (5, FOOT_Y0, COL_Z0 - FOOT_T / 2), (0, -1, 0), (1, 0, 0))
    return one(s, "frame flange")

def frame_ledge():
    """The module's ledge under flange 2, with two ears for the cords."""
    layout, printed = _module()
    s = printed.ledge(2)
    for x in ((EAR_X[0], FX[0]), (FX[1], EAR_X[1])):
        s += block(x, EAR_Y, (LEDGE_Z0, FZ[0]))
    g = layout.FREE                                          # the ears must not fill the lug's notch again
    for x0, x1, y0, y1 in layout.LUGS[2]:
        low = y0 - g
        if low - LEDGE_FACE < 0.8:                           # the module's notch leaves a 0.05 skin on the face: open it
            low = LEDGE_FACE - 1
        s -= block((x0 - g, x1 + g), (low, y1 + g), (FZ[0] - LUG_H - 0.2, FZ[0] + 1))
    for x in EAR_HOLE_X:
        s -= cyl_z(CORD_D / 2, LEDGE_Z0 - 1, FZ[0] + 1, x, FS[1])
        for z, d in ((LEDGE_Z0, 1), (FZ[0], -1)):
            s -= Solid.make_cone(CORD_D / 2 + 1, CORD_D / 2, 1, Plane(origin=(x, FS[1], z), z_dir=(0, 0, d)))
    s += label("T3", 7.0, ((EAR_X[0] + FX[0]) / 2, EAR_Y[1], (LEDGE_Z0 + FZ[0]) / 2), (0, 1, 0), (-1, 0, 0))
    return one(s, "frame ledge")

# ------------------------------------------------------------------ spacers (real module parts)
def spacer(length):
    z0 = Z_RING + 10 if length < 5 else Z_LOW + 10
    return one(cyl_z(11.0, z0, z0 + length) - cyl_z(17.1 / 2, z0 - 1, z0 + length + 1), "spacer")

# ------------------------------------------------------------------ vise pads: two the same
def vise_pad():
    """The pad on the +Y side; the other one is this turned half round the neck axis."""
    s = block((-PAD_HALF_H, PAD_HALF_H), (PAD_GAP, PAD_T), PAD_Z)
    cradle = cyl_z(CRADLE_R, PAD_Z[0] - 1, PAD_Z[1] + 1)
    cradle -= cyl_z(CRADLE_R + 1, *RIB_Z) - cyl_z(RIB_R, *RIB_Z)
    s -= cradle
    s = chamfer(s.edges().filter_by(Axis.Z).filter_by(lambda e: e.center().Y > PAD_T - 0.1), 1.0)
    s += label("PAD", 7.0, (PAD_HALF_H, 14, (PAD_Z[0] + PAD_Z[1]) / 2), (1, 0, 0), (0, 0, 1))
    return one(s, "vise pad")

# ------------------------------------------------------------------ torque jaws for the clutch test
def _cavity():
    near = lambda deg: min(abs((deg - c + 180) % 360 - 180) for c in (90, 270)) < 30
    return prism(gt2_points(ROD + 0.15, near, sx=0.9, sd=0.93), ARM_Z[0] - 1, ARM_Z[1] + 1)

def torque_jaw(long):
    w = ARM_SCREW_U + 4.0
    if long:
        s = block((-w, w), (SLIT / 2, ARM_DEEP), ARM_Z) + block((-10.5, 10.5), (SLIT / 2, ARM_MID), ARM_Z)
        s += block((w - 0.01, ARM_R), (SLIT / 2, 10.5), ARM_Z)
        s += cyl_z(8.0, *ARM_Z, ARM_R, 5.5)
        s -= cyl_z(4.0, ARM_Z[0] - 1, ARM_Z[1] + 1, ARM_R, 5.5)
    else:
        s = block((-w, w), (-ARM_DEEP, -SLIT / 2), ARM_Z) + block((-10.5, 10.5), (-ARM_MID, -SLIT / 2), ARM_Z)
    s -= _cavity()
    zc = (ARM_Z[0] + ARM_Z[1]) / 2
    for u in (-ARM_SCREW_U, ARM_SCREW_U):
        s -= cyl_y(M3_CLEAR / 2, -15, 15, u, zc)
    if long:
        s += label("T2 100", 7.0, (55, 5.5, ARM_Z[1]), (0, 0, 1), (1, 0, 0))
    else:
        s += label("2", 6.5, (ARM_SCREW_U, -4.5, ARM_Z[1]), (0, 0, 1), (1, 0, 0))
    return one(s, "torque jaw")

# ------------------------------------------------------------------ bought parts, for the overlap check
def brg6003(z0):
    s = cyl_z(17.5, z0, z0 + 10) - cyl_z(8.5, z0 - 1, z0 + 11)
    s -= Solid.make_cone(8.8, 8.5, 0.3, Plane(origin=(0, 0, z0)))
    s -= Solid.make_cone(8.5, 8.8, 0.3, Plane(origin=(0, 0, z0 + 9.7)))
    return s

def core():
    s = hex_prism(CORE_AF, CORE_Z0, CORE_Z0 + CORE_L)
    return chamfer(s.edges().filter_by(lambda e: abs(e.center().Z - (CORE_Z0 + CORE_L)) < 0.01), 0.3)

def magnet():
    return cyl_z(MAG_D / 2, MAG_Z0, MAG_Z0 + 2.5)

def belt():
    """Half a turn of 160 GT2 round the neck pulley and 25 mm of both strands."""
    z0, z1 = 124.5 - BELT_W / 2, 124.5 + BELT_W / 2
    ro = ROD + BELT_BACK
    ring = cyl_z(ro, z0, z1) - prism(gt2_points(ROD + 0.03, sx=0.93, sd=0.94), z0 - 1, z1 + 1)
    s = ring & block((-20, 20), (0, 20), (z0, z1))
    for x in ((-ro, -ROD - 0.03), (ROD + 0.03, ro)):
        s += block(x, (-25, 0.01), (z0, z1))
    return s

def pinch_screw():
    s = cyl_x(M3_HEAD_D / 2, SEAT_X, SEAT_X + M3_HEAD_H, CY, CZ) + cyl_x(1.5, SEAT_X - SCREW_L, SEAT_X + 0.01, CY, CZ)
    return s

def pinch_insert():
    m = -math.sqrt(HUB_R ** 2 - CY ** 2)
    return cyl_x(INSERT_OD / 2, m, m + INSERT_L, CY, CZ) - cyl_x(1.5, m - 1, m + 7, CY, CZ)

def arm_screws():
    zc = (ARM_Z[0] + ARM_Z[1]) / 2
    out = []
    for u in (-ARM_SCREW_U, ARM_SCREW_U):
        out.append(cyl_y(M3_HEAD_D / 2, ARM_DEEP, ARM_DEEP + 3, u, zc) + cyl_y(1.5, ARM_DEEP - ARM_SCREW_L, ARM_DEEP + 0.01, u, zc))
        out.append(cyl_y(3.1, -ARM_DEEP - 4, -ARM_DEEP, u, zc) - cyl_y(1.5, -20, 0, u, zc))
    return out

def flange_screw():
    return cyl_z(M3_HEAD_D / 2, FZ[1], FZ[1] + 3, *FS) + cyl_z(1.5, FZ[1] - FS_L, FZ[1] + 0.01, *FS)

def frame_insert():
    return cyl_z(INSERT_OD / 2, FZ[0] - INSERT_L, FZ[0], *FS) - cyl_z(1.5, 100, 130, *FS)

# ------------------------------------------------------------------ printed pieces and their print orientation
PIECES = {   # name: (builder, turn to the print orientation, quantity)
    "1-neck-lever":        (neck_lever, Rot(90, 0, 0), 1),
    "2-clutch-pulley":     (clutch_pulley, Rot(0, 0, 0), 1),
    "3-frame-flange":      (frame_flange, Rot(180, 0, 0), 1),
    "4-frame-ledge":       (frame_ledge, Rot(180, 0, 0), 1),
    "5-spacer-1p2":        (lambda: spacer(1.2), Rot(0, 0, 0), 1),
    "6-spacer-10":         (lambda: spacer(10.0), Rot(0, 0, 0), 1),
    "7-vise-pad-x2":       (vise_pad, Rot(-90, 0, 0), 2),
    "8-torque-jaw-long":   (lambda: torque_jaw(True), Rot(0, 0, 0), 1),
    "9-torque-jaw-short":  (lambda: torque_jaw(False), Rot(0, 0, 0), 1),
}

def on_bed(s, turn):
    s = turn * s
    b = s.bounding_box()
    return Pos(-b.center().X, -b.center().Y, -b.min.Z) * s

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "print"
    out.mkdir(exist_ok=True)
    for name, (make, turn, qty) in PIECES.items():
        s = on_bed(make(), turn)
        export_step(s, str(out / f"{name}.step"))
        export_stl(s, str(out / f"{name}.stl"), tolerance=0.02, angular_tolerance=0.15)
        b = s.bounding_box()
        print(f"{name:20s} x{qty}  {b.size.X:6.1f} {b.size.Y:6.1f} {b.size.Z:6.1f}  {s.volume/1000:6.2f} cm3")
