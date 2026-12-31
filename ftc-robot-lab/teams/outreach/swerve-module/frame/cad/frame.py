"""The printed frame: sizes and the three printed parts. Millimetres. x right, y back, z up; z = 0 on the floor.

The robot is W square. Module k sits in a corner, turned k quarter turns: 0 front left, 1 front right, 2 back right,
3 back left. Side k joins module k to module k+1 (0 front, 1 right, 2 back, 3 left). One side part, used four times.
"Module frame" below = the coordinates of the module's own CAD (x, y inward from the robot's outer corner).
Everything about the seats comes from the module's layout.py and printed.ledge(i)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODULE_CAD = HERE.parents[1] / "designs" / "ring-drive-axis-sensor" / "cad"
sys.dont_write_bytecode = True
sys.path.insert(0, str(MODULE_CAD))     # first: scripts/ has a layout.py of its own
from build123d import Box, Cylinder, Location, Plane, Pos, Rot, Solid

import layout as L
import printed as MP

# ================================================================ sizes
W = 400.0                  # chosen: see cad.md. Limit 432.2 (S1); the side part is W - 156 long, bed 256
NECK = 100.0               # sourced: S4, each module's square
G = 0.2                    # assumed: air between a module's 99.9 face and the frame
F0 = NECK + G              # the faces of the frame toward a module
T_WALL = 12.0              # side wall, a box: 4 perimeters outside, 15 % infill (strength.py counts only the skins)
Z0, ZW = 15.0, 118.0       # sourced: S6 (15 off the floor); top of the wall = top of the ledges
BH = 6.0                   # end plate (the arm along a module's x face)
BH_Y, THICK_Y = 12.0, 106.2   # the end plate along the y face is this thick, and its top edge 6 wider, from the wall
                              # to d = THICK_Y: that carries a lift by one wall
CHORD = 12.0               # thickness of its top edge, z CH0 to CH1
CH0, CH1 = 100.0, 124.0
ARM_Z = 78.0               # underside of an arm at its tip
A_END = F0                 # arm along the module's x face ends here (butts on the other arm)
B_END = F0 + CHORD         # arm along the module's y face
# corner key (bow tie + L plate), in the module frame at the inner corner
KX = F0 + CHORD / 2        # middle of the arm along the x face
KEY_W, KEY_E, KEY_D, KEY_F = 5.0, 9.0, 6.0, 3.0   # H key: waist, end blocks, depth each side of the joint, block depth
KEY_Z = (106.0, ZW)
SLOP_SIDE, SLOP_PULL = 0.15, 0.10  # assumed, test with the key coupon: flanks and ends; the two shoulders that bear
PLATE_Z = (ZW, CH1)
KEY_SCREWS = [(KX, F0 - 10.7), (F0 - 11.2, F0 + CHORD / 2)]
# M3 pattern on the inside of the wall: columns from the side's middle, rows in z
GRID_X = (-64.0, -32.0, 0.0, 32.0, 64.0)
GRID_Z = (23.5, 67.5, 111.5)          # 88 apart: the hubs' holes are 88 x 128 (sourced)
SERVO_HUB = (76.2, 38.1)              # sourced: allowed_parts.csv, its hole spacing
SH_HOLES = [(dx * SERVO_HUB[0] / 2, GRID_Z[1] + dz * SERVO_HUB[1] / 2) for dx in (-1, 1) for dz in (-1, 1)]
RECESS = 1.0               # each insert sits this far under the wall's face, so kit screw lengths stop short of its end
FIN_Y = (1.2, 4.2)                    # zip-tie fin on top of the wall, at the outer edge: cables run inboard of it
FIN_Z = (ZW, 128.0)
ARM_FIN = (F0 + 9.0, F0 + CHORD)      # zip-tie fin on each arm's top, at the edge away from the module
ARM_FIN_Z = (CH1, 134.0)
ARM_FIN_D = ((16.0, 84.0), (16.0, 83.0))   # along the arm (x face, y face): stops short of the corner key's plate
ARM_WIN = (25.0, 50.0, 76.0)
LID_Z = (148.5, 150.5)                # finger guard over a module: its highest part is 145.8 (module CAD)
INSERT_D, INSERT_DEEP = L.INSERT_D, L.INSERT_DEEP
M3_CLEAR, M3_CBORE = L.M3_CLEAR, L.M3_CBORE

# battery cradle, in side 3's own frame (x along the side from the back, y inward from the robot's edge)
BAT = (113.5, 23.0, 90.5)             # sourced: REV-31-1302 maximum, along, thick, tall
BAT_X = (165.0, 165.0 + BAT[0])       # pack; its lead leaves the low-x end
CR_BACK = (T_WALL, T_WALL + 4.0)
BAT_Y = (CR_BACK[1] + 0.25, CR_BACK[1] + 0.25 + BAT[1])
CR_FRONT = (BAT_Y[1] + 0.25, BAT_Y[1] + 3.25)
BAT_Z = (17.0, 17.0 + BAT[2])
FINGER_X = (240.0, 256.0)
FINGER_T = 4.5
FINGER_ROOT = 40.0
HOOK = 2.5
CR_SCREWS = [(x, GRID_Z[1]) for x in (200.0, 264.0)]      # grid columns 0 and +64, middle row: at the pack's middle
LIPS = (180.0, 252.0)                 # two tabs resting on the wall's top
SW_X = (113.0, 149.0)                 # switch bay
SW_FRONT = (55.0, 58.0)
SW_ZA, SW_TILT, SW_LEN = 96.0, 40.0, 26.0    # the switch panel: starts at z, leans back so the rocker faces up and inward
SW_CUT = (27.5, 10.6)                 # sourced: product page cutout (measure; print a test piece)
SW_X0 = sum(SW_X) / 2
_s, _c = math.sin(math.radians(SW_TILT)), math.cos(math.radians(SW_TILT))
SW_C = (SW_X0, SW_FRONT[1] - _s * SW_LEN / 2, SW_ZA + _c * SW_LEN / 2)    # middle of the cutout, on the panel's face


# bumper: four identical TPU corner pieces that meet mid-side; sizes in module 0's frame (see cad.md)
TEAM_NUMBER = ""           # digits of the team number, "" = none yet: model.py then draws no number
BU_T = 16.0                # sourced: S1, 432.2 allowed, 400 + 2 x 16
BU_GAP = 0.2               # assumed: air behind its back face
BU_Z = (72.0, 128.0)       # backed at the corner by the module's deck wall (z 84.5 to 114.5); finger guard starts at 130
BU_END = W / 2 - 0.2       # each leg stops here: 0.4 between two pieces
BU_PEGS = (W / 2 - 80.0, W / 2 - 16.0)     # from the corner: fin windows 1 and 3 of each half (i = 0, 2, 3, 5)
PEG_HALF, BARB_HALF = 2.3, 3.5             # assumed: neck and barb half widths in the 5 wide window; test the coupon
PEG_CATCH, PEG_TIP = 4.4, 6.3              # y of the barb's flat face (the fin's back is 4.2) and of the tip
WINDOW_Z = ZW + 1.0


def T(k):
    """Module frame (or side 0's frame) to corner (side) k."""
    return [Location(), Pos(W, 0, 0) * Rot(0, 0, 90), Pos(W, W, 0) * Rot(0, 0, 180), Pos(0, W, 0) * Rot(0, 0, 270)][k]


def block(x, y, z):
    return Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0])


