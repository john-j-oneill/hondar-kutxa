"""Drive module of known-spots-only: frame, mecanum wheels, motors, decks, hubs, battery, switch, stubs, signs.

mm. X right, Y forward, Z up, Z = 0 on the TILES. Rear face Y = -197.5. Positions from ../../interfaces.md.
STUB_HALF and STUB_OUT (-25..0) in the environment try another stub half spacing or length.
"""
import os
from math import sin, cos, radians, pi, sqrt

from build123d import Face, Wire, Vector, Solid, Plane, Location, mirror

from robot import neighbours

IN = 25.4

# ---------- holes and fits ----------
M3_CLEAR = 3.4       # assumed: clearance hole for M3
M3_TAP = 2.5         # sourced: drill for an M3 tap; also the extrusion's own holes
INSERT_D, INSERT_L = 4.0, 4.0   # assumed: short M3 heat-set insert, as the arm module
HEX_AF = 5.0         # sourced: REV 5 mm hex
SPACER_ID, SPACER_OD = 6.0, 9.5  # chosen: loose round bore over the 5.77 corners
BOSS_HOLE = 22.5     # motor boss is 22 (sourced): 0.25 each side

# ---------- layout (interfaces.md) ----------
WHEEL_X, WHEEL_Z = 192.5, 38.1
AXLES = {"front": 80.0, "rear": -160.0}
FACE_X = 163.0                  # motor face, and the motor plate's inner face
PLATE_T = 5.4
PX1 = FACE_X + PLATE_T          # 168.4, the plate's outer face
PY0, PY1, PZ0, PZ1 = -197.5, 132.7, 15.0, 76.0
SPLIT_Y = -25.0                 # between the lift's side plate (ends -30) and the sign posts
RAIL_X = 155.5                  # rail centre line
RY0, RY1 = -197.5, 132.5        # rails, 330 long
EXZ = 68.5                      # rails and cross members, Z 61..76
CROSS_Y = {"rear": -190.0, "mid": -92.6, "front": 27.5}
DECK_Z0, DECK_Z1 = 76.0, 78.5
HUB_X, HUB_Y = 106.5, 9.5
HUB_Z0, HUB_Z1 = 78.5, 108.0
BUMP_Y, BUMP_Z = 140.2, 47.0    # stub extrusion centre
STUB_HALF = float(os.environ.get("STUB_HALF", 180))   # computed: 1.414 x 6.5 in - 2.1 in (field.md: basket 6..7 in from each wall)
STUB_OUT = float(os.environ.get("STUB_OUT", 0))       # -25..0: longer noses rest on the barrier at the end of the hang (ruling 5)
assert -25 <= STUB_OUT <= 0
TIP_Y = 214.0 + STUB_OUT
WALL_H = 12.25 * IN             # assumed, as the arm module: field.md gives no wall height
BARRIER_H = 2.0 * IN            # sourced: field.md
BUMPER_END = -238.3             # measured: level with the back of the lift's hooks, ruling 10
RUNG_Y, RUNG_Z, RUNG_UP = -217.3, 177.8, 495.3      # lift/cad: rung centre seated in the hooks at lift 0; its real height
BARRIER_Y = (-233.7, -208.3)    # 1 in thick (field.md, assumed there); face 9 outside the seated rung's centre line
HANG_PITCH = 83.1               # computed from joining.md's 82.8 with the rung 7.3 further back


# ---------- helpers ----------
def box(x0, x1, y0, y1, z0, z1):
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane(origin=(x0, y0, z0), x_dir=(1, 0, 0), z_dir=(0, 0, 1)))


def cyl(p, d, r, h):
    return Solid.make_cylinder(r, h, Plane(origin=Vector(*p), z_dir=Vector(*d).normalized()))


def cylx(x0, x1, y, z, r):
    return cyl((x0, y, z), (1, 0, 0), r, x1 - x0)


def cyly(y0, y1, x, z, r):
    return cyl((x, y0, z), (0, 1, 0), r, y1 - y0)


def cylz(z0, z1, x, y, r):
    return cyl((x, y, z0), (0, 0, 1), r, z1 - z0)


def prism(points, vec):
    return Solid.extrude(Face(Wire.make_polygon([Vector(*p) for p in points], close=True)), Vector(*vec))


def solid(s):
    got = s.solids()
    if len(got) == 1:
        return got[0]
    big = sorted(got, key=lambda q: -q.volume)
    return big[0] if big and all(q.volume < 0.5 for q in big[1:]) else s


def cut(s, *tools):
    for t in tools:
        s = s - t
    return solid(s)


def fuse(s, *more):
    for m in more:
        s = s + m
    return solid(s)


def hexx(x0, x1, y, z, af, a0=0):
    r = af / sqrt(3)
    return prism([(x0, y + r * cos(radians(a0 + 60 * i)), z + r * sin(radians(a0 + 60 * i))) for i in range(6)], (x1 - x0, 0, 0))


def flip(s):
    """The same part on the other side of the robot."""
    return mirror(s, about=Plane.YZ)


PARTS = []


def add(name, kind, s, **kw):
    PARTS.append({"name": name, "kind": kind, "solid": s, **kw})


def bought(name, s, part, basis="sourced", **kw):
    add(name, "bought", s, part=part, basis=basis, **kw)


def printed(name, s, up=(0, 0, 0), walls=4, infill=30, material="PETG", **kw):
    add(name, "printed", s, up=up, walls=walls, infill=infill, material=material, **kw)


