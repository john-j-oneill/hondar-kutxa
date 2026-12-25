"""Arm, wrist and claw of known-spots-only, from the slide carriages' cross plate to the jaws.

mm. X right, Y forward, Z up, Z = 0 on the TILES. Y = 0 is the concept layout's x = 0 (chassis rear face at Y = -197.5).
All parts are built in one reference state: lift 0, arm level (pointing forward), wrist straight, jaws closed.
Poses then move them.
"""
from math import sin, cos, tan, radians, degrees, atan2, acos, pi, hypot, sqrt

from build123d import Face, Wire, Vector, Solid, Plane, Location

IN = 25.4

# ---------- holes and fits (mm) ----------
M3_CLEAR = 3.4       # assumed: printed or drilled clearance hole for M3
M4_CLEAR = 4.4       # assumed
INSERT_D = 4.0       # assumed: hole for an M3 heat-set insert (check the insert's sheet)
INSERT_L = 4.0       # assumed: short M3 insert
HEX_AF = 5.0         # sourced: REV 5 mm hex shaft
HEX_BORE = 5.1       # assumed: printed hex bore on the shaft, 0.05 each side
BEARING_SEAT = 9.1   # sourced (REV-41-1317 seat) for the 9 mm REV through-bore bearing
PIVOT_CLEAR = 3.3    # assumed: printed part turning on an M3 screw
SERVO_WINDOW = 0.2   # assumed: each side of the servo case

# ---------- the robot round the mechanism ----------
AXIS_Y = 3.5 * IN - 7.775 * IN          # computed: lift pulley axis, u = 3.5 (concept)
AXIS_Z = 6.0 * IN                       # assumed: pulley axis height (concept: slides based 6 up)
SLIDE_X = 6.0 * IN                      # assumed: rail-stack centre line, as the concept layout
FACE_Y = AXIS_Y - 24.0                  # sourced: carriage top plate is 24 behind the pulley axis (3210-0004-0004)
PLATE_T = 3.175                         # sourced: 1/8 in 6061 (SpeedyMetals-2406)
PLATE_REAR = FACE_Y - PLATE_T
PLATE_Z0, PLATE_Z1 = 175.0, 408.0       # computed: round the two carriage brackets
CARRIAGE_Z = (AXIS_Z + 48, AXIS_Z + 240)  # sourced: bracket centres, lift 0

# ---------- kinematics ----------
PIVOT_Y = 5.0 * IN - 7.775 * IN         # concept: arm pivot at u = 5
PIVOT_Z = 10.5 * IN                     # concept: pivot height at lift 0
ARM = 276.0                             # computed: pivot to wrist axis, so the level claw is at u = 15.3 (concept)
WRIST_TO_GRIP = 72.0                    # computed: wrist axis to claw centre (wrist servo clears the jaw gears)
WY, WZ = PIVOT_Y + ARM, PIVOT_Z         # wrist axis, reference
CY, CZ = WY + WRIST_TO_GRIP, PIVOT_Z    # claw centre, reference
TH = 46.58                              # concept: working angle for WALL and CHAMBER
FLOOR_TH = -41.0                        # computed: claw on the TILES with lift near 0
BASKET_TH = 55.0                        # computed (concept: set on the field)
WRIST = 46.58                           # the two wrist end stops, relative to the arm
JAW_OPEN = 18.6                         # computed: 2.5 in between the pads (concept)

# ---------- drive ----------
P25 = 6.35                              # sourced: #25 pitch
R10, R40 = 10.28, 40.45                 # sourced: pitch radii
LINKS = 54
_k = ((2 * LINKS - 50) + sqrt((2 * LINKS - 50) ** 2 - 8 * (30 ** 2 / pi ** 2) / 1)) / 8
CC = _k * P25                           # computed: centre distance for 54 links, 10T and 40T (86.8)
DRIVE_Y = AXIS_Y - 1.3                  # chosen
DRIVE_Z = PIVOT_Z + sqrt(CC ** 2 - (PIVOT_Y - DRIVE_Y) ** 2)
SPR_X = 19.0                            # sprocket tooth plane
RC0, RC1 = 28.5, 34.5                   # right cheek
LC0, LC1 = -20.0, -14.0                 # left cheek

# ---------- claw (claw frame: origin claw centre, y nose, z up when level) ----------
SAMPLE_W, SAMPLE_L = 1.5 * IN, 3.5 * IN  # sourced: manual 9.7.1
GRIP = 17.5                             # pad inner face at the commanded close: 1.55 past each face, to load the pads through the gear play
JPX, JPY = 12.0, -45.0                  # jaw pivots; gears m1.5 x 16 teeth, centres 24
GEAR_Z0, GEAR_Z1 = -24.0, -17.0
PAD_Z = 17.0
LIP_Z = 45.5                            # lip underside: 13 over a SAMPLE picked AIM low
PAD_FACE = 0.8                          # 1/32 in neoprene glued on each pad (BULK-RS-NHS40-218); GRIP is its face
AIM = 12.0                              # the claw is aimed this far toward the lip end: +/-13 along the SAMPLE
LIP_X = 13.2                            # lip tip: the CLIP is 25.4 wide (manual 9.7.2)
CLAW_TIP = -27.0                        # claw servo spline tip height
BASE_Z0, BASE_Z1 = CLAW_TIP - 14.3, -35.0


# ---------- helpers ----------
def box(x0, x1, y0, y1, z0, z1):
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane(origin=(x0, y0, z0), x_dir=(1, 0, 0), z_dir=(0, 0, 1)))


def cyl(p, d, r, h):
    d = Vector(*d).normalized()
    return Solid.make_cylinder(r, h, Plane(origin=Vector(*p), z_dir=d))


def cylx(x0, x1, y, z, r):
    return cyl((x0, y, z), (1, 0, 0), r, x1 - x0)


def cylz(z0, z1, x, y, r):
    return cyl((x, y, z0), (0, 0, 1), r, z1 - z0)


def cyly(y0, y1, x, z, r):
    return cyl((x, y0, z), (0, 1, 0), r, y1 - y0)


def prism(points, vec):
    f = Face(Wire.make_polygon([Vector(*p) for p in points], close=True))
    return Solid.extrude(f, Vector(*vec))


def prism_x(yz, x0, x1):
    return prism([(x0, y, z) for y, z in yz], (x1 - x0, 0, 0))


def prism_z(xy, z0, z1):
    return prism([(x, y, z0) for x, y in xy], (0, 0, z1 - z0))


def cut(s, *tools):
    for t in tools:
        s = s - t
    return solid(s)


def fuse(s, *more):
    for m in more:
        s = s + m
    return solid(s)


def solid(s):
    got = s.solids()
    if len(got) == 1:
        return got[0]
    big = sorted(got, key=lambda q: -q.volume)
    if big and all(q.volume < 0.5 for q in big[1:]):
        return big[0]
    return s