def prism(pts, axis, a0, a1):
    """Polygon in the other two axes, from a0 to a1 along axis."""
    from build123d import Polyline, extrude, make_face
    p3 = {"x": lambda u, v: (a0, u, v), "y": lambda u, v: (u, a0, v), "z": lambda u, v: (u, v, a0)}[axis]
    d = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[axis]
    return extrude(make_face(Polyline(*[p3(u, v) for u, v in pts], close=True)), amount=a1 - a0, dir=d)


def cyly(r, y0, y1, x, z):
    return Solid.make_cylinder(r, y1 - y0, Plane(origin=(x, y0, z), z_dir=(0, 1, 0)))


def cylx(r, x0, x1, y, z):
    return Solid.make_cylinder(r, x1 - x0, Plane(origin=(x0, y, z), z_dir=(1, 0, 0)))


def cylz(r, z0, z1, x, y):
    return Solid.make_cylinder(r, z1 - z0, Plane(origin=(x, y, z0)))


def one(s, name):
    solids = sorted(s.solids(), key=lambda q: -q.volume)
    assert solids and (len(solids) == 1 or solids[1].volume < 0.05), f"{name}: {[round(q.volume, 1) for q in solids[:6]]} {[tuple(round(v, 1) for v in tuple(q.center())) for q in solids[:6]]}"
    return solids[0]