def screw(name, at, d, length, head="socket", **kw):
    """M3. at: under the head (countersunk: the top face); d: the way it points."""
    d = Vector(*d).normalized()
    p = Vector(*at)
    s = cyl(tuple(p), tuple(d), 1.5, length)
    if head == "flat":
        s = fuse(s, Solid.make_cone(3.0, 1.5, 1.5, Plane(origin=p, z_dir=d)))
    else:
        r, h = (2.75, 3.0) if head == "socket" else (2.85, 1.65)
        s = fuse(s, cyl(tuple(p - d * h), tuple(d), r, h))
    row = {6: "2800-0003-0006", 8: "2800-0003-0008", 10: "2800-0003-0010", 16: "M51050.030.0016"}.get(length) if head == "socket" else None
    bought(f"screw {name}", s, f"{row + ' ' if row else ''}M3 x {length:g} {head} head", "assumed", **kw)


def nut(name, at, d, along=(1, 0, 0), **kw):
    """M3 nut, near face at `at`, extending along d; two flats parallel to `along` (the slot)."""
    d, u = Vector(*d), Vector(*along)
    v = d.cross(u)
    r = 5.5 / sqrt(3)
    pts = [tuple(Vector(*at) + (u * cos(radians(60 * i)) + v * sin(radians(60 * i))) * r) for i in range(6)]
    bought(f"nut {name}", cut(prism(pts, tuple(d * 2.4)), cyl(tuple(Vector(*at) - d), tuple(d), 1.5, 5)), "REV-41-1126 M3 nut", "assumed", **kw)


def insert(name, at, d, **kw):
    s = cut(cyl(at, d, INSERT_D / 2, INSERT_L), cyl(tuple(Vector(*at) - Vector(*d)), d, 1.5, INSERT_L + 2))
    bought(f"insert {name}", s, "RX-M3Sx4.0 M3 heat-set insert, short", "assumed", **kw)


def ihole(at, d, deeper=0.0):
    d = Vector(*d).normalized()
    a = Vector(*at) - d * 0.01
    s = cyl(tuple(a), tuple(d), INSERT_D / 2, INSERT_L + 0.01)
    return fuse(s, cyl(tuple(a + d * INSERT_L), tuple(d), 1.7, deeper)) if deeper else s


def extrusion(axis, a0, a1, c1, c2):
    """REV 15 mm extrusion (sourced section) along axis "x" (c1, c2 = y, z) or "y" (c1, c2 = x, z)."""
    L = a1 - a0

    def b(u0, u1, v0, v1):     # section coordinates u, v about the centre line
        if axis == "x":
            return box(a0 - 1, a1 + 1, c1 + u0, c1 + u1, c2 + v0, c2 + v1)
        return box(c1 + u0, c1 + u1, a0 - 1, a1 + 1, c2 + v0, c2 + v1)

    s = box(a0, a1, c1 - 7.5, c1 + 7.5, c2 - 7.5, c2 + 7.5) if axis == "x" else box(c1 - 7.5, c1 + 7.5, a0, a1, c2 - 7.5, c2 + 7.5)
    tools = []
    for sg in (-1, 1):
        for w, d0, d1 in ((3.5, -0.1, 1.25), (5.7, 1.2, 4.0), (3.2, 3.9, 5.5)):
            lo, hi = sorted((sg * (7.5 - d0), sg * (7.5 - d1)))
            tools += [b(-w / 2, w / 2, lo, hi), b(lo, hi, -w / 2, w / 2)]
    for u, v in ((0, 0), (5, 5), (5, -5), (-5, 5), (-5, -5)):
        if axis == "x":
            tools.append(cylx(a0 - 1, a1 + 1, c1 + u, c2 + v, M3_TAP / 2))
        else:
            tools.append(cyly(a0 - 1, a1 + 1, c1 + u, c2 + v, M3_TAP / 2))
    return cut(s, *tools)


def al_mass(s):
    return round(s.volume * 2.7 / 1000, 1)


SIDES = ((1, "right"), (-1, "left"))


def sided(s, sx):
    return s if sx > 0 else flip(s)


# =====================================================================================
# Frame: two rails, three cross members screwed through the rails into their end holes
CROSS_SCREWS = [(yc + dy, EXZ + dz) for yc in CROSS_Y.values() for dy, dz in ((-5, -5), (5, 5))]
J3 = [(y, EXZ) for y in (-81, -60, -40)]                       # lift's side plates (interfaces J3)
PLATE_RAIL = {"rear": [-172, -130, -108], "front": [-12, 8, 55, 105]}   # none in -100..-30: the lift's side plate lies there
DECK_RAIL_Y = [-72, 96, 114]
HUB_HOLES = [(dx, dy) for dx in (-44, 44) for dy in (-64, 64)]  # sourced: REV-31-1595 / 1153
POST_Y = [28.0, 126.0]

rail = extrusion("y", RY0, RY1, RAIL_X, EXZ)
for y, z in CROSS_SCREWS:
    rail = cut(rail, cylx(147, 164, y, z, M3_CLEAR / 2))
for dy in (-64, 64):      # match-drilled through the hubs' outer holes and tapped M3
    rail = cut(rail, cylz(71.5, 77, HUB_X + 44, HUB_Y + dy, M3_TAP / 2))
for sx, side in SIDES:
    s = sided(rail, sx)
    bought(f"{side} rail", s, "REV-41-1432, cut to 330", uses=330 / 420, mass_g=al_mass(s))
for name, yc in CROSS_Y.items():
    s = extrusion("x", -148, 148, yc, EXZ)
    bought(f"{name} cross member", s, "REV-41-1432, cut to 296", uses=296 / 420, mass_g=al_mass(s))
    for sx, side in SIDES:
        for i, (dy, dz) in enumerate(((-5, -5), (5, 5))):
            screw(f"cross {name} {side} {i}", (sx * FACE_X, yc + dy, EXZ + dz), (-sx, 0, 0), 20)

