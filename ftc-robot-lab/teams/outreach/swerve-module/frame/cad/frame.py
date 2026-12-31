"""The printed frame: sizes and the three printed parts. Millimetres. x right, y back, z up; z = 0 on the floor.

The robot is W square. Module k sits in a corner, turned k quarter turns: 0 front left, 1 front right, 2 back right,
3 back left. Side k joins module k to module k+1 (0 front, 1 right, 2 back, 3 left). One side part, used four times.
"Module frame" below = the coordinates of the module's own CAD (x, y inward from the robot's outer corner).
Everything about the seats comes from the module's layout.py and printed.ledge(i)."""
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
BH = 6.0                   # end plate (the arm along a module's face)
CHORD = 12.0               # thickness of its top edge, z CH0 to CH1
CH0, CH1 = 100.0, 124.0
ARM_Z = 78.0               # underside of an arm at its tip
A_END = F0                 # arm along the module's x face ends here (butts on the other arm)
B_END = F0 + CHORD         # arm along the module's y face
# corner key (bow tie + L plate), in the module frame at the inner corner
KX = F0 + CHORD / 2        # middle of the arm along the x face
KEY_W0, KEY_W1, KEY_D = 5.0, 8.4, 6.0      # waist, ends, depth each side of the joint
KEY_Z = (106.0, ZW)
DOVE = 0.2                 # measured: sliding dovetail, a side
PLATE_Z = (ZW, CH1)
KEY_SCREWS = [(KX, F0 - 10.7), (F0 - 11.2, F0 + CHORD / 2)]
# M3 pattern on the inside of the wall: columns from the side's middle, rows in z
GRID_X = (-64.0, -32.0, 0.0, 32.0, 64.0)
GRID_Z = (23.5, 67.5, 111.5)          # 88 apart: the hubs' holes are 88 x 128 (sourced)
SERVO_HUB = (76.2, 38.1)              # sourced: allowed_parts.csv, its hole spacing
SH_HOLES = [(dx * SERVO_HUB[0] / 2, GRID_Z[1] + dz * SERVO_HUB[1] / 2) for dx in (-1, 1) for dz in (-1, 1)]
RECESS = 1.0               # each insert sits this far under the wall's face, so kit screw lengths stop short of its end
CHORD_HOLES = (45.0, 75.0)            # d of two more M3 points on each arm's top edge
CHORD_Z = 111.0
FIN_Y = (9.0, T_WALL)                 # zip-tie fin on top of the wall
FIN_Z = (ZW, 128.0)
INSERT_D, INSERT_DEEP = L.INSERT_D, L.INSERT_DEEP
M3_CLEAR, M3_CBORE = L.M3_CLEAR, L.M3_CBORE

# battery cradle, in side 2's own frame (x along the side, y inward from the robot's edge)
BAT = (113.5, 23.0, 90.5)             # sourced: REV-31-1302 maximum, along, thick, tall
BAT_X = (163.0, 163.0 + BAT[0])       # pack; its lead leaves the low-x end
CR_BACK = (T_WALL, T_WALL + 4.0)
BAT_Y = (CR_BACK[1] + 0.25, CR_BACK[1] + 0.25 + BAT[1])
CR_FRONT = (BAT_Y[1] + 0.25, BAT_Y[1] + 3.25)
BAT_Z = (17.0, 17.0 + BAT[2])
FINGER_X = (234.0, 250.0)
FINGER_ROOT = 40.0
HOOK = 1.6
CR_SCREWS = [(x, z) for x in (168.0, 264.0) for z in (GRID_Z[0], GRID_Z[2])]       # grid columns -32 and +64
HOOKS = (W / 2 - 16.0, W / 2 + 48.0)    # two of the fin's windows
SW_X = (113.0, 153.0)                 # switch bay, outside
SW_PANEL = (55.0, 58.0)               # its front wall, back far enough for the leads to turn;, 3 thick as the bracket (sourced)
SW_CUT = (27.5, 10.6)                 # sourced: product page cutout (measure; print a test piece)
SW_C = (133.0, 92.0)                  # middle of the cutout, x and z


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
def arm(face, end):
    """face "x": along the module's x = 100 face (side k's end A). "y": along its y = 100 face (side k-1's end B).
    d runs from the robot's edge inward; the plate is BH thick away from the module, its top edge CHORD thick."""
    ax = "x" if face == "x" else "y"
    rise = (ARM_Z - Z0) / (F0 - 6 - T_WALL)
    prof = [(0, Z0), (T_WALL, Z0), (F0 - 6, ARM_Z), (end, ARM_Z + rise * (end - F0 + 6)), (end, CH1), (0, CH1)]
    s = prism(prof, ax, F0, F0 + BH)
    s += _chord(face, end)
    # one window, its top a 14 mm bridge
    win = [(20, 42), (20, 72), (37, 89), (43, 89), (59, 73)]
    s -= prism(win, ax, F0 - 1, F0 + BH + 1)
    return s