# ================================================================ seats: the module's own ledges
def seat_voids(i):
    """The notches and the insert hole of ledge i: its bounding block less the module's own ledge."""
    s = MP.ledge(i)
    b = s.bounding_box()
    return block((b.min.X, b.max.X), (b.min.Y, b.max.Y), (b.min.Z, b.max.Z)) - s


# ================================================================ the arm along a module's face
def arm(face, end, bh=BH, wide=CHORD):
    """face "x": along the module's x = 100 face (side k's end A). "y": along its y = 100 face (side k-1's end B).
    d runs from the robot's edge inward; the plate is bh thick away from the module, its top edge CHORD thick."""
    ax = "x" if face == "x" else "y"
    rise = (ARM_Z - Z0) / (F0 - 6 - T_WALL)
    prof = [(0, Z0), (T_WALL, Z0), (F0 - 6, ARM_Z), (end, ARM_Z + rise * (end - F0 + 6)), (end, CH1), (0, CH1)]
    s = prism(prof, ax, F0, F0 + bh)
    s += _chord(face, end, bh, wide)
    # one window, its top a 14 mm bridge
    win = [(20, 42), (20, 72), (37, 89), (40, 92), (43, 89), (59, 73)]
    s -= prism(win, ax, F0 - 1, F0 + BH_Y + 1)
    return s


def _chord(face, end, bh, wide):
    """The thick top edge, with a 45 degree underside."""
    pts = [(F0, CH0 - 6), (F0 + bh, CH0 - 6), (F0 + wide, CH0), (F0 + wide, CH1), (F0, CH1)]
    return prism(pts, "y", T_WALL, end) if face == "x" else prism(pts, "x", T_WALL, end)


def arm_fin(face):
    """Fin on the arm's top with zip-tie windows, the same shape as the wall's."""
    lo, hi = ARM_FIN_D[0 if face == "x" else 1]
    z0, z1 = ARM_FIN_Z
    if face == "x":
        s = block(ARM_FIN, (lo, hi), (z0 - 0.1, z1))
        for d in ARM_WIN:
            s -= prism([(d - 2.5, z0 + 1.0), (d + 2.5, z0 + 1.0), (d + 2.5, z0 + 5.0), (d, z0 + 7.5), (d - 2.5, z0 + 5.0)],
                       "x", ARM_FIN[0] - 1, ARM_FIN[1] + 1)
    else:
        s = block((lo, hi), ARM_FIN, (z0 - 0.1, z1))
        for d in ARM_WIN:
            s -= prism([(d - 2.5, z0 + 1.0), (d + 2.5, z0 + 1.0), (d + 2.5, z0 + 5.0), (d, z0 + 7.5), (d - 2.5, z0 + 5.0)],
                       "y", ARM_FIN[0] - 1, ARM_FIN[1] + 1)
    return s


def ledge0_hook():
    """Ledge 0 sits between the module's flange column and its servo ledge: reached from the x = 100 arm along the
    robot's edge, under the servo ledge, then straight up. The module still lifts straight out."""
    post = prism([(64.15, 75.0), (70.75, 69.0), (70.75, ZW), (64.15, ZW)], "y", 0, 16.0)
    web = prism([(70.75, 69.0), (F0 + 0.1, 42.0), (F0 + 0.1, 87.0), (70.75, 87.0)], "y", 0, 6.8)
    low = prism([(70.75, 48.0), (F0 + 0.1, 22.0), (F0 + 0.1, 66.0), (70.75, 66.0)], "y", 0, 16.0)
    neck = block((70.0, 71.0), (0, 16.0), (66.0, 75.0))
    brace = prism([(70.7, 87.0 - 0.05), (75.75, 87.0 - 0.05), (70.7, 92.0)], "y", 0, 6.8)   # 5 x 5, post to web
    s = post + web + low + neck + brace
    return s + MP.ledge(0)