# =====================================================================================
# Motor plates, two a side
MOTOR_HOLES = [(16 * cos(radians(a)), 16 * sin(radians(a))) for a in (60, 120, 240, 300)]   # sourced: 32 circle


def plate(y0, y1, axle, rail_y, front):
    s = box(FACE_X, PX1, y0, y1, PZ0, PZ1)
    if not front:     # rear bottom corner chamfered for the barrier at the hang
        s = cut(s, prism([(FACE_X - 1, PY0 - 1, PZ0 - 1), (FACE_X - 1, PY0 + 18, PZ0 - 1), (FACE_X - 1, PY0 - 1, PZ0 + 18)], (PLATE_T + 2, 0, 0)),
                box(FACE_X - 1, PX1 + 1, PY0 - 1, -193.0, PZ0 - 1, 60.0))      # nothing below Z 60 behind Y -193 (ruling 7)
    else:             # stub extrusion: its back on the plate's end, a shelf under it, a web behind
        s = fuse(s, box(148, FACE_X + 0.01, 112, PY1, 35.5, BUMP_Z + 7.0),
                 box(143, PX1, 128, BUMP_Y + 7.5, 35.5, BUMP_Z - 7.5))
        s = cut(s, box(147, PX1 + 1, 100, PY1, BUMP_Z + 7.0, 61.0))     # the stub carrier's tongue passes back through here
        for x in (150, 160):
            s = cut(s, cylz(34, 41, x, BUMP_Y, M3_CLEAR / 2))
    s = cut(s, cylx(FACE_X - 1, PX1 + 1, axle, WHEEL_Z, BOSS_HOLE / 2),
            cylz(PZ0 - 1, WHEEL_Z - 10, FACE_X + 1.7, axle, 1.6))         # hex key to the motor's set screw
    for dy, dz in MOTOR_HOLES:
        s = cut(s, cylx(FACE_X - 1, PX1 + 1, axle + dy, WHEEL_Z + dz, M3_CLEAR / 2))
    for y in rail_y + ([] if front else [p[0] for p in J3]) + [p for p in POST_Y if y0 < p < y1]:
        s = cut(s, cylx(FACE_X - 1, PX1 + 1, y, EXZ, M3_CLEAR / 2))
    for y, z in CROSS_SCREWS:
        if y0 < y < y1:
            s = cut(s, cylx(FACE_X - 1, FACE_X + 3.2, y, z, 3.25))       # pocket for the cross member's screw head
    return s


rear_plate = plate(PY0, SPLIT_Y, AXLES["rear"], PLATE_RAIL["rear"], False)
front_plate = plate(SPLIT_Y, PY1, AXLES["front"], PLATE_RAIL["front"], True)
for sx, side in SIDES:
    for end, s, axle in (("rear", rear_plate, AXLES["rear"]), ("front", front_plate, AXLES["front"])):
        printed(f"{side} motor plate {end}", sided(s, sx), up=(0, 90 * sx, 0), walls=5, infill=50)
        for i, (dy, dz) in enumerate(MOTOR_HOLES):
            screw(f"motor {side} {end} {i}", (sx * PX1, axle + dy, WHEEL_Z + dz), (-sx, 0, 0), 10, "button")
        for i, y in enumerate(PLATE_RAIL[end]):
            screw(f"plate {side} {end} {i}", (sx * PX1, y, EXZ), (-sx, 0, 0), 10, "button")
            nut(f"plate {side} {end} {i}", (sx * (FACE_X - 1.2), y, EXZ), (-sx, 0, 0), (0, 1, 0))

# =====================================================================================
# Motors, stubs, wheels
def motor(y):
    r = 21.8
    s = prism([(53.0, y + r * cos(radians(90 + 60 * i)), WHEEL_Z + r * sin(radians(90 + 60 * i))) for i in range(6)], (FACE_X - 53, 0, 0))
    s = fuse(s, cylx(FACE_X - 0.01, FACE_X + 6, y, WHEEL_Z, 11.0))
    s = cut(s, hexx(FACE_X - 4.2, FACE_X + 6.1, y, WHEEL_Z, 5.06), cylx(FACE_X + 4, FACE_X + 6.1, y, WHEEL_Z, 4.5),
            cylz(WHEEL_Z - 12, WHEEL_Z - 1, FACE_X + 1.7, y, 1.5))
    for i in range(6):
        a = radians(60 * i)
        s = cut(s, cylx(FACE_X - 7, FACE_X + 0.1, y + 16 * cos(a), WHEEL_Z + 16 * sin(a), 1.25))
    return s


def wheel(y):
    """Real envelope and web holes; the rollers are a plain ring."""
    x0, x1 = WHEEL_X - 20.45, WHEEL_X + 20.45
    ring = cut(cylx(x0, x1, y, WHEEL_Z, 38.1), cylx(x0 - 1, x1 + 1, y, WHEEL_Z, 16.5))
    web = cut(cylx(WHEEL_X - 1.2, WHEEL_X + 1.2, y, WHEEL_Z, 16.6), cylx(WHEEL_X - 3, WHEEL_X + 3, y, WHEEL_Z, 4.05))
    for dy, dz in ((8, 0), (-8, 0), (0, 8), (0, -8)):
        web = cut(web, cylx(WHEEL_X - 3, WHEEL_X + 3, y + dy, WHEEL_Z + dz, 1.5))
    return fuse(ring, web)