def circle(cy, cz, r, n=48, a0=0, a1=360):
    return [(cy + r * cos(radians(a0 + (a1 - a0) * i / n)), cz + r * sin(radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + (0 if a1 - a0 >= 360 else 1))]


def hull(pts):
    pts = sorted(set((round(a, 5), round(b, 5)) for a, b in pts))
    def half(seq):
        h = []
        for p in seq:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h[:-1]
    return half(pts) + half(pts[::-1])


def hexpts(cy, cz, af, a0=0):
    r = af / sqrt(3)
    return [(cy + r * cos(radians(a0 + 60 * i)), cz + r * sin(radians(a0 + 60 * i))) for i in range(6)]


def hexx(x0, x1, y, z, af, a0=0):
    return prism_x(hexpts(y, z, af, a0), x0, x1)


PARTS = []


def add(name, kind, s, **kw):
    p = {"name": name, "kind": kind, "solid": s, **kw}
    PARTS.append(p)
    return p


# part names start with the price row (intothedeep/prices.csv), so the robot's parts list merges and prices them
SCREW_ROWS = {(3, 6): "2800-0003-0006", (3, 8): "2800-0003-0008", (3, 10): "2800-0003-0010", (3, 14): "M07000.030.0014",
              (3, 16): "M51050.030.0016", (4, 5): "2800-0004-0005", (4, 12): "2800-0004-0012"}


def bought(name, s, part, moves=None, basis="sourced", **kw):
    return add(name, "bought", s, part=part, basis=basis, moves=moves, **kw)


def printed(name, s, moves, up=(0, 0, 0), walls=4, infill=30, material="PETG"):
    return add(name, "printed", s, moves=moves, up=up, walls=walls, infill=infill, material=material)


def field(name, s, moves=None, **kw):
    return add(name, "field", s, moves=moves, **kw)


def screw(name, at, d, length, moves, size=3.0, head=5.5, hh=3.0):
    """at: under the head; d: the way the screw points."""
    d = Vector(*d).normalized()
    s = fuse(cyl(at, tuple(d), size / 2, length), cyl(tuple(Vector(*at) - d * hh), tuple(d), head / 2, hh))
    bought(f"screw {name}", s, f"{SCREW_ROWS[(int(size), int(length))]} M{size:g} x {length:g} socket head", moves, "assumed")


def nut(name, at, d, moves):
    """M3 nut, its near face at `at`, extending along d (x, y or z unit vector)."""
    d = Vector(*d)
    u = Vector(0, 1, 0) if abs(d.Y) < 0.1 else Vector(1, 0, 0)
    v = d.cross(u)
    r = 5.5 / sqrt(3)
    pts = [tuple(Vector(*at) + (u * cos(radians(60 * i)) + v * sin(radians(60 * i))) * r) for i in range(6)]
    s = cut(prism(pts, tuple(d * 2.4)), cyl(tuple(Vector(*at) - d), tuple(d), 1.5, 5))
    bought(f"nut {name}", s, "REV-41-1126 M3 nut", moves, "assumed")


def insert(name, at, d, moves):
    """M3 heat-set insert, its mouth at `at`, going in along d."""
    s = cut(cyl(at, d, INSERT_D / 2, INSERT_L), cyl(tuple(Vector(*at) - Vector(*d)), d, 1.5, INSERT_L + 2))
    bought(f"insert {name}", s, "RX-M3Sx4.0 M3 short insert", moves, "assumed")


def ihole(at, d, deeper=0.0):
    """The hole an insert goes in, plus room for the screw tip beyond it."""
    d = Vector(*d).normalized()
    a = Vector(*at) - d * 0.01
    s = cyl(tuple(a), tuple(d), INSERT_D / 2, INSERT_L + 0.01)
    if deeper:
        s = fuse(s, cyl(tuple(a + d * INSERT_L), tuple(d), 1.7, deeper))
    return s


# =====================================================================================
# Cross plate (ours: cut from the 1/8 in plate)
def cross_plate():
    s = box(-152.4, 152.4, PLATE_REAR, FACE_Y, PLATE_Z0, PLATE_Z1)
    for sx in (-1, 1):      # lightening windows between the carriage screws and the arm cheeks
        x0, x1 = sorted((sx * 50, sx * 118))
        s = cut(s, box(x0, x1, PLATE_REAR - 1, FACE_Y + 1, 232, 388))
    for sx in (-1, 1):      # M4 to the carriage brackets
        for cz in CARRIAGE_Z:
            for dz in (-8, 8):
                s = cut(s, cyly(PLATE_REAR - 1, FACE_Y + 1, sx * (SLIDE_X - 8), cz + dz, M4_CLEAR / 2))
    for x, z in CHEEK_SCREWS:
        s = cut(s, cyly(PLATE_REAR - 1, FACE_Y + 1, x, z, M3_CLEAR / 2))
    for x, z in TIE_HOLES:
        s = cut(s, cyly(PLATE_REAR - 1, FACE_Y + 1, x, z, 2.0))
    for x0, x1, z0, z1 in SLOTS:
        s = cut(s, box(x0, x1, PLATE_REAR - 1, FACE_Y + 1, z0, z1))
    return s


# the lift's hang hook tabs (J8) and latch tab (J9): robot/lift/cad/cad.md, "Slots in the cross plate"
SLOTS = [(-77.9, -74.5, 178.0, 189.0), (74.5, 77.9, 178.0, 189.0), (-126.7, -123.3, 197.5, 214.5)]


CHEEK_SCREWS = [(24.3, 252), (24.3, 361), (-9.8, 252), (-9.8, 361)]
# the last pair takes the moving tie of the arm's cable loop (lift 0 Z 300), by the left edge
TIE_HOLES = [(-34, 290), (-42, 290), (-34, 340), (-42, 340), (-34, 200), (-42, 200), (-147, 300), (-139, 300)]

bought("cross plate", cross_plate(), "SpeedyMetals-2406 1/8 in 6061", "lift", "computed", mass_g=425,
       uses=round(304.8 * (PLATE_Z1 - PLATE_Z0) / 304.8 ** 2, 2))       # share of a 12 x 12 in sheet
for sx, side in ((-1, "left"), (1, "right")):
    for k, cz in enumerate(CARRIAGE_Z):
        for dz in (-8, 8):
            screw(f"carriage {side} {k} {dz:+d}", (sx * (SLIDE_X - 8), PLATE_REAR, cz + dz), (0, 1, 0), 5, "lift", 4.0, 7.0, 4.0)

# =====================================================================================
# Cheeks: each is a side wall going forward from the cross plate, with a flange screwed from behind
FR = FACE_Y + 7.0       # flange front face


def flange(x0, x1, z, sx):
    f = box(x0, x1, FACE_Y, FR, z - 9, z + 9)
    return f


def bearing_seat(s, outer_x, inward, y, z):
    """Plain through seat; the bearing's flange sits on the outer face."""
    return cut(s, cylx(*sorted((outer_x - inward, outer_x + inward * 7)), y, z, BEARING_SEAT / 2))


def rev_bearing(name, outer_x, inward, y, z, moves):
    face = outer_x - inward * 2.0
    s = fuse(cylx(*sorted((face, outer_x)), y, z, 6.5), cylx(*sorted((outer_x, outer_x + inward * 3.0)), y, z, 4.5))
    s = cut(s, hexx(min(face, outer_x + inward * 3) - 1, max(face, outer_x + inward * 3) + 1, y, z, HEX_AF))
    bought(f"bearing {name}", s, "REV-41-1326", moves)


def cheek_outline(low):
    pts = [(FACE_Y, 243), (FACE_Y, 370)]
    pts += circle(DRIVE_Y, DRIVE_Z, 16, 16, 90, 0)
    pts += circle(PIVOT_Y, PIVOT_Z, 13, 16, 60, -90)
    pts += [(FACE_Y + 20, low)]
    return hull(pts)


# sensor under the arm at its home angle -TH
ad = (cos(radians(-TH)), sin(radians(-TH)))           # along the arm, (y, z)
an = (sin(radians(-TH)), -cos(radians(-TH)))          # below it
HUB_H = 12.5
SW_R = 39.6             # middle of the sensor, from the pivot
SW_BACK = HUB_H + 15.9  # flange back face below the arm axis


def arm_pt(r, n):
    return (PIVOT_Y + ad[0] * r + an[0] * n, PIVOT_Z + ad[1] * r + an[1] * n)


def arm_prism(r0, r1, n0, n1, x0, x1):
    return prism_x([arm_pt(r0, n0), arm_pt(r1, n0), arm_pt(r1, n1), arm_pt(r0, n1)], x0, x1)


def right_cheek():
    s = prism_x(cheek_outline(246), RC0, RC1)
    for x, z in CHEEK_SCREWS[:2]:
        s = fuse(s, box(20, RC0 + 0.01, FACE_Y, FR, z - 9, z + 9))
    s = bearing_seat(s, RC1, -1, PIVOT_Y, PIVOT_Z)
    # tensioner guides: two ridges, so one screw is enough
    tt = (-TN[1], TN[0])
    for a0, a1 in ((9.15, 10.65), (-10.65, -9.15)):
        s = fuse(s, prism_x([(TY + tt[0] * a + TN[0] * b, TZ + tt[1] * a + TN[1] * b)
                             for a, b in ((a0, -4.6), (a1, -4.6), (a1, 4), (a0, 4))], RC0 - 1.5, RC0 + 0.01))
    s = cut(s, cylx(RC0 - 2, RC1 + 1, DRIVE_Y, DRIVE_Z, BEARING_SEAT / 2),   # drive bearing, flange sunk under the motor
            cylx(RC1 - 2.0, RC1 + 1, DRIVE_Y, DRIVE_Z, 6.6),
            Solid.make_cone(BEARING_SEAT / 2, 6.6, 6.6 - BEARING_SEAT / 2, Plane(origin=(RC1 - 2.0 - (6.6 - BEARING_SEAT / 2), DRIVE_Y, DRIVE_Z), z_dir=(1, 0, 0))))  # 45 degree roof
    for dy in (-8, 8):
        s = cut(s, cylx(RC0 - 1, RC1 + 1, DRIVE_Y + dy, DRIVE_Z, M3_CLEAR / 2))
    for x, z in CHEEK_SCREWS[:2]:
        s = cut(s, cyly(FACE_Y - 1, FR + 1, x, z, M3_CLEAR / 2))
    # slot for the chain tensioner
    s = cut(s, fuse(*(cylx(RC0 - 1, RC1 + 1, TY + TN[0] * t, TZ + TN[1] * t, M3_CLEAR / 2) for t in (-2.5, -1.25, 0, 1.25, 2.5))))
    return s


def left_cheek():
    s = prism_x(cheek_outline(243), LC0, LC1)
    # shelf for the arm home sensor, with a web up to the wall
    web = prism_x(hull([arm_pt(17, SW_BACK), arm_pt(62, SW_BACK), arm_pt(62, SW_BACK + 7), arm_pt(17, SW_BACK + 7),
                        (FACE_Y + 25, 250), (PIVOT_Y - 10, 250), arm_pt(42.4, HUB_H + 1.9), arm_pt(46.6, HUB_H + 1.9)]), LC0, LC1)
    s = fuse(s, web, arm_prism(17, 61.5, SW_BACK + 0.2, SW_BACK + 6.8, LC1 - 3, 8),
             arm_prism(42, 47, HUB_H + 1.2, SW_BACK + 3.0, LC1 - 1.5, -8))     # hard stop: catches the hub 1 of button travel on
    for x, z in CHEEK_SCREWS[2:]:
        s = fuse(s, box(LC1 - 0.01, -5.5, FACE_Y, FR, z - 9, z + 9))
    s = bearing_seat(s, LC0, 1, PIVOT_Y, PIVOT_Z)
    s = bearing_seat(s, LC0, 1, DRIVE_Y, DRIVE_Z)
    for x, z in CHEEK_SCREWS[2:]:
        s = cut(s, cyly(FACE_Y - 1, FR + 1, x, z, M3_CLEAR / 2))
    for dy in (-8, 8):                                                  # 2.5 mm key to the motor screws
        s = cut(s, cylx(LC0 - 1, LC1 + 1, DRIVE_Y + dy, DRIVE_Z, 1.75))
    for z in (296, 306):
        s = cut(s, cylx(LC0 - 1, LC1 + 1, PIVOT_Y - 13, z, 1.75))       # tie for the leads at the pivot
    for dr in (-16, 16):
        y, z = arm_pt(SW_R + dr, SW_BACK)
        s = cut(s, ihole((0, y, z), (0, an[0], an[1]), 2.5))
    for y, z in ((FACE_Y + 14, 298), (FACE_Y + 14, 308), (FACE_Y + 14, 330), (FACE_Y + 14, 340)):
        s = cut(s, cylx(LC0 - 1, LC1 + 1, y, z, 2.0))                 # cable ties
    return s


# chain geometry, needed for the tensioner
_th0 = atan2(DRIVE_Z - PIVOT_Z, DRIVE_Y - PIVOT_Y)
_beta = acos((R40 - R10) / CC)
TN = (cos(_th0 + _beta), sin(_th0 + _beta))        # outward normal of the rear (slack) run
if TN[0] > 0:
    TN = (cos(_th0 - _beta), sin(_th0 - _beta))
_a = (PIVOT_Y + TN[0] * R40, PIVOT_Z + TN[1] * R40)
_b = (DRIVE_Y + TN[0] * R10, DRIVE_Z + TN[1] * R10)
CHAIN_OUT = 3.0
TY = (_a[0] + _b[0]) / 2 + TN[0] * (CHAIN_OUT + 4.6)
TZ = (_a[1] + _b[1]) / 2 + TN[1] * (CHAIN_OUT + 4.6)

printed("right cheek", right_cheek(), "lift", up=(0, 90, 0), infill=40)
printed("left cheek", left_cheek(), "lift", up=(0, -90, 0), infill=40)
for i, (x, z) in enumerate(CHEEK_SCREWS):
    nut(f"cheek {i}", (x, FR, z), (0, 1, 0), "lift")
    screw(f"cheek {i}", (x, PLATE_REAR, z), (0, 1, 0), 14, "lift")


def tensioner():
    tt = (-TN[1], TN[0])
    pts = [(TY + tt[0] * a + TN[0] * b, TZ + tt[1] * a + TN[1] * b) for a, b in ((-9, -4.6), (9, -4.6), (9, 4), (-9, 4))]
    s = prism_x(pts, 15.0, RC0)
    return cut(s, ihole((RC0, TY, TZ), (-1, 0, 0), 5))


printed("chain tensioner", tensioner(), "lift", up=(0, 90, 0), infill=60)
insert("tensioner", (RC0, TY, TZ), (-1, 0, 0), "lift")
screw("tensioner", (RC1, TY, TZ), (-1, 0, 0), 10, "lift")

# =====================================================================================
# Arm pivot shaft, drive shaft, sprockets, chain
bought("pivot shaft", hexx(-30, 45, PIVOT_Y, PIVOT_Z, HEX_AF), "REV-41-1347", "arm")
rev_bearing("pivot right", RC1, -1, PIVOT_Y, PIVOT_Z, "arm")
rev_bearing("pivot left", LC0, 1, PIVOT_Y, PIVOT_Z, "arm")
rev_bearing("drive left", LC0, 1, DRIVE_Y, DRIVE_Z, "lift")
rev_bearing("drive right", RC1 - 2.0, -1, DRIVE_Y, DRIVE_Z, "lift")


def collar(name, x0, y, z, moves):
    s = cut(cylx(x0, x0 + 8, y, z, 6.5), cylx(x0 - 1, x0 + 9, y, z, 3.0))
    bought(f"collar {name}", s, "REV-41-1327", moves)


collar("pivot right", RC1 + 2, PIVOT_Y, PIVOT_Z, "arm")
collar("pivot left", LC0 - 10, PIVOT_Y, PIVOT_Z, "arm")
collar("drive left outer", LC0 - 10, DRIVE_Y, DRIVE_Z, "lift")
collar("drive left inner", LC1, DRIVE_Y, DRIVE_Z, "lift")
bought("drive shaft", hexx(-30, 60, DRIVE_Y, DRIVE_Z, HEX_AF), "REV-41-1348", "lift")


def spacer(name, x0, x1, y, z, moves):
    s = cut(cylx(x0, x1, y, z, 4.5), cylx(x0 - 1, x1 + 1, y, z, 3.05))
    printed(name, s, moves, up=(0, 90, 0), infill=40)


spacer("spacer drive long", LC1 + 8, SPR_X - 7.5, DRIVE_Y, DRIVE_Z, "lift")
spacer("spacer drive short", SPR_X + 7.5, RC1 - 5.3, DRIVE_Y, DRIVE_Z, "lift")
spacer("spacer pivot", SPR_X + 7.5, RC0 - 0.3, PIVOT_Y, PIVOT_Z, "arm")


def sprocket(y, z, rt, web):
    s = fuse(cylx(SPR_X - 1.4, SPR_X + 1.4, y, z, rt), cylx(SPR_X - 7.5, SPR_X + 7.5, y, z, 4.5))
    if web:
        s = fuse(s, cylx(SPR_X - 5.5, SPR_X + 5.5, y, z, web))
    return cut(s, hexx(SPR_X - 8, SPR_X + 8, y, z, HEX_AF))


SPR_HOLES = [(-16, 0), (8, 13.86), (8, -13.86)]      # on the 40T's 32 circle, (along arm, up)
s40 = sprocket(PIVOT_Y, PIVOT_Z, 42.15, 36.0)
for a, b in SPR_HOLES:
    s40 = cut(s40, cylx(SPR_X - 8, SPR_X + 8, PIVOT_Y + a, PIVOT_Z + b, 1.8))
bought("sprocket 40T", s40, "REV-41-1343", "arm", mass_g=69)
bought("sprocket 10T", sprocket(DRIVE_Y, DRIVE_Z, 11.68, 0), "REV-41-1338", "lift", mass_g=2)


def chain():
    def ring(d):
        return hull(circle(PIVOT_Y, PIVOT_Z, R40 + d, 90) + circle(DRIVE_Y, DRIVE_Z, R10 + d, 60))
    return cut(prism_x(ring(CHAIN_OUT), SPR_X - 3.9, SPR_X + 3.9), prism_x(ring(-1.6), SPR_X - 5, SPR_X + 5))


bought("chain", chain(), "REV-41-1365, 54 links", "lift", "assumed")


# Core Hex: +Z face on the right cheek, case pointing forward
def core_hex():
    s = box(RC1, RC1 + 34.6, DRIVE_Y - 16.5, DRIVE_Y + 83.5, DRIVE_Z - 16.5, DRIVE_Z + 20.0)
    s = cut(s, hexx(RC1 - 1, RC1 + 36, DRIVE_Y, DRIVE_Z, HEX_AF))
    for i in range(6):
        a = radians(60 * i)
        s = cut(s, cylx(RC1 - 0.01, RC1 + 5.5, DRIVE_Y - 8 * cos(a), DRIVE_Z + 8 * sin(a), 1.25))
    return s


bought("Core Hex arm motor", core_hex(), "REV-41-1300", "lift")
for dy in (-8, 8):
    screw(f"motor {dy:+d}", (RC0, DRIVE_Y + dy, DRIVE_Z), (1, 0, 0), 10, "lift")

# =====================================================================================
# Arm home touch sensor
def sensor():
    s = fuse(arm_prism(SW_R - 23, SW_R + 23, SW_BACK - 3, SW_BACK, -7.5, 7.5),
             arm_prism(SW_R - 12, SW_R + 12, SW_BACK - 14, SW_BACK - 2.9, -7.5, 7.5),
             arm_prism(SW_R - 10.6, SW_R - 0.6, HUB_H, SW_BACK - 13.9, -4, 4))
    for dr in (-16, 16):
        y, z = arm_pt(SW_R + dr, SW_BACK - 4)
        s = cut(s, cyl((0, y, z), (0, an[0], an[1]), M3_CLEAR / 2, 6))
    return s


bought("arm home touch sensor", sensor(), "REV-31-1425", "lift", mass_g=10)
for dr in (-16, 16):
    y, z = arm_pt(SW_R + dr, SW_BACK - 3)
    screw(f"sensor {dr:+d}", (0, y, z), (0, an[0], an[1]), 8, "lift")
    y, z = arm_pt(SW_R + dr, SW_BACK)
    insert(f"sensor {dr:+d}", (0, y, z), (0, an[0], an[1]), "lift")

# =====================================================================================
# Arm: hub on the pivot, 15 mm extrusion, wrist bracket
EXT_R0 = 14.0
EXT_R1 = ARM - 40.0
HUB_X0, HUB_X1 = -13.5, SPR_X - 5.5
NUT_R = (25.0, 40.0)
HUB_R = 20.5           # 2.5 of plastic outside the sprocket inserts


def hub():
    r = HUB_R
    k = r * tan(radians(22.5))
    octagon = [(PIVOT_Y + a, PIVOT_Z + b) for a, b in ((r, k), (k, r), (-k, r), (-r, k), (-r, -k), (-k, -r), (k, -r), (r, -k))]
    s = fuse(prism_x(octagon, HUB_X0, HUB_X1),
             box(HUB_X0, HUB_X1, PIVOT_Y, PIVOT_Y + 48, PIVOT_Z - HUB_H, PIVOT_Z + HUB_H))
    s = cut(s, box(-7.65, 7.65, PIVOT_Y + EXT_R0, PIVOT_Y + 60, PIVOT_Z - 7.65, PIVOT_Z + 7.65))
    r6 = HEX_BORE / sqrt(3)
    s = cut(s, hexx(HUB_X0 - 1, HUB_X1 + 1, PIVOT_Y, PIVOT_Z, HEX_BORE),
            prism_x([(PIVOT_Y + r6 / 2, PIVOT_Z - r6 * 0.866), (PIVOT_Y + r6 * (0.5 + 0.866 * tan(radians(36))), PIVOT_Z),
                     (PIVOT_Y + r6 / 2, PIVOT_Z + r6 * 0.866)], HUB_X0 - 1, HUB_X1 + 1))   # roof relief for printing
    s = cut(s, cylx(SPR_X - 7.8, HUB_X1 + 1, PIVOT_Y, PIVOT_Z, 4.8))     # sprocket boss
    for a, b in SPR_HOLES:
        s = cut(s, ihole((HUB_X1, PIVOT_Y + a, PIVOT_Z + b), (-1, 0, 0), 2))
    for r in NUT_R:
        s = cut(s, cylz(PIVOT_Z + 7, PIVOT_Z + 21, 0, PIVOT_Y + r, M3_CLEAR / 2))
        s = cut(s, cylx(HUB_X0 - 1, -7, PIVOT_Y + r, PIVOT_Z, M3_CLEAR / 2),
                cylx(HUB_X0 - 1, HUB_X0 + 3.0, PIVOT_Y + r, PIVOT_Z, 3.1),
                prism_x([(PIVOT_Y + r + 3.1 * 0.707, PIVOT_Z - 3.1 * 0.707), (PIVOT_Y + r + 3.1 * 1.414, PIVOT_Z),
                         (PIVOT_Y + r + 3.1 * 0.707, PIVOT_Z + 3.1 * 0.707)], HUB_X0 - 1, HUB_X0 + 3.0))
    for y in (30.5, 35.5):       # diamond holes, so nothing to support: a tie for the leads
        s = cut(s, prism_z([(-10.7 + a, PIVOT_Y + y + b) for a, b in ((2, 0), (0, 2), (-2, 0), (0, -2))], PIVOT_Z - HUB_H - 1, PIVOT_Z + HUB_H + 1))
    return s


printed("arm hub", hub(), "arm", up=(90, 0, 0), walls=5, infill=60)
for i, (a, b) in enumerate(SPR_HOLES):
    insert(f"hub sprocket {i}", (HUB_X1, PIVOT_Y + a, PIVOT_Z + b), (-1, 0, 0), "arm")
    screw(f"sprocket {i}", (SPR_X + 5.5, PIVOT_Y + a, PIVOT_Z + b), (-1, 0, 0), 16, "arm")
for r in NUT_R:
    screw(f"hub top {r:g}", (0, PIVOT_Y + r, PIVOT_Z + HUB_H), (0, 0, -1), 8, "arm")
    nut(f"hub top {r:g}", (0, PIVOT_Y + r, PIVOT_Z + 3.9), (0, 0, 1), "arm")
    screw(f"hub side {r:g}", (HUB_X0 + 3.0, PIVOT_Y + r, PIVOT_Z), (1, 0, 0), 6, "arm")
    nut(f"hub side {r:g}", (-3.9, PIVOT_Y + r, PIVOT_Z), (-1, 0, 0), "arm")


def extrusion():
    s = box(-7.5, 7.5, PIVOT_Y + EXT_R0, PIVOT_Y + EXT_R1, PIVOT_Z - 7.5, PIVOT_Z + 7.5)
    y0, y1 = PIVOT_Y + EXT_R0 - 1, PIVOT_Y + EXT_R1 + 1
    for sx, sz in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        for w, d0, d1 in ((3.5, -0.1, 1.3), (5.7, 1.2, 4.0)):
            if sz:
                z = sorted((PIVOT_Z + sz * (7.5 - d0), PIVOT_Z + sz * (7.5 - d1)))
                s = cut(s, box(-w / 2, w / 2, y0, y1, *z))
            else:
                x = sorted((sx * (7.5 - d0), sx * (7.5 - d1)))
                s = cut(s, box(*x, y0, y1, PIVOT_Z - w / 2, PIVOT_Z + w / 2))
    return cut(s, cyly(y0, y1, 0, PIVOT_Z, 1.25))


bought("arm extrusion 222 mm", extrusion(), "REV-41-1432, cut to 222", "arm", mass_g=84)


# ----- servos -----
def servo(tip, axis, udir):
    """REV-41-3334. tip: centre of the spline's end; axis: the way the spline points; udir: toward the near case end."""
    a, u = Vector(*axis), Vector(*udir)
    v = a.cross(u)
    T = Vector(*tip)

    def bx(u0, u1, v0, v1, h0, h1):
        pts = [T + u * p + v * q - a * h0 for p, q in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
        return prism([tuple(p) for p in pts], tuple(-a * (h1 - h0)))

    def cy(uu, vv, h0, h1, r):
        return cyl(tuple(T + u * uu + v * vv - a * h0), tuple(-a), r, h1 - h0)

    s = fuse(bx(-30, 10, -10.07, 10.07, 5.7, 43.6), cy(0, 0, 4.2, 5.8, 6.0), cy(0, 0, 0, 4.3, 3.0),
             bx(-37, 17, -10.07, 10.07, 14.3, 17.1))
    for uu, end in ((-34.8, -37.5), (14.7, 17.5)):
        for vv in (-5, 5):
            s = cut(s, cy(uu, vv, 14, 17.5, 2.25), bx(*sorted((uu, end)), vv - 1.15, vv + 1.15, 14, 17.5))
    return cut(s, cy(0, 0, -0.1, 6, 1.5))


# wrist servo: spline along +X, long end of the case back along the arm
WTIP = 24.0
bought("wrist servo", servo((WTIP, WY, WZ), (1, 0, 0), (0, 1, 0)), "REV-41-3334", "arm")
# horn 1828 on it, fixed to the claw's right ear
HORN_X0, HORN_X1 = 23.5, 27.0
WHORN = [(0, 8), (0, -8), (9.2, 0), (-9.2, 0)]        # (along claw y, z), tapped M3


def wrist_horn():
    s = fuse(cylx(HORN_X0, HORN_X1, WY, WZ, 20), cylx(20.0, HORN_X0 + 0.01, WY, WZ, 4.5))
    s = cut(s, cylx(19.9, WTIP + 0.1, WY, WZ, 3.0), cylx(WTIP, HORN_X1 + 1, WY, WZ, 4.25), cylx(19, 30, WY, WZ, 1.6))
    for a, b in WHORN:
        s = cut(s, cylx(HORN_X0 - 1, HORN_X1 + 1, WY + a, WZ + b, 1.25))
    return s


bought("wrist horn", wrist_horn(), "REV-41-1828", "wrist", mass_g=12)
screw("wrist horn centre", (WTIP + 0.2, WY, WZ), (-1, 0, 0), 6, "wrist", 3.0, 5.5, 2.0)

STOP_R = 28.0
PLATE_R = 34.0      # bracket's left plate, outside the stop slot
M4_INSERT_D, M4_INSERT_L = 5.6, 8.0     # assumed: hole and length of the M4 heat-set insert
LP0, LP1 = -25.6, -19.6     # bracket's left plate
PIVOT_SEAT = LP1 - 12.0     # under the head of the M4 x 12 wrist pivot


BH = 15.5      # half height of the bracket's socket: 2 of plastic outside the frame inserts
FX0, FX1 = 9.7, 14.7    # servo frame: under the ears, toward the horn
FRAME_SCREWS = [(y, z) for y in (-48, -62) for z in (-11.5, 11.5)]
BRACKET_SCREWS = [(-50, 1), (-64, 1), (-57, -1)]     # into nuts in the extrusion's slots


def wrist_bracket():
    # socket: a square tube round the extrusion, open at both ends
    s = box(LP0, FX0, WY - 72, WY - 40, WZ - BH, WZ + BH)
    outline = circle(WY, WZ, 18, 48) + circle(WY, WZ, PLATE_R, 24, 30, 150)
    outline += [(WY - 72, WZ - HUB_H), (WY - 72, WZ + HUB_H), (WY, WZ - HUB_H)]
    plate = prism_x(hull(outline), LP0, LP1)
    s = fuse(s, plate)
    s = cut(s, box(-7.65, 7.65, WY - 73, WY - 39, WZ - 7.65, WZ + 7.65))
    for y, z in FRAME_SCREWS:
        s = cut(s, ihole((FX0, WY + y, WZ + z), (-1, 0, 0)))
    s = cut(s, cylx(LP0 - 0.1, LP1 + 0.1, WY, WZ, M4_INSERT_D / 2))          # wrist pivot
    # arc slot: the two end stops
    half = WRIST + degrees(atan2(2.0, STOP_R))
    arc = [STOP_R + 2.1, STOP_R - 2.1]
    pts = [(WY + arc[0] * cos(radians(90 - half + 2 * half * i / 40)), WZ + arc[0] * sin(radians(90 - half + 2 * half * i / 40))) for i in range(41)]
    pts += [(WY + arc[1] * cos(radians(90 + half - 2 * half * i / 40)), WZ + arc[1] * sin(radians(90 + half - 2 * half * i / 40))) for i in range(41)]
    s = cut(s, prism_x(pts, LP0 - 1, LP1 + 1))
    for y, sz in BRACKET_SCREWS:
        s = cut(s, cylz(*sorted((WZ + sz * 7, WZ + sz * 20)), 0, WY + y, M3_CLEAR / 2),
                cylz(*sorted((WZ + sz * 14, WZ + sz * 20)), 0, WY + y, 3.1))
    return s


def servo_frame():
    s = box(FX0, FX1, WY - 68, WY + 20, WZ - BH, WZ + BH)
    w = 10.07 + SERVO_WINDOW
    s = cut(s, box(FX0 - 1, FX1 + 1, WY - 30 - SERVO_WINDOW, WY + 10 + SERVO_WINDOW, WZ - w, WZ + w))
    for y in (-34.8, 14.7):
        for z in (-5, 5):
            s = cut(s, ihole((FX0, WY + y, WZ + z), (1, 0, 0), 2))
    for y, z in FRAME_SCREWS:
        s = cut(s, cylx(FX0 - 1, FX1 + 1, WY + y, WZ + z, M3_CLEAR / 2))
    return s


printed("wrist bracket", wrist_bracket(), "arm", up=(90, 0, 0), walls=5, infill=50)
printed("wrist servo frame", servo_frame(), "arm", up=(0, -90, 0), walls=5, infill=60)
for y in (-34.8, 14.7):
    for z in (-5, 5):
        insert(f"wrist servo {y:g} {z:+d}", (FX0, WY + y, WZ + z), (1, 0, 0), "arm")
        screw(f"wrist servo {y:g} {z:+d}", (6.9, WY + y, WZ + z), (1, 0, 0), 8, "arm", 3.0, 5.5, 3.0)
for y, z in FRAME_SCREWS:
    insert(f"frame {-y} {z:+g}", (FX0, WY + y, WZ + z), (-1, 0, 0), "arm")
    screw(f"frame {-y} {z:+g}", (FX1, WY + y, WZ + z), (-1, 0, 0), 8, "arm")
bought("insert wrist pivot", cut(cylx(LP0, LP1, WY, WZ, M4_INSERT_D / 2), cylx(LP0 - 1, LP1 + 1, WY, WZ, 2.0)),
       "NO-PART-NUMBER-M4x6-INSERT M4 insert, 6 long", "arm", "assumed")
for y, sz in BRACKET_SCREWS:
        side = "top" if sz > 0 else "bottom"
        screw(f"bracket {side} {-y}", (0, WY + y, WZ + sz * 14.0), (0, 0, -sz), 10, "arm")
        nut(f"bracket {side} {-y}", (0, WY + y, WZ + sz * 3.9), (0, 0, sz), "arm")


# =====================================================================================
# Claw. Claw frame -> reference: add (0, CY, CZ)
def at(x, y, z):
    return (x, CY + y, CZ + z)


def cbox(x0, x1, y0, y1, z0, z1):
    return box(x0, x1, CY + y0, CY + y1, CZ + z0, CZ + z1)


EAR = {1: (HORN_X1, 31.0), -1: (-34.0, LP0 - 0.4)}
SY = (JPY - 34.8, JPY + 14.7)   # claw servo ear holes, along y
BACK_STOP = -20.0             # claw y of the prongs' upper faces: 1 behind a SAMPLE's face
BACK_STOP_LOW = -22.0         # and lower down
STOP = (0.0, STOP_R)           # from the wrist axis: straight above it


def claw_base():
    s = cbox(-31, 31, -84, -25, BASE_Z0, BASE_Z1)
    for sx in (1, -1):
        pts = circle(WY, WZ, 19, 48) + [(CY - 84, CZ + BASE_Z0), (CY - 40, CZ + BASE_Z0), (CY - 40, CZ + BASE_Z1)]
        if sx < 0:
            pts += circle(WY, WZ + STOP_R, 6.5, 32)
        s = fuse(s, prism_x(hull(pts), *EAR[sx]))
    s = cut(s, prism_x([(CY + y, CZ + z) for y, z in ((-85, BASE_Z1 - 1.2), (-82.8, BASE_Z1 + 0.1), (-85, BASE_Z1 + 0.1))], -26, 27))   # clears the wrist at stop A
    s = fuse(s, cylz(CZ + BASE_Z1 - 0.01, CZ + GEAR_Z0 - 0.3, -JPX, CY + JPY, 4.5))   # idle jaw's boss
    # back stop: two prongs behind the SAMPLE, either side of the CLIP's rear leg, on a web clear of the CLIP's path.
    # They take the SPECIMEN's nose-up moment into the claw base instead of the jaws.
    stop = cbox(-18, 18, -31, -24.5, BASE_Z1 - 0.01, 10)
    for sx in (-1, 1):
        a, c = sorted((sx * 15.0, sx * 18.5))       # 2.3 a side beside a centred CLIP
        stop = fuse(stop, prism_x([(CY + y, CZ + z) for y, z in ((-31, -15.5), (BACK_STOP_LOW, -15.5), (BACK_STOP_LOW, 35),
                                                               (BACK_STOP, 35 + BACK_STOP - BACK_STOP_LOW), (BACK_STOP, 45), (-31, 45))], a, c))
    # 45 degree notch over the claw horn, so nothing needs support
    stop = cut(stop, prism([at(x, -32, z) for x, z in ((4, -36), (4, -23.5), (19, -8.5), (19, -36))], (0, 14, 0)))
    s = fuse(s, cbox(-18, 4, -26, -24.5, BASE_Z0, BASE_Z1), stop)
    w = 10.07 + SERVO_WINDOW
    s = cut(s, cbox(JPX - w, JPX + w, JPY - 30 - SERVO_WINDOW, JPY + 10 + SERVO_WINDOW, BASE_Z0 - 1, BASE_Z1 + 1))
    s = cut(s, ihole(at(-JPX, JPY, GEAR_Z0 - 0.3), (0, 0, -1), 4))
    for y in SY:
        for x in (JPX - 5, JPX + 5):
            s = cut(s, ihole(at(x, y, BASE_Z0), (0, 0, 1), 3))
    for x, y in ((-10, -70), (-18, -70), (-10, -58), (-18, -58)):
        s = cut(s, cylz(CZ + BASE_Z0 - 1, CZ + BASE_Z1 + 1, x, CY + y, 1.75))     # cable ties
    # right ear: horn screws and the centre screw's way in
    s = cut(s, cylx(HORN_X1 - 1, 40, WY, WZ, 4.5),
            prism_x([(WY - 3.18, WZ + 3.18), (WY, WZ + 6.36), (WY + 3.18, WZ + 3.18)], HORN_X1 - 1, 40))     # pointed top: prints unsupported
    for a, b in WHORN:
        s = cut(s, cylx(HORN_X1 - 1, 40, WY + a, WZ + b, M3_CLEAR / 2))
    # left ear: pivot and the end-stop screw
    s = cut(s, cylx(-40, LP0, WY, WZ, 2.15), cylx(-40, PIVOT_SEAT, WY, WZ, 3.7))
    s = cut(s, cylx(-35, EAR[-1][1] + 0.01, WY + STOP[0], WZ + STOP[1], M4_INSERT_D / 2))
    return s


printed("claw base", claw_base(), "wrist", walls=5, infill=40)
for a, b in WHORN:
    screw(f"wrist horn {a:g} {b:g}", (31.0, WY + a, WZ + b), (-1, 0, 0), 8, "wrist", 3.0, 5.5, 3.0)
screw("wrist pivot", (PIVOT_SEAT, WY, WZ), (1, 0, 0), 12, "wrist", 4.0, 7.0, 4.0)    # tip flush with the plate, at the servo
bought("insert wrist stop", cut(cylx(-34.0, -34.0 + M4_INSERT_L, WY, WZ + STOP[1], M4_INSERT_D / 2),
                                cylx(-35, -20, WY, WZ + STOP[1], 2.0)), "NO-PART-NUMBER-M4x8.1-INSERT M4 insert, 8 long", "wrist", "assumed")
screw("wrist stop", (-34.0, WY, WZ + STOP[1]), (1, 0, 0), 12, "wrist", 4.0, 7.0, 4.0)
for y in SY:
    for x in (JPX - 5, JPX + 5):
        insert(f"claw servo {y:g} {x:g}", at(x, y, BASE_Z0), (0, 0, 1), "wrist")
        screw(f"claw servo {y:g} {x:g}", at(x, y, CLAW_TIP - 17.1), (0, 0, 1), 6, "wrist")
insert("idle jaw", at(-JPX, JPY, GEAR_Z0 - 0.3), (0, 0, -1), "wrist")
bought("claw servo", servo(at(JPX, JPY, CLAW_TIP), (0, 0, 1), (0, 1, 0)), "REV-41-3334", "wrist")


def claw_horn():
    s = fuse(cbox(JPX - 6.5, JPX + 6.5, JPY - 20, JPY + 20, GEAR_Z0 - 3.5, GEAR_Z0),
             cylz(CZ + CLAW_TIP - 3.5, CZ + GEAR_Z0 - 3.4, JPX, CY + JPY, 4.5))
    s = cut(s, cylz(CZ + CLAW_TIP - 5, CZ + CLAW_TIP, JPX, CY + JPY, 3.0), cylz(CZ + CLAW_TIP - 5, CZ, JPX, CY + JPY, 1.6),
            cylz(CZ + CLAW_TIP + 0.2, CZ + GEAR_Z0 + 1, JPX, CY + JPY, 4.25))
    for dy in (-8, 8):
        s = cut(s, cylz(CZ - 40, CZ - 10, JPX, CY + JPY + dy, 1.25))
    for dy in (-16, 16):
        s = cut(s, cylz(CZ - 40, CZ - 10, JPX, CY + JPY + dy, 1.6))
    return s


bought("claw horn", claw_horn(), "REV-41-1820", "jawR", mass_g=5)
screw("claw horn centre", at(JPX, JPY, CLAW_TIP + 0.2), (0, 0, -1), 6, "jawR", 3.0, 5.5, 2.0)


def gear(cx, cy, phase, z0, z1, m=1.5, n=16, pa=25.0, back=0.075):
    rp = m * n / 2
    rb, ra, rf = rp * cos(radians(pa)), rp + m * 0.85, rp - m * 1.15
    inv = lambda r: sqrt(max(r * r / rb / rb - 1, 0)) - atan2(sqrt(max(r * r / rb / rb - 1, 0)), 1)
    half = pi / (2 * n) - back / (2 * rp) / 1
    pts = []
    for k in range(n):
        c = radians(phase) + 2 * pi * k / n
        rs = [max(rb, rf) + (ra - max(rb, rf)) * i / 5 for i in range(6)]
        flank = [(r, half + inv(rp) - inv(r)) for r in rs]
        side = [(rf, flank[0][1])] + flank
        pts += [(cx + r * cos(c - a), cy + r * sin(c - a)) for r, a in side]
        pts += [(cx + r * cos(c + a), cy + r * sin(c + a)) for r, a in side[::-1]]
    return prism_z(pts, z0, z1)


def jaw(sx):
    """sx +1 right (on the servo), -1 left (idle)."""
    def b(x0, x1, y0, y1, z0, z1):
        a, c = sorted((sx * x0, sx * x1))
        return cbox(a, c, y0, y1, z0, z1)
    s = gear(sx * JPX, CY + JPY, 180 + 11.25 if sx > 0 else 0, CZ + GEAR_Z0, CZ + GEAR_Z1)
    bar = prism_z([(sx * x, CY + y) for x, y in ((18.6, -30), (13, -43), (19, -49), (25, -41), (28, -28), (28, 16), (18.6, 16))], CZ + GEAR_Z0, CZ + GEAR_Z1)
    s = fuse(s, bar, b(GRIP + PAD_FACE, 28, -14, 16, GEAR_Z1 - 0.01, PAD_Z), b(20, 28, -14, 4, PAD_Z - 0.01, LIP_Z))
    s = cut(s, ihole(at(sx * 24, -5, LIP_Z), (0, 0, -1), 3))
    if sx > 0:
        s = cut(s, cylz(CZ + GEAR_Z0 - 1, CZ + GEAR_Z0 + 0.6, JPX, CY + JPY, 4.6))
        s = cut(s, cylz(CZ - 40, CZ, JPX, CY + JPY, 1.7))
        for dy in (-8, 8):
            s = cut(s, cylz(CZ - 40, CZ, JPX, CY + JPY + dy, M3_CLEAR / 2), cylz(CZ + GEAR_Z1 - 3.2, CZ, JPX, CY + JPY + dy, 3.1))
    else:
        s = cut(s, cylz(CZ - 40, CZ, -JPX, CY + JPY, PIVOT_CLEAR / 2), cylz(CZ + GEAR_Z1 - 3.2, CZ, -JPX, CY + JPY, 3.1))
    return s


def cap(sx):
    """Lip over the SAMPLE's end, reaching forward to the SAMPLE's front face, with a ridge against the post."""
    def b(x0, x1, y0, y1, z0, z1):
        a, c = sorted((sx * x0, sx * x1))
        return cbox(a, c, y0, y1, z0, z1)
    s = b(LIP_X, 28, -14, 17, LIP_Z, LIP_Z + 4)
    s = fuse(s, b(27.99, 29.4, -14, 4, LIP_Z - 2, LIP_Z + 4))
    s = cut(s, b(27.0, 28.15, -14.1, 4.1, LIP_Z - 3, LIP_Z),
            prism([at(sx * x, -15, z) for x, z in ((LIP_X - 1, LIP_Z - 1), (LIP_X + 1.5, LIP_Z - 1), (LIP_X - 1, LIP_Z + 1.5))], (0, 42, 0)))
    return cut(s, cylz(CZ + LIP_Z - 1, CZ + LIP_Z + 5, sx * 24, CY - 5, M3_CLEAR / 2))


for sx, side, grp in ((1, "right", "jawR"), (-1, "left", "jawL")):
    printed(f"{side} jaw", jaw(sx), grp, walls=5, infill=40)
    printed(f"{side} jaw lip", cap(sx), grp, up=(180, 0, 0), walls=5, infill=60)
    a, c = sorted((sx * GRIP, sx * (GRIP + PAD_FACE)))
    bought(f"{side} pad face", cbox(a, c, -14, 16, GEAR_Z1, PAD_Z), "BULK-RS-NHS40-218 neoprene pad, 30 x 34", grp, "assumed", mass_g=1.5)
    insert(f"lip {side}", at(sx * 24, -5, LIP_Z), (0, 0, -1), grp)
    screw(f"lip {side}", at(sx * 24, -5, LIP_Z + 4), (0, 0, -1), 8, grp)
for dy in (-8, 8):
    screw(f"jaw horn {dy:+d}", at(JPX, JPY + dy, GEAR_Z1 - 3.2), (0, 0, -1), 6, "jawR")
screw("idle jaw pivot", at(-JPX, JPY, GEAR_Z1 - 3.2), (0, 0, -1), 10, "jawL")


# =====================================================================================
# Neighbours. Not ours: drawn so the checks see them.
def mirror_box(name, sx, x0, x1, y0, y1, z0, z1, moves=None):
    a, c = sorted((sx * x0, sx * x1))
    return field(f"{name} {'right' if sx > 0 else 'left'}", box(a, c, y0, y1, z0, z1), moves)


for sx in (-1, 1):
    side = "right" if sx > 0 else "left"
    # slide, stack faces rearward. local X (down from the pulley axis) -> Z, local Z (off the base) -> -Y
    y_of = lambda lz: AXIS_Y + 24 - lz
    mirror_box("slide base channel", sx, SLIDE_X - 32, SLIDE_X + 16, y_of(0), y_of(-12), AXIS_Z + 24, AXIS_Z + 264)
    mirror_box("slide motor end", sx, SLIDE_X - 32, SLIDE_X + 16, y_of(48), y_of(0), AXIS_Z - 24, AXIS_Z + 23.9)
    for k in range(4):
        mirror_box(f"slide rail {k}", sx, SLIDE_X - 13.5, SLIDE_X + 13.5, y_of(12 * k + 9.5), y_of(12 * k),
                   AXIS_Z + 24, AXIS_Z + 264, [None, "s1", "s2", "lift"][k])
    for k, cz in enumerate(CARRIAGE_Z):
        a, c = sorted((sx * (SLIDE_X - 12), sx * (SLIDE_X + 24)))
        br = box(a, c, FACE_Y, FACE_Y + 2.5, cz - 20, cz + 20)
        for dz in (-8, 8):
            br = cut(br, cyly(FACE_Y - 1, FACE_Y + 4, sx * (SLIDE_X - 8), cz + dz, 2.0))
        field(f"carriage bracket {side} {k}", br, "lift")
    a, c = sorted((sx * 9.5, sx * (9.5 + 110)))
    field(f"lift motor {side}", cylx(a, c, AXIS_Y, AXIS_Z, 21.8))
    # chassis, from the concept layout
    mirror_box("side rail", sx, 149.9, 164.9, -197.5, 132.7, 61, 76)
    mirror_box("side plate", sx, 165, 168, -197.5, 132.7, 20.3, 76)
    for yy, end in ((-6.295 * IN, "rear"), (3.745 * IN, "front")):
        field(f"{end} wheel {side}", cylx(*sorted((sx * 169, sx * 209)), yy, 37.6, 37.5))
        field(f"{end} drive motor {side}", cylx(*sorted((sx * 54.9, sx * 164.8)), yy, 37.6, 21.8))
        field(f"{end} motor plugs {side}", cylx(*sorted((sx * 42.2, sx * 54.8)), yy, 37.6, 19))
    mirror_box("side deck", sx, 40.6, 164.8, -85.8, 122.5, 76, 78.5)
    mirror_box("hub", sx, 44.4, 147.6, -80.6, 62.3, 78.5, 108)
    mirror_box("hub plugs", sx, 44.4, 147.6, -80.6, 62.3, 108.1, 121)
    mirror_box("stub bracket", sx, 172, 232, 134, 144, 38, 62)
    mirror_box("wall stub", sx, 196.9, 209.6, 144, 214.0, 38, 51)
    # hang hooks (the hang module's), bolted to the back of the cross plate
    mirror_box("hang hook arm", sx, 74.7, 77.7, PLATE_REAR - 90, PLATE_REAR - 0.01, 178, 197, "lift")
    mirror_box("hang hook rear lip", sx, 74.7, 77.7, PLATE_REAR - 93, PLATE_REAR - 90, 147, 178, "lift")
    mirror_box("hang hook front lip", sx, 74.7, 77.7, PLATE_REAR - 62, PLATE_REAR - 59, 163, 178, "lift")
field("rear tray and battery", box(-113.5, 113.5, -197.5, -98.5, 76, 112))
field("latch room", box(-134, -100, PLATE_REAR - 30, PLATE_REAR - 0.1, 192, 222))
field("TILES", box(-400, 400, -260, 520, -10, 0))


# =====================================================================================
# Field and game pieces, placed from where the claw is in each pose
def claw_at(e, th, wr):
    """Claw centre (y, z) for lift e (in), arm th, wrist wr relative to the arm."""
    t, p = radians(th), radians(th + wr)
    return (PIVOT_Y + ARM * cos(t) + WRIST_TO_GRIP * cos(p),
            PIVOT_Z + e * IN + ARM * sin(t) + WRIST_TO_GRIP * sin(p))


PIPE_U, PIPE_V = 1.39 * IN, 2.93 * IN   # pipe axis ahead of and above a held SPECIMEN's centre (read off Fig 9-13)
CHAMBER_Z = 25.475 * IN                 # sourced: field.md
WALL_AXIS_Z = 11.75 * IN                # assumed: wall top 12.25, rounded rail 1 in thick
# lifts (in)
E_START, E_FLOOR, E_BASKET = 1.2, 0.33, 27.1
# CHAMBER is taken with the arm DOWN: the pipe then pushes the claw INTO its end stop, not away from it
E_SNAP = (CHAMBER_Z - PIPE_V - (PIVOT_Z - ARM * sin(radians(TH)))) / IN
E_CHAMBER = E_SNAP + 3.5      # a SAMPLE picked 25 low still clears the pipe
E_WALL = (WALL_AXIS_Z - PIPE_V - (PIVOT_Z - ARM * sin(radians(TH)))) / IN


def sample_at(y, z, pitch=0.0):
    s = box(-SAMPLE_W / 2, SAMPLE_W / 2, -SAMPLE_W / 2, SAMPLE_W / 2, -SAMPLE_L / 2, SAMPLE_L / 2)
    return Location((0, y, z)) * Location((0, 0, 0), (pitch, 0, 0)) * s


def clip_at(y, z):
    """CLIP (Fig 9-13) on a standing SAMPLE whose centre is (y, z). (u, v) in inches from the pipe seat, u toward the robot."""
    def P(u, v):
        return (y + PIPE_U - u * IN, z + PIPE_V + v * IN)
    def poly(pts):
        return prism_x([P(u, v) for u, v in pts], -0.5 * IN, 0.5 * IN)
    ring = [(0.74 * cos(radians(a)), 0.74 * sin(radians(a))) for a in range(0, 181, 15)]
    ring += [(0.55 * cos(radians(a)), 0.55 * sin(radians(a))) for a in range(180, -1, -15)]
    s = poly(ring)
    s = fuse(s, poly([(-0.74, 0.02), (-0.55, 0.02), (-0.55, -0.45), (-0.36, -0.7), (-0.55, -0.95), (-0.75, -1.4),
                      (-0.96, -1.63), (-1.04, -1.52), (-0.86, -1.3), (-0.72, -0.9), (-0.60, -0.7), (-0.74, -0.45)]))
    s = fuse(s, poly([(0.55, 0.02), (0.74, 0.02), (0.74, -0.99), (0.55, -0.99)]))
    s = fuse(s, poly([(0.5, -0.98), (2.33, -0.98), (2.33, -1.17), (0.5, -1.17)]))
    s = fuse(s, poly([(0.55, 0.4), (0.74, 0.35), (2.33, -0.99), (2.05, -0.99), (0.55, 0.2)]))
    s = fuse(s, poly([(0.54, -1.16), (0.64, -1.16), (0.64, -1.42), (0.54, -1.42)]))
    s = fuse(s, poly([(2.165, -1.16), (2.33, -1.16), (2.33, -2.0), (2.165, -2.0)]))
    return s


def piece(name, s, poses, moves=None):
    add(name, "ball", s, moves=moves, poses=poses)


held = ["start", "floor_grab", "floor_lifted", "zone_set_down", "swing_halfway", "basket_drive_in", "basket", "basket_release"]
piece("held SAMPLE", sample_at(CY, CZ - AIM), held, "wrist")
y, z = claw_at(E_FLOOR, FLOOR_TH, -WRIST)
piece("floor SAMPLE", sample_at(y - AIM, SAMPLE_W / 2, -90), ["floor_open"])
# carried AIM low in the claw; the pipe slides it up to the lips as the lift comes down
for tag, dz, poses in (("", AIM, ["wall_grab", "wall_lifted", "chamber_drive_in", "chamber_before"]),
                       (" at the lips", 0.0, ["chamber_snapping", "chamber_snapped"])):
    piece(f"held SPECIMEN{tag} sample", sample_at(CY, CZ - dz), poses, "wrist")
    piece(f"held SPECIMEN{tag} CLIP", clip_at(CY, CZ - dz), poses, "wrist")
wy, wz = claw_at(E_WALL, -TH, WRIST)
piece("SPECIMEN on the wall sample", sample_at(wy + 80, wz), ["wall_approach"])
piece("SPECIMEN on the wall CLIP", clip_at(wy + 80, wz), ["wall_approach"])
cy_, cz_ = claw_at(E_SNAP, -TH, WRIST)
piece("SPECIMEN left on the pipe sample", sample_at(cy_, cz_), ["chamber_open", "chamber_released"])
piece("SPECIMEN left on the pipe CLIP", clip_at(cy_, cz_), ["chamber_open", "chamber_released"])

wall_y = wy + PIPE_U


def wall(off, name, poses):
    s = fuse(cylx(-200, 200, wall_y + off, WALL_AXIS_Z, 0.5 * IN),
             box(-200, 200, wall_y + off - 5, wall_y + off + 5, 0, WALL_AXIS_Z))
    field(name, s, poses=poses)


wall(0, "field wall", ["wall_grab", "wall_lifted"])
wall(80, "field wall, 80 short", ["wall_approach"])
pipe_y = cy_ + PIPE_U
for off, tag, poses in ((0, "", ["chamber_before", "chamber_snapping", "chamber_snapped", "chamber_open", "chamber_released"]),
                        (80, ", 80 short", ["chamber_drive_in"])):
    for nm, zz in (("high chamber pipe", CHAMBER_Z), ("low chamber pipe", 12.475 * IN)):
        field(nm + tag, cylx(-336, 336, pipe_y + off, zz, 0.525 * IN), poses=poses)
# basket: lips as the concept layout
for off, tag, poses in ((0, "", ["basket", "basket_release"]), (80, ", 80 short", ["basket_drive_in"])):
    for nm, yy, zz in (("basket near lip", 4.035 * IN, 43 * IN), ("basket far lip", 9.535 * IN, 45 * IN)):    # driven 0.75 in closer than the concept layout
        field(nm + tag, box(-4.4 * IN, 4.4 * IN, yy + off - 2.5, yy + off + 2.5, zz - 5, zz), poses=poses)


# =====================================================================================
def about(p, rot):
    return Location(p) * Location((0, 0, 0), rot) * Location((-p[0], -p[1], -p[2]))


def pose(e, th, wr, jaw_deg=0.0):
    lift = Location((0, 0, e * IN))
    arm = lift * about((0, PIVOT_Y, PIVOT_Z), (th, 0, 0))
    wrist = arm * about((0, WY, WZ), (wr, 0, 0))
    return {"lift": lift, "s1": Location((0, 0, e * IN / 3)), "s2": Location((0, 0, 2 * e * IN / 3)), "arm": arm, "wrist": wrist,
            "jawR": wrist * about((JPX, CY + JPY, CZ), (0, 0, -jaw_deg)),
            "jawL": wrist * about((-JPX, CY + JPY, CZ), (0, 0, jaw_deg))}


# name: lift (in), arm, wrist, jaws
MOVES = {
    "start": (E_START, FLOOR_TH, -WRIST, 0),
    "floor_open": (E_FLOOR, FLOOR_TH, -WRIST, JAW_OPEN),
    "floor_grab": (E_FLOOR, FLOOR_TH, -WRIST, 0),
    "floor_lifted": (E_FLOOR + 3, FLOOR_TH, -WRIST, 0),
    "zone_set_down": (E_FLOOR, FLOOR_TH, -WRIST, 0),
    "home": (6, -TH, -WRIST, JAW_OPEN),
    "swing_halfway": (6, 0, 0, 0),
    "wall_approach": (E_WALL + AIM / IN, -TH, WRIST, JAW_OPEN),
    "wall_grab": (E_WALL + AIM / IN, -TH, WRIST, 0),
    "wall_lifted": (E_WALL + AIM / IN + 4, -TH, WRIST, 0),
    "chamber_drive_in": (E_CHAMBER, -TH, WRIST, 0),
    "chamber_before": (E_CHAMBER, -TH, WRIST, 0),
    "chamber_snapping": (E_SNAP + 1.5, -TH, WRIST, 0),
    "chamber_snapped": (E_SNAP, -TH, WRIST, 0),
    "chamber_open": (E_SNAP, -TH, WRIST, JAW_OPEN),
    "chamber_released": (E_CHAMBER, -TH, WRIST, JAW_OPEN),
    "basket_drive_in": (E_BASKET, BASKET_TH, -WRIST, 0),
    "basket": (E_BASKET, BASKET_TH, -WRIST, 0),
    "basket_release": (E_BASKET, BASKET_TH, -WRIST, JAW_OPEN),
    "hang_up": (15, 90, -WRIST, 0),
    "hang_end": (0, 90, -WRIST, 0),
}
POSES = {k: pose(*v) for k, v in MOVES.items()}

OK = [
    ("*pad face", "*SAMPLE*", "rubber faces stop on the SAMPLE before the commanded close"),
    ("*pad face", "*SPECIMEN*sample", "rubber faces stop on the SAMPLE before the commanded close"),
    ("*jaw", "*SAMPLE*", "pads stop on the SAMPLE before the commanded close"),
    ("*jaw", "*SPECIMEN*sample", "pads stop on the SAMPLE before the commanded close"),
    ("screw wrist horn *", "wrist horn", "screw in the horn's tapped hole"),
    ("screw jaw horn *", "claw horn", "screw in the horn's tapped hole"),
    ("screw wrist horn centre", "wrist servo", "screw in the spline"),
    ("screw claw horn centre", "claw servo", "screw in the spline"),
    ("screw motor *", "Core Hex arm motor", "screw in the motor's tapped hole"),
    ("chain", "sprocket *", "chain seated on the teeth"),
]


# =====================================================================================
if __name__ == "__main__":      # python3 model.py: the plate's 1:1 DXF and a fit coupon, beside this file
    from pathlib import Path
    from build123d import ExportDXF, Unit, export_stl
    here = Path(__file__).resolve().parent
    flat = Location((0, 0, 0), (-90, 0, 0)) * cross_plate()          # seen from behind the robot, mm
    face = max(flat.faces(), key=lambda f: (round(f.area), f.center().Z))
    dxf = ExportDXF(unit=Unit.MM)
    dxf.add_shape(Location((0, 0, -face.center().Z)) * face)
    dxf.write(str(here / "cross-plate.dxf"))
    coupon = box(0, 60, 0, 14, 0, 9)
    coupon = cut(coupon, prism_z(hexpts(7, 7, HEX_BORE), -1, 10), cylz(-1, 10, 20, 7, BEARING_SEAT / 2),
                 cylz(9 - INSERT_L, 10, 32, 7, INSERT_D / 2), cylz(-1, 10, 41, 7, M3_CLEAR / 2), cylz(9 - M4_INSERT_L, 10, 51, 7, M4_INSERT_D / 2))
    export_stl(coupon, str(here / "fit-coupon.stl"))