def gusset(face, i):
    """45 degree support under ledge i, which stands 8 out from the frame's face into the module's square."""
    b = MP.ledge(i).bounding_box()
    pts = [(92.0, L.LEDGE_Z[0] + 0.05), (F0 + 0.1, L.LEDGE_Z[0] + 0.05), (F0 + 0.1, L.LEDGE_Z[0] - 8.3)]
    if face == "x":
        return prism(pts, "y", b.min.Y, b.max.Y)
    return prism(pts, "x", b.min.X, b.max.X)


def _h(we, ww, ys, ye):
    """Outline of the H key (or its groove) about the joint: waist half width ww to |y| = ys, ends we to |y| = ye."""
    return [(KX - we, F0 - ye), (KX + we, F0 - ye), (KX + we, F0 - ys), (KX + ww, F0 - ys), (KX + ww, F0 + ys),
            (KX + we, F0 + ys), (KX + we, F0 + ye), (KX - we, F0 + ye), (KX - we, F0 + ys), (KX - ww, F0 + ys),
            (KX - ww, F0 - ys), (KX - we, F0 - ys)]


def key_slot(face):
    """The half of the H groove in one arm: square shoulders, open to the top."""
    s = prism(_h(KEY_E / 2 + SLOP_SIDE, KEY_W / 2 + SLOP_SIDE, KEY_D - KEY_F - SLOP_PULL, KEY_D + SLOP_SIDE),
              "z", KEY_Z[0], CH1 + 1)
    return s & block((KX - 10, KX + 10), (F0, F0 + 10) if face == "y" else (F0 - 10, F0), (0, 200))


PLATE = [((F0, F0 + CHORD), (F0 - 15.0, F0 + CHORD)), ((F0 - 16.0, F0 + CHORD), (F0, F0 + CHORD))]   # the L, in x, y


def plate_recess(face):
    (x, y) = PLATE[0] if face == "x" else PLATE[1]
    return block((x[0] - G, x[1] + G), (y[0] - G, y[1] + G), (PLATE_Z[0], CH1 + 1))


def drop(r, a, d, length):
    """The roof of a level round hole: two 45 degree flanks, so it prints without support."""
    k = r / 2 ** 0.5
    x, y, z = a
    if abs(d[1]):
        lo, hi = sorted((y, y + d[1] * length))
        return prism([(x - k, z + k), (x, z + 2 * k), (x + k, z + k)], "y", lo, hi)
    lo, hi = sorted((x, x + d[0] * length))
    return prism([(y - k, z + k), (y, z + 2 * k), (y + k, z + k)], "x", lo, hi)


def insert_hole(mouth, d, recess=0.0):
    p = Plane(origin=mouth, z_dir=d)
    s = Solid.make_cylinder(INSERT_D / 2, INSERT_DEEP + recess, p) + Solid.make_cone(INSERT_D / 2 + 0.3, INSERT_D / 2, 0.3, p)
    if recess:
        s += Solid.make_cylinder(2.6, recess, p)
    if abs(d[2]) < 0.5:
        s += drop(INSERT_D / 2, mouth, d, INSERT_DEEP + recess)
        if recess:
            s += drop(2.6, mouth, d, recess)
    return s


def arm_A():
    s = arm("x", A_END)
    s += ledge0_hook() + MP.ledge(1) + gusset("x", 1)
    s -= seat_voids(0) + seat_voids(1)
    s -= key_slot("x") + plate_recess("x")
    s -= insert_hole((*KEY_SCREWS[0], ZW), (0, 0, -1))
    return s + arm_fin("x")