def adapter(y):
    s = fuse(cylx(WHEEL_X - 4.7, WHEEL_X - 1.2, y, WHEEL_Z, 14.5), cylx(WHEEL_X - 8.5, WHEEL_X - 4.69, y, WHEEL_Z, 4.25),
             cylx(WHEEL_X - 1.21, WHEEL_X + 2.55, y, WHEEL_Z, 4.05))
    s = cut(s, hexx(WHEEL_X - 10, WHEEL_X + 4, y, WHEEL_Z, HEX_AF))
    for dy, dz in ((8, 0), (-8, 0), (0, 8), (0, -8)):
        s = cut(s, cylx(WHEEL_X - 6, WHEEL_X, y + dy, WHEEL_Z + dz, 1.25))
    return s


STUB_X0, STUB_X1 = 159.05, WHEEL_X + 2.55    # 36 long (interfaces)
for sx, side in SIDES:
    for end, y in AXLES.items():
        n = f"{end} {side}"
        hand = "1656" if (end == "front") == (sx > 0) else "1657"
        bought(f"{n} drive motor", sided(motor(y), sx), "REV-41-1600, 4:1 and 5:1 cartridges (18.9:1)")
        stub = cut(hexx(STUB_X0, STUB_X1, y, WHEEL_Z, HEX_AF), cylx(STUB_X1 - 9, STUB_X1 + 1, y, WHEEL_Z, M3_TAP / 2))
        bought(f"{n} hex stub", sided(stub, sx), "REV-41-1347, cut to 36 and end tapped M3", uses=0.5, mass_g=6)
        bought(f"{n} set screw", cylz(WHEEL_Z - 8.5, WHEEL_Z - 2.5, sx * (FACE_X + 1.7), y, 1.5), "M3 x 6 set screw", "assumed")
        printed(f"{n} wheel spacer", sided(cut(cylx(FACE_X + 6.2, WHEEL_X - 8.7, y, WHEEL_Z, SPACER_OD / 2),
                                               cylx(160, 190, y, WHEEL_Z, SPACER_ID / 2)), sx), up=(0, 90, 0), walls=5, infill=40)
        bought(f"{n} wheel", sided(wheel(y), sx), f"REV-45-1655 (REV-41-{hand} wheel)", "sourced")
        bought(f"{n} hex adapter", sided(adapter(y), sx), "REV-45-1655 (hex adapter REV-41-1833, in the box)", mass_g=22, uses=0)
        for i, (dy, dz) in enumerate(((8, 0), (-8, 0), (0, 8), (0, -8))):
            screw(f"wheel {n} {i}", (sx * (WHEEL_X + 1.2), y + dy, WHEEL_Z + dz), (-sx, 0, 0), 6, "button")
        washer = cut(cylx(STUB_X1 + 0.05, STUB_X1 + 0.85, y, WHEEL_Z, 4.5), cylx(STUB_X1 - 1, STUB_X1 + 2, y, WHEEL_Z, 1.6))
        bought(f"{n} washer", sided(washer, sx), "M3 washer, 9 mm outside", "assumed")
        screw(f"wheel end {n}", (sx * (STUB_X1 + 0.85), y, WHEEL_Z), (-sx, 0, 0), 8, "button")

# =====================================================================================
# Decks and hubs
HUB_NAMES = {1: ("Control Hub", "REV-31-1595"), -1: ("Expansion Hub", "REV-31-1153")}
TIES = [(58, 92), (58, 112), (58, -74), (80, -74)]      # |x|, y: each a pair of holes 6 apart in Y


def deck(sx):
    s = box(52, FACE_X, -81.9, 122, DECK_Z0, DECK_Z1)
    s = cut(s, box(51, 52.01, -82, -81, 75, 80))
    for dx, dy in HUB_HOLES:
        x = HUB_X + sx * dx
        s = cut(s, cylz(70, 90, x, HUB_Y + dy, M3_CLEAR / 2))
    for y in DECK_RAIL_Y:
        s = cut(s, cylz(70, 90, RAIL_X, y, M3_CLEAR / 2))
    s = cut(s, cylz(70, 90, 100, CROSS_Y["front"], M3_CLEAR / 2),
            Solid.make_cone(M3_CLEAR / 2, 3.1, 1.4, Plane(origin=(100, CROSS_Y["front"], DECK_Z1 - 1.39), z_dir=(0, 0, 1))))
    for x, y in TIES:
        for d in (-3, 3):
            s = cut(s, cylz(70, 90, x, y + d, 1.75))
    for y in (55, -20):      # lightening, under the hub's middle
        s = cut(s, box(68, 138, y - 18, y + 18, 70, 90))
    return s


def tie(name, x, y, z0, z1):
    """Zip tie through a hole pair 6 apart in Y, under a plate from z0 to z1."""
    s = fuse(box(x - 1.25, x + 1.25, y - 4, y + 4, z1, z1 + 1.1), box(x - 1.25, x + 1.25, y - 3.6, y - 2.4, z0 - 1.1, z1),
             box(x - 1.25, x + 1.25, y + 2.4, y + 3.6, z0 - 1.1, z1), box(x - 1.25, x + 1.25, y - 3.6, y + 3.6, z0 - 1.1, z0))
    bought(name, s, "zip tie, 2.5 mm", "assumed", mass_g=0.3)


def hub(sx):
    cx = sx * HUB_X
    s = box(cx - 51.5, cx + 51.5, HUB_Y - 71.5, HUB_Y + 71.5, HUB_Z0, HUB_Z1)
    for dx, dy in HUB_HOLES:
        hx, hy = cx + dx, HUB_Y + dy
        s = cut(s, box(hx - (8 if dx < 0 else 6), hx + (6 if dx < 0 else 8), hy - (8 if dy < 0 else 6), hy + (6 if dy < 0 else 8),
                       HUB_Z0 + 9.6, HUB_Z1 + 1), cylz(HUB_Z0 - 1, HUB_Z0 + 10, hx, hy, M3_CLEAR / 2))
    return s