def _chord(face, end):
    """The thick top edge, with a 45 degree underside."""
    pts = [(F0, CH0 - 6), (F0 + BH, CH0 - 6), (F0 + CHORD, CH0), (F0 + CHORD, CH1), (F0, CH1)]
    return prism(pts, "y", T_WALL, end) if face == "x" else prism(pts, "x", T_WALL, end)


def ledge0_hook():
    """Ledge 0 sits between the module's flange column and its servo ledge: reached from the x = 100 arm along the
    robot's edge, under the servo ledge, then straight up. The module still lifts straight out."""
    post = prism([(64.15, 75.0), (70.75, 69.0), (70.75, ZW), (64.15, ZW)], "y", 0, 16.0)
    web = prism([(70.75, 69.0), (F0 + 0.1, 42.0), (F0 + 0.1, 87.0), (70.75, 87.0)], "y", 0, 6.8)
    low = prism([(70.75, 48.0), (F0 + 0.1, 22.0), (F0 + 0.1, 66.0), (70.75, 66.0)], "y", 0, 16.0)
    neck = block((70.0, 71.0), (0, 16.0), (66.0, 75.0))
    s = post + web + low + neck
    return s + MP.ledge(0)


def gusset(face, i):
    """45 degree support under ledge i, which stands 8 out from the frame's face into the module's square."""
    b = MP.ledge(i).bounding_box()
    pts = [(92.0, L.LEDGE_Z[0] + 0.05), (F0 + 0.1, L.LEDGE_Z[0] + 0.05), (F0 + 0.1, L.LEDGE_Z[0] - 8.3)]
    if face == "x":
        return prism(pts, "y", b.min.Y, b.max.Y)
    return prism(pts, "x", b.min.X, b.max.X)


def key_slot(face, grow=DOVE):
    """The half of the bow-tie groove in one arm."""
    s = 1 if face == "y" else -1
    w0, w1 = KEY_W0 / 2 + grow, KEY_W1 / 2 + grow
    return prism([(KX - w0, F0 - s * 0.3), (KX + w0, F0 - s * 0.3), (KX + w1, F0 + s * (KEY_D + grow)),
                  (KX - w1, F0 + s * (KEY_D + grow))], "z", KEY_Z[0], CH1 + 1)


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
    for d in CHORD_HOLES:
        s -= insert_hole((F0 + CHORD, d, CHORD_Z), (-1, 0, 0))
    return s


def arm_B():
    s = arm("y", B_END)
    s += MP.ledge(2) + MP.ledge(3) + gusset("y", 2) + gusset("y", 3)
    s -= seat_voids(2) + seat_voids(3)
    s -= key_slot("y") + plate_recess("y")
    s -= insert_hole((*KEY_SCREWS[1], ZW), (0, 0, -1))
    for d in CHORD_HOLES:
        s -= insert_hole((d, F0 + CHORD, CHORD_Z), (0, -1, 0))
    return s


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
    """Module-0 corner: a bow tie across the butt joint and an L plate over both arms, one screw into each."""
    (x0, y0), (x1, y1) = PLATE
    s = block(x0, y0, PLATE_Z) + block(x1, y1, PLATE_Z)
    w0, w1 = KEY_W0 / 2, KEY_W1 / 2
    s += prism([(KX - w1, F0 - KEY_D), (KX + w1, F0 - KEY_D), (KX + w0, F0), (KX + w1, F0 + KEY_D),
                (KX - w1, F0 + KEY_D), (KX - w0, F0)], "z", KEY_Z[0] + 0.3, PLATE_Z[0] + 0.01)
    for x, y in KEY_SCREWS:
        s -= cylz(M3_CLEAR / 2, 100, 140, x, y) + cylz(M3_CBORE / 2, CH1 - 3.2, 140, x, y)
    return one(s.clean(), "corner key")