def arm_B():
    s = arm("y", B_END)
    s += arm("y", B_END, BH_Y, CHORD + 6.0) & block((T_WALL - 0.1, THICK_Y), (F0, F0 + CHORD + 6.0), (0, CH1))
    s += MP.ledge(2) + MP.ledge(3) + gusset("y", 2) + gusset("y", 3)
    s -= seat_voids(2) + seat_voids(3)
    s -= key_slot("y") + plate_recess("y")
    s -= insert_hole((*KEY_SCREWS[1], ZW), (0, 0, -1))
    return s + arm_fin("y")


def grid_points():
    """(x, z) of every M3 point on a side's wall, side frame."""
    return [(W / 2 + dx, z) for dx in GRID_X for z in GRID_Z] + [(W / 2 + dx, z) for dx, z in SH_HOLES]


def side():
    """Side 0 in place: wall, fin, module 0's x arm (end A) and module 1's y arm (end B)."""
    wall = block((F0, W - F0), (0, T_WALL), (Z0, ZW))
    fin = block((F0 + CHORD + 4, W - F0 - CHORD - 4), FIN_Y, (ZW - 0.1, FIN_Z[1]))
    s = wall + fin + arm_A() + (T(1) * arm_B())
    for i in range(6):                                           # zip-tie windows through the fin
        x = W / 2 - 80 + 32 * i
        s -= prism([(x - 2.5, ZW + 1.0), (x + 2.5, ZW + 1.0), (x + 2.5, ZW + 5.0), (x, ZW + 7.5), (x - 2.5, ZW + 5.0)],
                   "y", FIN_Y[0] - 1, FIN_Y[1] + 0.01)
    for x, z in grid_points():
        s -= insert_hole((x, T_WALL, z), (0, -1, 0), RECESS)
    return one(s.clean(), "side")


def corner_key():
    """Module-0 corner: an H key across the butt joint and an L plate over both arms, one screw into each."""
    (x0, y0), (x1, y1) = PLATE
    s = block(x0, y0, PLATE_Z) + block(x1, y1, PLATE_Z)
    s += prism(_h(KEY_E / 2, KEY_W / 2, KEY_D - KEY_F, KEY_D), "z", KEY_Z[0] + 0.3, PLATE_Z[0] + 0.01)
    for x, y in KEY_SCREWS:
        s -= cylz(M3_CLEAR / 2, 100, 140, x, y) + cylz(M3_CBORE / 2, CH1 - 3.2, 140, x, y)
    return one(s.clean(), "corner key")