for sx, side in SIDES:
    printed(f"{side} deck", sided(deck(sx), sx), walls=4, infill=40)
    name, pn = HUB_NAMES[sx]
    bought(name, hub(sx), pn)
    for i, (dx, dy) in enumerate(HUB_HOLES):
        x, y = sx * HUB_X + dx, HUB_Y + dy
        screw(f"hub {side} {i}", (x, y, HUB_Z0 + 9.6), (0, 0, -1), 16)
        if abs(x) < 100:
            nut(f"hub {side} {i}", (x, y, DECK_Z0), (0, 0, -1), (0, 1, 0))
    for i, y in enumerate(DECK_RAIL_Y):
        screw(f"deck {side} {i}", (sx * RAIL_X, y, DECK_Z1), (0, 0, -1), 8, "button")
        nut(f"deck {side} {i}", (sx * RAIL_X, y, DECK_Z0 - 1.2), (0, 0, -1), (0, 1, 0))
    screw(f"deck cross {side}", (sx * 100, CROSS_Y["front"], DECK_Z1), (0, 0, -1), 8, "flat")
    nut(f"deck cross {side}", (sx * 100, CROSS_Y["front"], DECK_Z0 - 1.2), (0, 0, -1))
    for i, (x, y) in enumerate(TIES):
        tie(f"zip tie {side} {i}", sx * x, y, DECK_Z0, DECK_Z1)

# =====================================================================================
# Battery tray: open to the right, the strap closes it
BX, BY0, BY1, BZ0, BZ1 = 56.75, -193.75, -103.25, 78.0, 101.0
STRAP_Y = -148.0
TRAY_TABS = [(sx * 64, y) for sx in (-1, 1) for y in (CROSS_Y["rear"], -92.6)]


def tray():
    s = box(-60, 60, -196, -101, 76, BZ0)
    s = fuse(s, box(-60, 60, -196, BY0 - 0.5, 77.9, BZ1), box(-60, 60, BY1 + 0.5, -101, 77.9, BZ1),
             box(-60, -58.5, -196, -101, 77.9, 96))
    for x, y in TRAY_TABS:
        sx = 1 if x > 0 else -1
        a, b = sorted((sx * 59.5, sx * 69))
        yy = (-196, -184) if y < -150 else (-101.5, -87)
        s = fuse(s, box(a, b, *yy, 76, 78))
        if y > -150:
            s = fuse(s, box(a, b, -106, -101, 76, 78))
        s = cut(s, cylz(70, 90, x, y, M3_CLEAR / 2),      # countersunk flush, so the battery slides over
                Solid.make_cone(M3_CLEAR / 2, 3.1, 1.4, Plane(origin=(x, y, 76.61), z_dir=(0, 0, 1))))
    s = cut(s, box(-61, -58, -182, -170, 80, 100))                # battery lead, open upward
    for sx in (-1, 1):                                            # strap slots
        a, b = sorted((sx * 56.75, sx * 58.4))
        s = cut(s, box(a, b, STRAP_Y - 11, STRAP_Y + 11, 75, 79))
    return s


printed("battery tray", tray(), walls=3, infill=25)
bought("battery", box(-BX, BX, BY0, BY1, BZ0, BZ1), "REV-31-1302")
strap = fuse(box(-58.3, 58.3, STRAP_Y - 10, STRAP_Y + 10, BZ1, BZ1 + 1.5),
             box(-58.3, -56.75, STRAP_Y - 10, STRAP_Y + 10, 74.5, BZ1 + 0.01),
             box(56.75, 58.3, STRAP_Y - 10, STRAP_Y + 10, 74.5, BZ1 + 0.01),
             box(-58.3, 58.3, STRAP_Y - 10, STRAP_Y + 10, 74.5, 76))
bought("battery strap", strap, "hook and loop strap, 20 x 300", "assumed", mass_g=10)
for i, (x, y) in enumerate(TRAY_TABS):
    screw(f"tray {i}", (x, y, 78), (0, 0, -1), 6, "flat")
    nut(f"tray {i}", (x, y, 74.8), (0, 0, -1))

# =====================================================================================
# Main switch in its wall, rocker to the rear
SWX, SWZ = -132.5, 97.0
PF = -189.0      # panel front face


def switch_wall():
    s = fuse(box(-150, -82, PF, PF + 3, 76, 135), box(-150, -115, -197.5, -182.5, 76, 79),
             box(-161, -149.9, -196, -184, 76, 79), box(-115.1, -105, -196, -184, 76, 79))
    s = cut(s, box(SWX - 13.75, SWX + 13.75, PF - 1, PF + 4, SWZ - 5.3, SWZ + 5.3))   # sourced: 27.5 x 10.6 cutout
    s = cut(s, prism([(x, PF - 0.1, z) for x, z in ((-115, 79), (-104, 79), (-104, 83), (-109.5, 88.5), (-115, 83))], (0, 3.2, 0)))  # ear's screw head
    for x in (-155.5, -110):
        s = cut(s, cylz(70, 90, x, -190, M3_CLEAR / 2))
    return s


def switch():
    s = fuse(box(SWX - 15.1, SWX + 15.1, PF - 2, PF, SWZ - 6.8, SWZ + 6.8),
             box(SWX - 12.4, SWX + 12.4, -197.5, PF - 1.9, SWZ - 4.1, SWZ + 4.1),
             box(SWX - 12.9, SWX + 12.9, PF - 0.01, PF + 19.4, SWZ - 5.15, SWZ + 5.15))
    for x in (-11, -0.2):
        s = fuse(s, box(SWX + x, SWX + x + 0.8, PF + 19.3, PF + 29.6, SWZ - 3.15, SWZ + 3.15))
    return s