# ================================================================ battery and switch holder (side 2's frame)
def cradle(open_finger=False):
    z_floor, z_front = (Z0, BAT_Z[0]), 55.0
    x0, x1 = BAT_X[0] - 2.65, BAT_X[1] + 2.65
    s = block((x0, x1), (CR_BACK[0], CR_BACK[1]), (Z0, 80.0))                            # back plate
    for x, z in CR_SCREWS:                                                               # posts up to the top screws
        if z > 80:
            s += block((x - 6, x + 6), CR_BACK, (79.9, z + 5.5))
    for x in HOOKS:   # a tongue into a window of the wall's fin: the printed shape carries the weight, screws hold it in
        s += block((x - 4, x + 4), CR_BACK, (79.9, ZW + 5.0))
        y0, y1 = FIN_Y[0] + 0.2, CR_BACK[0] + 0.05                  # underside sloped, so it prints
        s += prism([(y1, ZW + 1.15), (y0, ZW + 3.0), (y0, ZW + 4.8), (y1, ZW + 4.8)], "x", x - 2.3, x + 2.3)
    s += block((x0, x1), (CR_BACK[0], CR_FRONT[1]), z_floor)                             # floor
    s += block((x0, x1), CR_FRONT, (Z0, z_front))                                        # front
    s += block((x0, BAT_X[0] - 0.25), (CR_BACK[0], CR_FRONT[1]), (Z0, z_front))          # ends
    s += block((BAT_X[1] + 0.25, x1), (CR_BACK[0], CR_FRONT[1]), (Z0, z_front))
    # snap finger: a tongue of the front wall, free above FINGER_ROOT, with a flat catch over the pack
    fx0, fx1 = FINGER_X
    s -= block((fx0 - 1.2, fx0), (CR_FRONT[0] - 1, CR_FRONT[1] + 1), (FINGER_ROOT, z_front + 1))
    s -= block((fx1, fx1 + 1.2), (CR_FRONT[0] - 1, CR_FRONT[1] + 1), (FINGER_ROOT, z_front + 1))
    back = 3.0 if open_finger else 0.0
    zc = BAT_Z[1] + 0.3
    f = block(FINGER_X, CR_FRONT, (z_front - 0.1, zc + 8))
    f += prism([(CR_FRONT[0] + 0.01, zc), (CR_FRONT[0] - 0.25 - HOOK, zc), (CR_FRONT[0] - 0.25 - HOOK, zc + 1.5),
                (CR_FRONT[0] + 0.01, zc + 4.5)], "x", fx0, fx1)
    if open_finger:   # bent about its root until the catch clears the pack
        import math
        a = math.degrees(math.atan(back / (zc - FINGER_ROOT)))
        tongue = (s & block(FINGER_X, CR_FRONT, (FINGER_ROOT, z_front))) + f
        s -= block(FINGER_X, CR_FRONT, (FINGER_ROOT, z_front + 1))
        f = Pos(0, CR_FRONT[0], FINGER_ROOT) * Rot(-a, 0, 0) * Pos(0, -CR_FRONT[0], -FINGER_ROOT) * tongue
    s += f
    # switch bay: two cheeks and a front wall holding the switch, on a floor
    sx0, sx1 = SW_X
    s += block((sx0, sx1), (CR_BACK[0], SW_PANEL[1]), z_floor)
    s += block((sx0, sx0 + 2.4), (CR_BACK[0], SW_PANEL[1]), (Z0, 108.0))
    s += block((sx1 - 2.4, sx1), (CR_BACK[0], SW_PANEL[1]), (Z0, 108.0))
    s += block((sx0, sx1), SW_PANEL, (Z0, 108.0))
    s += block((sx1 - 0.1, x0 + 0.1), (CR_BACK[0], CR_BACK[1]), (Z0, 80.0))             # joins the two
    s += block((sx1 - 0.1, x0 + 0.1), (CR_BACK[0], CR_FRONT[1]), z_floor)
    s -= block((SW_C[0] - SW_CUT[0] / 2, SW_C[0] + SW_CUT[0] / 2), (SW_PANEL[0] - 1, SW_PANEL[1] + 1),
               (SW_C[1] - SW_CUT[1] / 2, SW_C[1] + SW_CUT[1] / 2))
    # ways for the leads: the bay's inner cheek (to the pack), its outer cheek (out to the hub)
    s -= block((sx1 - 4, sx1 + 1), (CR_BACK[0] - 1, 34.0), (40.0, 108.1))
    s -= block((sx0 - 1, sx0 + 4), (CR_BACK[0] - 1, 34.0), (40.0, 108.1))
    # countersunk screws into the wall's pattern, heads flush with the pocket face
    for x, z in CR_SCREWS:
        s -= cyly(M3_CLEAR / 2, CR_BACK[0] - 1, CR_BACK[1] + 1, x, z)
        s -= Solid.make_cone(M3_CLEAR / 2, 3.4, 1.71, Plane(origin=(x, CR_BACK[1] - 1.7, z), z_dir=(0, 1, 0)))
        s -= cyly(3.4, CR_BACK[1], CR_BACK[1] + 0.3, x, z)
        if z < z_front:                                    # the hex key's way to the lower screws, through the front
            s -= cyly(3.6, CR_FRONT[0] - 1, CR_FRONT[1] + 1, x, z) + drop(3.6, (x, CR_FRONT[0] - 1, z), (0, 1, 0), 5)
    return one(s.clean(), "cradle")