# ================================================================ battery and switch holder (side 3's frame)
def cradle(open_finger=False):
    z_floor, z_front = (Z0, BAT_Z[0]), 55.0
    x0, x1 = BAT_X[0] - 2.4, BAT_X[1] + 2.65
    s = block((SW_X[0], x1), (CR_BACK[0], CR_BACK[1]), (Z0, 80.0))                       # back plate
    for x in LIPS:      # two tabs rest on the wall's top: the printed shape carries the weight, two screws hold it in
        s += block((x - 5, x + 5), CR_BACK, (79.9, ZW + 7.0))
        y1 = CR_BACK[0]                       # 1 mm rests flat; the rest rises at 40 degrees, so it prints unsupported
        s += prism([(y1 + 0.05, ZW), (y1 - 1.0, ZW), (6.2, ZW + 4.0), (6.2, ZW + 7.0), (y1 + 0.05, ZW + 7.0)],
                   "x", x - 3, x + 3)
    s += block((SW_X[0], x1), (CR_BACK[0], CR_FRONT[1]), z_floor)                        # floor
    s += block((x0, x1), CR_FRONT, (Z0, z_front))                                        # front
    s += block((SW_X[1] - 0.1, x0 + 0.1), SW_FRONT, (Z0, z_front))                       # fuse bay front
    s += block((SW_X[1] - 0.1, x0 + 0.1), (CR_FRONT[1] - 3, SW_FRONT[1]), z_floor)
    s += block((x0, BAT_X[0] - 0.25), (CR_BACK[0], CR_FRONT[1]), (Z0, z_front))          # ends
    s += block((BAT_X[1] + 0.25, x1), (CR_BACK[0], CR_FRONT[1]), (Z0, z_front))
    s += block((x0 - 0.1, x0 + 2.1), (CR_FRONT[0], SW_FRONT[1]), (Z0, z_front))
    # snap finger: a tongue of the front wall, free above FINGER_ROOT, with a flat catch over the pack
    fx0, fx1 = FINGER_X
    s -= block((fx0 - 1.2, fx0), (CR_FRONT[0] - 1, CR_FRONT[1] + 1), (FINGER_ROOT, z_front + 1))
    s -= block((fx1, fx1 + 1.2), (CR_FRONT[0] - 1, CR_FRONT[1] + 1), (FINGER_ROOT, z_front + 1))
    zc = BAT_Z[1] + 0.3
    f = block(FINGER_X, (CR_FRONT[0], CR_FRONT[0] + FINGER_T), (z_front - 0.1, zc + 9))
    f += prism([(CR_FRONT[0] + 0.01, zc), (CR_FRONT[0] - 0.25 - HOOK, zc), (CR_FRONT[0] - 0.25 - HOOK, zc + 1.5),
                (CR_FRONT[0] + 0.01, zc + 6.0)], "x", fx0, fx1)
    f += block(FINGER_X, (CR_FRONT[0], CR_FRONT[0] + FINGER_T), (FINGER_ROOT, z_front))
    if open_finger:   # bent about its root until the catch clears the pack
        a = math.degrees(math.atan((HOOK + 0.3) / (zc - FINGER_ROOT)))
        s -= block(FINGER_X, (CR_FRONT[0] - 0.1, CR_FRONT[1] + 2), (FINGER_ROOT, z_front + 1))
        f = Pos(0, CR_FRONT[0], FINGER_ROOT) * Rot(-a, 0, 0) * Pos(0, -CR_FRONT[0], -FINGER_ROOT) * f
    s += f
    # switch bay: two cheeks, a front wall and the leaning panel with the switch in it
    yb, zb = SW_FRONT[1] - _s * SW_LEN, SW_ZA + _c * SW_LEN
    side_view = [(CR_BACK[0], Z0), (SW_FRONT[1], Z0), (SW_FRONT[1], SW_ZA), (yb, zb), (CR_BACK[0], zb)]
    for a0 in (SW_X[0], SW_X[1] - 2.4):
        s += prism(side_view, "x", a0, a0 + 2.4)
    s += block(SW_X, SW_FRONT, (Z0, SW_ZA))
    t = 3.0          # sourced: the bracket's panel is 3 thick
    s += prism([(SW_FRONT[1], SW_ZA), (yb, zb), (yb - t * _c, zb - t * _s), (SW_FRONT[1] - t * _c, SW_ZA - t * _s)],
               "x", *SW_X)
    s -= Pos(*SW_C) * Rot(SW_TILT, 0, 0) * Pos(0, -2, 0) * Box(SW_CUT[0], 8, SW_CUT[1])
    # ways for the leads, both cheeks
    s -= block((SW_X[1] - 4, SW_X[1] + 1), (CR_BACK[1], 34.0), (40.0, zb + 1))
    s -= block((SW_X[0] - 1, SW_X[0] + 4), (CR_BACK[1], 34.0), (40.0, zb + 1))
    # countersunk screws into the wall's pattern, heads flush with the pocket face
    for x, z in CR_SCREWS:
        s -= cyly(M3_CLEAR / 2, CR_BACK[0] - 1, CR_BACK[1] + 1, x, z)
        s -= Solid.make_cone(M3_CLEAR / 2, 3.4, 1.71, Plane(origin=(x, CR_BACK[1] - 1.7, z), z_dir=(0, 1, 0)))
        s -= cyly(3.4, CR_BACK[1], CR_BACK[1] + 0.3, x, z)
    return one(s.clean(), "cradle")