printed("switch wall", switch_wall(), walls=4, infill=30)
bought("main switch", switch(), "REV-31-1387", mass_g=30)
bought("label MAIN POWER SWITCH", box(-149, -83, PF - 0.2, PF, 107, 134), "printed sticker, 66 x 27", "assumed", mass_g=0.5)
screw("switch wall 0", (-155.5, -190, 79), (0, 0, -1), 8, "button")
nut("switch wall 0", (-155.5, -190, 74.8), (0, 0, -1), (0, 1, 0))
screw("switch wall 1", (-110, -190, 79), (0, 0, -1), 8, "button")
nut("switch wall 1", (-110, -190, 74.8), (0, 0, -1))

# =====================================================================================
# Stubs: an extrusion each side; a carrier with two slots sets the half spacing and the length
SCREW_OFF = (30.0, 18.0)     # screws this far inboard of the stub axis (swap the carriers for under 163)


def carrier(sx):
    """Right side built; X positions are |x|."""
    inward = 1 if STUB_HALF >= 163 else -1
    xs = [STUB_HALF - inward * o for o in SCREW_OFF]
    x0, x1 = min(xs) - 5, max(xs) + 5
    zt = BUMP_Z + 7.5
    s = box(x0, x1, BUMP_Y - 3.7 + STUB_OUT, TIP_Y - 25, zt, zt + 6)
    s = fuse(s, box(min(x0, STUB_HALF - 8), max(x1, STUB_HALF + 8), TIP_Y - 37, TIP_Y - 25, BUMP_Z - 7, zt + 6))
    # clip the outboard front corner, which would meet a basket corner's wall when the carriers are swapped
    e = TIP_Y - 1 + STUB_HALF
    s = cut(s, prism([(e - 250, 250, 30), (e - 100, 100, 30), (300, 100, 30), (300, 250, 30)], (0, 0, 50)))
    for x in xs:       # slot: the screw stays at Y 140.2 while the carrier moves -25..0; the slot's rear end is the stop
        a, b = BUMP_Y + STUB_OUT, BUMP_Y + 25 + STUB_OUT
        s = cut(s, box(x - M3_CLEAR / 2, x + M3_CLEAR / 2, a, b, zt - 1, zt + 7),
                cylz(zt - 1, zt + 7, x, a, M3_CLEAR / 2), cylz(zt - 1, zt + 7, x, b, M3_CLEAR / 2))
    s = cut(s, ihole((STUB_HALF, TIP_Y - 25, BUMP_Z), (0, -1, 0), 3))
    return sided(s, sx), xs


def nose(sx):
    y0 = TIP_Y - 25
    s = cyly(y0, TIP_Y, STUB_HALF, BUMP_Z, 6.5)
    s = s.fillet(6.0, [max(s.edges(), key=lambda e: e.center().Y)])      # round tip
    s = cut(s, cyly(y0 - 1, y0 + 4.01, STUB_HALF, BUMP_Z, M3_CLEAR / 2), cyly(y0 + 4, TIP_Y + 2, STUB_HALF, BUMP_Z, 3.25))
    return sided(s, sx)


for sx, side in SIDES:
    s = extrusion("x", 52, 195, BUMP_Y, BUMP_Z)
    bought(f"{side} stub extrusion", sided(s, sx), "REV-41-1431, cut to 143", uses=143 / 225, mass_g=al_mass(s))
    for i, x in enumerate((150, 160)):
        screw(f"bumper {side} {i}", (sx * x, BUMP_Y, 35.5), (0, 0, 1), 8, "button")
        nut(f"bumper {side} {i}", (sx * x, BUMP_Y, BUMP_Z - 7.5 + 1.2), (0, 0, 1))
    body, xs = carrier(sx)
    printed(f"{side} stub carrier", body, up=(180, 0, 0), walls=5, infill=50, moves="stubs")
    printed(f"{side} stub nose", nose(sx), up=(90, 0, 0), walls=4, infill=30, material="TPU", moves="stubs", soft=True)
    insert(f"stub {side}", (sx * STUB_HALF, TIP_Y - 25, BUMP_Z), (0, -1, 0), moves="stubs")
    screw(f"stub nose {side}", (sx * STUB_HALF, TIP_Y - 21, BUMP_Z), (0, -1, 0), 8, moves="stubs")
    for i, x in enumerate(xs):
        screw(f"carrier {side} {i}", (sx * x, BUMP_Y, BUMP_Z + 13.5), (0, 0, -1), 10)
        nut(f"carrier {side} {i}", (sx * x, BUMP_Y, BUMP_Z + 7.5 - 1.2), (0, 0, -1))

# =====================================================================================
# Signs: two posts a side, hung on the motor plate's outer face and top edge.
# Red one face, blue the other: turned over top for bottom between matches, the holes still match (ruling 13).
SIGN_Z = (80.0, 143.5)
SIGN_SCREW_Z = (90.0, 133.5)                 # equal about the sign's middle
DIGITS = (-6.0, 36.0, 66.0, 96.0)            # each digit's rear edge; clear of the screws


def post(y):
    pts = [(PX1, 61.5), (PX1 + 3.5, 61.5), (PX1 + 3.5, 79.5), (168.4, 79.5), (168.4, 140), (163, 140), (163, 76.5), (166.5, 76.5), (166.5, 76), (PX1, 76)]
    s = prism([(x, y - 5, z) for x, z in pts], (0, 10, 0))
    s = cut(s, cylx(PX1 - 1, PX1 + 5, y, EXZ, M3_CLEAR / 2))
    for z in SIGN_SCREW_Z:
        s = cut(s, ihole((168.4, y, z), (-1, 0, 0), 1.5))
    return s


def digit(y, x0, x1):
    """A placeholder 0, 2 in high (R403), for the team number."""
    return cut(box(x0, x1, y, y + 26, 86.35, 137.15), box(x0 - 1, x1 + 1, y + 6, y + 20, 92.35, 131.15))


for sx, side in SIDES:
    layers = {"": (168.75, 171.65), " blue face": (168.55, 168.75), " red face": (171.65, 171.85)}
    for face, (x0, x1) in layers.items():
        s = box(x0, x1, -25, 140, *SIGN_Z)
        for y in POST_Y:
            for z in SIGN_SCREW_Z:
                s = cut(s, cylx(160, 180, y, z, M3_CLEAR / 2))
        if face:
            bought(f"{side} sign{face}", sided(s, sx), f"{face.split()[0]} vinyl film", "assumed", mass_g=1)
        else:
            bought(f"{side} sign", sided(s, sx), "56EC59 (6.5 x 2.5 in)", "assumed", uses=0.04, mass_g=12)
    for face, x0 in (("blue", 168.45), ("red", 171.85)):
        for i, y in enumerate(DIGITS):
            bought(f"{side} sign {face} number {i}", sided(digit(y, x0, x0 + 0.1), sx), "white vinyl digit, 2 in (team number)", "assumed", mass_g=0.1)
    for k, y in enumerate(POST_Y):
        printed(f"{side} sign post {k}", sided(post(y), sx), up=(90, 0, 0), walls=4, infill=30)
        screw(f"post {side} {k}", (sx * (PX1 + 3.5), y, EXZ), (-sx, 0, 0), 12, "button")
        nut(f"post {side} {k}", (sx * (FACE_X - 1.2), y, EXZ), (-sx, 0, 0), (0, 1, 0))
        for z in SIGN_SCREW_Z:
            insert(f"sign {side} {k} {z:g}", (sx * 168.4, y, z), (-sx, 0, 0))
            screw(f"sign {side} {k} {z:g}", (sx * 171.95, y, z), (-sx, 0, 0), 8, "button")

# =====================================================================================
# Motor ties (ruling 8): a ring slid onto each motor's far end, with tabs to the frame both ways
def motor_ring(y, y0, y1):
    R = 22.05       # 0.25 round the 43.6 corners
    hole = prism([(50, y + R * cos(radians(90 + 60 * i)), WHEEL_Z + R * sin(radians(90 + 60 * i))) for i in range(6)], (30, 0, 0))
    return box(56, 72, y0, y1, 13, 63), hole


def under(s, y, z0, z1):
    """Two screw holes up into the slot under a cross member (bottom face Z 61), heads sunk in a groove."""
    s = cut(s, box(55, 73, y - 3.25, y + 3.25, z0 - 1, 57))      # right across, so it prints without support
    for x in (60, 68):
        s = cut(s, cylz(z0 - 1, z1 + 1, x, y, M3_CLEAR / 2))
    return s


def front_tie():
    s, hole = motor_ring(AXLES["front"], 57, 103)
    s = fuse(s, box(56, 72, 20, 58, 49, 61),                       # under the front cross member
             box(56, 72, 101, BUMP_Y - 7.5, 39.5, BUMP_Z + 7.5),   # against the stub extrusion's back
             box(56, 72, 126, BUMP_Y + 7.5, BUMP_Z + 7.5, BUMP_Z + 11.5))  # and on top of it
    s = under(cut(s, hole), CROSS_Y["front"], 49, 61)
    for x in (60, 68):
        s = cut(s, cylz(50, 62, x, BUMP_Y, M3_CLEAR / 2))
    return s


def rear_tie():
    s, hole = motor_ring(AXLES["rear"], -182.5, -137)
    s = fuse(s, box(56, 72, -194.5, -182, 49, 61), box(56, 72, -138, -85.1, 49, 61))
    s = cut(s, hole)
    return under(under(s, CROSS_Y["rear"], 49, 61), CROSS_Y["mid"], 49, 61)


for sx, side in SIDES:
    printed(f"{side} front motor tie", sided(front_tie(), sx), up=(0, 90 * sx, 0), walls=5, infill=50)
    printed(f"{side} rear motor tie", sided(rear_tie(), sx), up=(0, 90 * sx, 0), walls=5, infill=50)
    for x in (60, 68):
        for nm, y in (("front", CROSS_Y["front"]), ("mid", CROSS_Y["mid"]), ("rear", CROSS_Y["rear"])):
            screw(f"tie {side} {nm} {x}", (sx * x, y, 57), (0, 0, 1), 8)
            nut(f"tie {side} {nm} {x}", (sx * x, y, 62.2), (0, 0, 1))
        screw(f"tie {side} stub {x}", (sx * x, BUMP_Y, BUMP_Z + 11.5), (0, 0, -1), 8, "button")
        nut(f"tie {side} stub {x}", (sx * x, BUMP_Y, BUMP_Z + 7.5 - 1.2), (0, 0, -1))


# Rear bumpers (ruling 10): TPU on the rear cross member, above the barrier, reaching past the hooks
def bumper():
    s = box(120, 145, BUMPER_END, PY0, 61, 76)
    for x in (126, 138.5):
        s = cut(s, cyly(BUMPER_END - 1, -202.5, x, EXZ, 3.25), cyly(-203, PY0 + 1, x, EXZ, M3_CLEAR / 2))
    return s


for sx, side in SIDES:
    printed(f"{side} rear bumper", sided(bumper(), sx), up=(-90, 0, 0), walls=4, infill=40, material="TPU", soft=True)
    for x in (126, 138.5):
        screw(f"bumper rear {side} {x:g}", (sx * x, -202.5, EXZ), (0, 1, 0), 10)
        nut(f"bumper rear {side} {x:g}", (sx * x, PY0 + 1.2, EXZ), (0, 1, 0))