# ================================================================ finger guard over a module (module-0 frame)
def lid():
    """A slotted roof over the module, resting on the two arm fins, held by one zip tie through each tab and fin."""
    z0, z1 = LID_Z
    out = ARM_FIN[1] + 2.4
    s = block((0, out), (0, out), (z0, z1))
    for i in range(12):                                   # slots 5 wide: see in, no finger
        y = 7.0 + 8.0 * i
        for xa, xb in ((5.0, 47.0), (52.0, 94.0)):
            s -= block((xa, xb), (y, y + 5.0), (z0 - 1, z1 + 1))
    s += block((0, 1.6), (0, out), (130.0, z0 + 0.1))     # skirts on the two outer edges
    s += block((0, 100.0), (0, 1.6), (130.0, z0 + 0.1))
    d = ARM_WIN[1]
    for face in "xy":
        def b(a, across, z):
            return block(across, a, z) if face == "x" else block(a, across, z)
        s += b((d - 9, d + 9), (ARM_FIN[0], out), (ARM_FIN_Z[1], z0 + 0.1))          # sits on the fin
        tab = b((d - 9, d + 9), (ARM_FIN[1] + 0.2, out), (CH1 + 0.5, ARM_FIN_Z[1] + 0.1))
        tab -= b((d - 2.5, d + 2.5), (ARM_FIN[1] - 1, out + 1), (CH1 + 1.0, CH1 + 7.0))
        s += tab
    return one(s.clean(), "lid")


# ================================================================ bumper (module-0 frame: corner at 0, 0)
def bumper_profile():
    """(r, z): r = how far out from the frame's face. Chamfer below (prints unsupported), rounded above."""
    z0, z1 = BU_Z
    r0, t, R = BU_GAP, BU_T, 7.0
    arc = [(t - R + R * math.cos(a), z1 - R + R * math.sin(a)) for a in (math.radians(9 * i) for i in range(11))]

    def seam(z):      # a shallow "stitched" groove along the face
        return [(t, z - 1.0), (t - 0.9, z), (t, z + 1.0)]
    return [(r0, z0), (t - 6.0, z0), (t, z0 + 6.0)] + seam(z0 + 9.0) + seam(z1 - 9.0) + arc + [(r0, z1)]


def peg(at):
    """A barbed tongue on the leg along y = 0, pointing into the frame (+y) through the fin window at x = at."""
    z = WINDOW_Z
    def hexa(w, top):
        return [(at, z + 0.2), (at + w, z + 0.2 + w), (at + w, z + top - w * 0.4), (at + 0.3, z + top + 0.6),
                (at - 0.3, z + top + 0.6), (at - w, z + top - w * 0.4), (at - w, z + 0.2 + w)]
    neck = prism(hexa(PEG_HALF, 5.0), "y", -BU_GAP - 0.6, PEG_CATCH + 0.01)
    head = prism([(at, z + 0.2), (at + BARB_HALF, z + 0.2 + BARB_HALF), (at + BARB_HALF, z + 5.0),
                  (at + 1.8, z + 6.0), (at - 1.8, z + 6.0), (at - BARB_HALF, z + 5.0),
                  (at - BARB_HALF, z + 0.2 + BARB_HALF)], "y", PEG_CATCH, PEG_TIP)
    plan = prism([(at - BARB_HALF, PEG_CATCH), (at + BARB_HALF, PEG_CATCH), (at + BARB_HALF, PEG_CATCH + 0.3),
                  (at + 1.6, PEG_TIP), (at - 1.6, PEG_TIP), (at - BARB_HALF, PEG_CATCH + 0.3)], "z", z - 1, z + 8)
    return neck + (head & plan)


def bumper(end=BU_END, pegs=BU_PEGS):
    """One corner piece: a quarter turn of the section round the corner, a straight leg each way."""
    from build123d import Axis, Polyline, make_face, revolve
    prof = bumper_profile()
    face = make_face(Polyline(*[(-r, 0, z) for r, z in prof], close=True))
    s = revolve(face, axis=Axis.Z, revolution_arc=90)
    a = prism([(-r, z) for r, z in prof], "x", 0, end)
    a -= prism([(end - 1.0, -BU_T - 0.1), (end + 0.1, -BU_T - 0.1), (end + 0.1, -BU_T + 1.0)], "z", 0, 200)
    for x in pegs:
        a += peg(x)
    b = a.mirror(Plane(origin=(0, 0, 0), z_dir=(1, -1, 0)))
    return one((s + a + b).clean(), "bumper")