# =====================================================================================
# Front ballast (ruling 6), off by default: up to four 1/4 x 1.5 in steel flat bars, 90 long, a side
for sx, side in SIDES:
    bar = box(53, 143, BUMP_Y + 7.5 - 38.1, BUMP_Y + 7.5, BUMP_Z - 7.5 - 25.4, BUMP_Z - 7.5)
    for x in (78, 120):
        bar = cut(bar, cylz(0, 45, x, BUMP_Y, M3_CLEAR / 2))
        screw(f"ballast {side} {x}", (sx * x, BUMP_Y, BUMP_Z - 7.5 - 25.4), (0, 0, 1), 30, "button", poses=["ballast"])
        nut(f"ballast {side} {x}", (sx * x, BUMP_Y, BUMP_Z - 7.5 + 1.2), (0, 0, 1), poses=["ballast"])
    bought(f"{side} ballast, four steel bars", sided(bar, sx), "steel flat bar 1/4 x 1.5 in, 4 x 90", "assumed", mass_g=680, poses=["ballast"])

# =====================================================================================
# Field and checks. Every pose but "drive" is only for this module's own check.
def field(name, s, poses):
    add(name, "field", s, poses=poses)


def check(name, s, poses):
    add(name, "ball", s, poses=poses)


POSES = {"drive": {}, "wall": {}, "barrier": {}, "basket_corner": {}, "floor_sample": {}, "battery_out": {}, "reach": {},
         "stubs_short": {"stubs": Location((0, -25 - STUB_OUT, 0))}, "ballast": {}, "hang_start": {}, "hang_end": {}}

field("TILES", box(-420, 420, -300, 520, -10, 0), [k for k in POSES if not k.startswith("hang")])
# the hang, seen from the robot: rung at RUNG_Z above the lift's zero; hang_end turns the world about it
DROP = RUNG_Z - RUNG_UP
turn = Location((0, RUNG_Y, RUNG_Z)) * Location((0, 0, 0), (HANG_PITCH, 0, 0)) * Location((0, -RUNG_Y, -RUNG_Z))
barrier = box(-400, 400, *BARRIER_Y, DROP, DROP + BARRIER_H)
tiles = box(-420, 420, -420, 300, DROP - 10, DROP)
field("barrier, hang start", box(-400, 400, *BARRIER_Y, 0, BARRIER_H), ["hang_start"])
field("TILES, hang start", box(-420, 420, -300, 520, -10, 0), ["hang_start"])
field("barrier, hang end", turn * barrier, ["hang_end"])
field("TILES, hang end", turn * tiles, ["hang_end"])
field("field wall at the OBSERVATION ZONE", box(-400, 400, TIP_Y, TIP_Y + 25, 0, WALL_H), ["wall"])
field("barrier below the CHAMBER", box(-400, 400, TIP_Y, TIP_Y + IN, 0, BARRIER_H), ["barrier"])
# corner: two walls at 45 degrees. The nose's 6 mm rounding meets such a wall 3 beyond the tip line.
CY = TIP_Y - 5.5 + 6 * sqrt(2) + STUB_HALF
for sx, side in SIDES:
    w = prism([(0, CY, 0), (sx * 320, CY - 320, 0), (sx * 320, CY - 320 + 35, 0), (0, CY + 35, 0)], (0, 0, WALL_H))
    field(f"basket corner wall {side}", w, ["basket_corner"])

# floor SAMPLE lying lengthwise, 22 either way sideways, driven through the front opening as far as the bulkhead
check("floor SAMPLE path", box(-41, 41, -81, 300, 0.01, 1.5 * IN), ["floor_sample"])
for sx, side in SIDES:
    for end, y in AXLES.items():
        check(f"motor plug space {end} {side}", cylx(*sorted((sx * 41.05, sx * 52.95)), y, WHEEL_Z, 19), ["floor_sample", "reach"])
    check(f"hub motor plugs {side}", box(*sorted((sx * 65, sx * 148)), HUB_Y + 45, HUB_Y + 70, HUB_Z1 + 0.01, 121), ["reach"])
    check(f"hub sensor plugs {side}", box(*sorted((sx * 65, sx * 148)), HUB_Y - 62, HUB_Y - 48, HUB_Z1 + 0.01, 121), ["reach"])
    check(f"hand above hub {side}", box(*sorted((sx * 62, sx * 150)), HUB_Y - 45, HUB_Y + 71, 121.5, 200), ["reach"])
# Control Hub's side ports (USB, HDMI) face right: plug them with the right sign off
check("finger at the switch", box(SWX - 12, SWX + 12, -300, -197.6, 88, 106), ["reach"])
check("battery sliding out to the right", box(BX + 0.01, BX + 230, BY0, BY1, BZ0 + 0.01, BZ1 - 0.01), ["battery_out"])

PARTS += neighbours(__file__, "lift", "arm")

OK = [
    ("floor SAMPLE path", "arm: *", "the arm rests where its jaws take the SAMPLE; its own poses check that"),
    ("battery strap", "battery sliding out to the right", "the strap comes off first"),
    ("screw motor *", "* drive motor", "screw in the motor's tapped hole"),
    ("screw wheel *", "* hex adapter", "screw in the adapter's tapped hole"),
    ("screw wheel end *", "* hex stub", "screw in the stub's tapped end"),
    ("screw cross *", "* cross member", "screw tapped into the extrusion's end hole"),
    ("screw hub *", "* rail", "screw tapped into the rail, drilled through the hub's hole"),
]
