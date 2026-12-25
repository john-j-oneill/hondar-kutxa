"""Lift module of known-spots-only: two Viper slides, their drive, the frame that holds them, hang hooks, latch.

mm. X right, Y forward, Z up, Z = 0 on the TILES. Everything is built at lift 0; poses move the stages.
Who owns what and the joints J1..J11: ../../interfaces.md.
"""
import sys
from math import sin, cos, tan, radians, degrees, atan2, pi, hypot, sqrt
from pathlib import Path

from build123d import Face, Wire, Vector, Solid, Plane, Location

sys.path.insert(0, str(next(d for d in Path(__file__).resolve().parents if (d / "scripts/robot.py").exists()) / "scripts"))
from robot import neighbours  # noqa: E402

# ---------- holes and fits ----------
M3_CLEAR = 3.4          # assumed: printed or drilled clearance hole for M3
M4_CLEAR = 4.4          # assumed
HEX_AF = 5.0            # sourced: REV 5 mm hex
BEARING_SEAT = 9.1      # sourced (REV-41-1317 seat) for the 9 mm through-bore bearings
FLANGE_SEAT = 13.4      # assumed: counterbore round the 13 bearing flange
INSERT_D, INSERT_L = 4.0, 4.0       # assumed: M3 short heat-set insert hole and length
INSERT4_D, INSERT4_L = 5.6, 6.0     # assumed: M4 x 6 insert
MOTOR_BOSS_HOLE = 22.4  # computed: 0.2 each side of the 22 boss (sourced)

# ---------- positions (interfaces.md) ----------
AXIS_Y, AXIS_Z = -4.275 * 25.4, 152.4   # computed as the arm does (-108.585); interfaces: pulley axis and cross shaft
SX = 152.4                          # interfaces: rail stack centre lines at X +/-SX
TRAVEL_FRAC = (0, 0.25, 0.5, 0.75)  # sourced (3210-0004-0004 retracted and extended models): rails 0..3; carriage 1
PLATE_T = 3.175                     # sourced: 1/8 in 6061
FACE_Y = AXIS_Y - 24.0              # sourced: carriage face, -132.6
PLATE_REAR = FACE_Y - PLATE_T       # arm's cross plate
BEAM_Y0, BEAM_Y1, BEAM_Z0, BEAM_Z1 = -100.1, -85.1, 113.4, 128.4
BEAM_X0, BEAM_X1 = -168.4, 184.4
BEAM_YC, BEAM_ZC = (BEAM_Y0 + BEAM_Y1) / 2, (BEAM_Z0 + BEAM_Z1) / 2
MOT_A = (-74.75, AXIS_Z)            # computed: 45T centres 33.85 (0.1 over 33.75 for backlash)
MOT_B = (-107.4, 186.2)
MOT_FACE = -90.0                    # interfaces
INNER = (-96.0, -90.0)              # motor plate X
OUTER = (-120.4, -114.4)            # outer plate X: its outer face on the left channel
GEAR_X = (-111.5, -96.5)
SPACERS = [(-60.0, 180.0), (-88.0, 201.0), (-124.0, 135.0)]   # (y, z) chosen clear of the three gears and both motors
HOOK_X = 76.2
SEAT_Z = 190.5
RUNG_D, RUNG_LONG = 25.4, 44.5 * 25.4   # sourced: field.md RUNG 1 in dia, 44.5 in long
RUNG_Z = SEAT_Z - RUNG_D / 2
# ----- the hooks' reach: measure on a field and set BARRIER_OUT -----
BARRIER_OUT = 9.0       # assumed (field.md, a picture read): barrier's outer face this far outside the LOW RUNG's centre line
WHEEL_BACK_Y = -198.1   # computed: drive's rear wheels, what meets the barrier
SEAT_LEAD = 10.2        # computed from the hook's lips: the seated rung sits this far behind the middle of the capture window
RUNG_Y = WHEEL_BACK_Y - BARRIER_OUT - SEAT_LEAD       # where the rung sits in the hooks (-217.3)
HOOK_UNDER, HOOK_DEPTH, HOOK_GAP = 15.0, 22.0, 37.0   # rear lip undercut (deg), its depth below the seat, gap between lip tips
LATCH_X = -125.0
PIN_Y, PIN_Z = -157.0, 208.0
TAB_SCREW_Y = -128.6
SPLINE_X, SPLINE_Y, SPLINE_TIP = -155.0, -162.7, 196.0   # latch servo, spline up
CRANK_R, CRANK_A = 8.0, 45.0                              # sourced (horn 1828 hole), chosen swing
PIN_TRAVEL = 2 * CRANK_R * sin(radians(CRANK_A))          # computed 11.3
BTN_X, SENS_Y = 60.0, -134.0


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
    f = Face(Wire.make_polygon([Vector(*p) for p in points], close=True))
    return Solid.extrude(f, Vector(*vec))


def prism_x(yz, x0, x1):
    return prism([(x0, y, z) for y, z in yz], (x1 - x0, 0, 0))


def prism_y(xz, y0, y1):
    return prism([(x, y0, z) for x, z in xz], (0, y1 - y0, 0))


def solid(s):
    got = s.solids()
    if len(got) == 1:
        return got[0]
    big = sorted(got, key=lambda q: -q.volume)
    if big and all(q.volume < 0.5 for q in big[1:]):
        return big[0]
    return s


def cut(s, *tools):
    for t in tools:
        s = s - t
    return solid(s)


def fuse(s, *more):
    for m in more:
        s = s + m
    return solid(s)


def circle(cy, cz, r, n=48):
    return [(cy + r * cos(2 * pi * i / n), cz + r * sin(2 * pi * i / n)) for i in range(n)]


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


def tear_y(x, z, r, y0, y1, up=(0, 1)):
    """A hole along Y with a 45 degree roof on the print's upper side; up: that way in (x, z)."""
    k = r * sqrt(0.5)
    ux, uz = up
    roof = [(x + uz * k + ux * k, z - ux * k + uz * k), (x + ux * r * sqrt(2), z + uz * r * sqrt(2)), (x - uz * k + ux * k, z + ux * k + uz * k)]
    return fuse(cyly(y0, y1, x, z, r), prism_y(roof + [(x, z)], y0, y1))


PARTS = []


def add(name, kind, s, **kw):
    p = {"name": name, "kind": kind, "solid": s, **kw}
    PARTS.append(p)
    return p


def bought(name, s, part, moves=None, basis="sourced", **kw):
    return add(name, "bought", s, part=part, basis=basis, moves=moves, **kw)


def printed(name, s, moves=None, up=(0, 0, 0), walls=5, infill=50, material="PETG"):
    return add(name, "printed", s, moves=moves, up=up, walls=walls, infill=infill, material=material)


def sheet_share(s):
    """Share of a 12 x 12 in sheet a flat part's bounding rectangle takes (its two larger sides)."""
    a, b, c = sorted(s.bounding_box().size)
    return b * c / 304.8 ** 2


def alu(name, s, moves=None):
    bought(name, s, "SpeedyMetals-2406 1/8 in 6061", moves, "computed", mass_g=round(s.volume * 2.7e-3, 1),
           uses=round(sheet_share(s), 3))


M3 = {8: "2800-0003-0008 M3 x 8 socket head", 10: "2800-0003-0010 M3 x 10 socket head", 12: "M3 x 12 socket head", 30: "M3 x 30 socket head"}
M4 = {12: "2800-0004-0012 M4 x 12 socket head"}


def screw(name, at, d, length, size=3, moves=None):
    """at: under the head; d: the way the screw points."""
    d = Vector(*d).normalized()
    head, hh = (5.5, 3.0) if size == 3 else (7.0, 4.0)
    s = fuse(cyl(at, tuple(d), size / 2, length), cyl(tuple(Vector(*at) - d * hh), tuple(d), head / 2, hh))
    bought(f"screw {name}", s, (M3 if size == 3 else M4)[length], moves, "assumed", mass_g=round(s.volume * 7.8e-3, 2))


def nut(name, at, d, size=3, moves=None, flat=None):
    """Nut with its near face at `at`, extending along d. flat: unit vector the two flats face."""
    d = Vector(*d)
    af, t = (5.5, 2.4) if size == 3 else (7.0, 3.2)
    n = Vector(*flat) if flat else (Vector(0, 1, 0) if abs(d.Y) < 0.1 else Vector(1, 0, 0))
    m = d.cross(n)
    r = af / sqrt(3)
    pts = [tuple(Vector(*at) + (m * cos(radians(60 * i)) + n * sin(radians(60 * i))) * r) for i in range(6)]
    s = cut(prism(pts, tuple(d * t)), cyl(tuple(Vector(*at) - d), tuple(d), size / 2, t + 2))
    bought(f"nut {name}", s, "REV-41-1126 M3 nut" if size == 3 else "M4 nut", moves, "assumed", mass_g=0.4 if size == 3 else 0.8)


def insert(name, at, d, size=3, moves=None):
    """Heat-set insert, its mouth at `at`, going in along d."""
    dia, ln = (INSERT_D, INSERT_L) if size == 3 else (INSERT4_D, INSERT4_L)
    s = cut(cyl(at, d, dia / 2, ln), cyl(tuple(Vector(*at) - Vector(*d)), d, size / 2, ln + 2))
    part = "RX-M3Sx4.0 M3 short insert" if size == 3 else "NO-PART-NUMBER-M4x6-INSERT"
    bought(f"insert {name}", s, part, moves, "assumed", mass_g=0.3 if size == 3 else 0.8)


def extrusion(x0, x1, yc, zc):
    """REV 15 mm extrusion along X: slots 3.5 mouth, 5.7 wide from 1.2 to 4.0, groove to 5.5 (sourced)."""
    s = box(x0, x1, yc - 7.5, yc + 7.5, zc - 7.5, zc + 7.5)
    for sy, sz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for w, d0, d1 in ((3.5, -0.1, 1.3), (5.7, 1.2, 4.0), (3.2, 3.9, 5.5)):
            a, b = sorted((7.5 - d0, 7.5 - d1))
            if sz:
                z0, z1 = sorted((zc + sz * a, zc + sz * b))
                s = cut(s, box(x0 - 1, x1 + 1, yc - w / 2, yc + w / 2, z0, z1))
            else:
                y0, y1 = sorted((yc + sy * a, yc + sy * b))
                s = cut(s, box(x0 - 1, x1 + 1, y0, y1, zc - w / 2, zc + w / 2))
    for dy, dz in ((0, 0), (5, 5), (5, -5), (-5, 5), (-5, -5)):
        s = cut(s, cylx(x0 - 1, x1 + 1, yc + dy, zc + dz, 1.25))
    return s


# =====================================================================================
# Slides, 3210-0004-0004 (sizes from dimensions.csv and the vendor model). Slide frame: lx along (+ toward the motor end,
# which is down here), ly across (- is the belt side), lz off the channel (rearward here).
def slide(sx, side):
    ox = sx * SX + 8          # the rail stack's centre line is ly -8

    def P(lx, ly, lz):
        return (ox + ly, AXIS_Y + 24 - lz, AXIS_Z - lx)

    def sb(lx0, lx1, ly0, ly1, lz0, lz1):
        return box(ox + ly0, ox + ly1, AXIS_Y + 24 - lz1, AXIS_Y + 24 - lz0, AXIS_Z - lx1, AXIS_Z - lx0)

    def along_y(lx, ly0, ly1, lz, r):          # cylinder along slide ly (world X)
        return cylx(ox + ly0, ox + ly1, AXIS_Y + 24 - lz, AXIS_Z - lx, r)

    def part(name, s, moves=None, mass=1.0, uses=0):
        bought(f"slide {name} {side}", s, "3210-0004-0004 slide kit", moves, "sourced", mass_g=mass, uses=uses)

    ch = cut(sb(-264, 24, -24, 24, -12, 0), sb(-265, 25, -21.5, 21.5, -13, -2.5))
    ch = cut(ch, *(along_y(lx, -25, 25, -8, 2.1) for lx in range(-256, 17, 8)))   # flange holes, every 8 (J4, J7)
    part("channel", ch, mass=190, uses=1)

    cube = cut(sb(-24, 24, -24, 24, 0, 48), sb(-21.5, 21.5, -25, 25, -0.1, 45.5))
    for ly in (-16, -8, 8, 16):
        for lz in (8, 40):
            x, y, _ = P(0, ly, lz)
            cube = cut(cube, cylz(AXIS_Z - 25, AXIS_Z + 25, x, y, 2.0))       # top and bottom faces
        for dz in (-16, -8, 8, 16):
            cube = cut(cube, cyly(FACE_Y - 1, FACE_Y + 4, ox + ly, AXIS_Z + dz, 2.1))     # rear face
    cube = cut(cube, cylz(AXIS_Z - 25, AXIS_Z + 25, ox, AXIS_Y, 7.0), cyly(AXIS_Y - 25, AXIS_Y - 20, ox, AXIS_Z, 7.0))
    part("motor end", cube, mass=95)
    part("end bracket", sb(-44, -24, 12, 20, 0, 20), mass=8)

    for k in range(4):
        z = 12 * k
        s = sb(-264, -24, -21.5, 5.5, z, z + 8.48)
        s = cut(s, sb(-265, -23, -16.15, 0.15, z + 2.65, z + 9))
        if k:
            s = fuse(s, sb(-264, -27, -16, 0, z - 9.2, z - 2.5), sb(-264, -27, -12, -4, z - 2.51, z + 0.01))
        part(f"rail {k}", s, [None, "s1", "s2", "s3"][k], mass=105)

    car = sb(-264, -27, -16, 0, 38.8, 45.51)
    for c in (-48, -240):
        car = fuse(car, sb(c - 20, c + 20, -32, 4, 45.5, 48), sb(c - 20, c + 20, -32, -29.5, 36.5, 45.51))
    car = fuse(car, sb(-163.5, -132.5, -20, 4, 45.5, 48))
    for c in (-48, -240):
        for dx, dy in [(0, 0), (8, 0), (-8, 0), (16, 0), (-16, 0), (0, 8), (0, -8), (8, 8), (8, -8), (-8, 8), (-8, -8)]:
            x, _, z = P(c + dx, -8 + dy, 48)
            car = cut(car, cyly(FACE_Y - 0.1, FACE_Y + 2.6, x, z, 2.0))
    part("carriage", car, "lift", mass=110)

    # pulley (40 flanges, ly -43..-33) on its goBILDA hub, idlers, belt
    pul = cut(along_y(0, -43, -33, 24, 20), along_y(0, -44, -32, 24, 4.2), along_y(0, -35.2, -32, 24, 7.1))
    holes = [(a, b) for a in (-8, 8) for b in (-8, 8)]
    for a, b in holes:
        pul = cut(pul, along_y(a, -44, -32, 24 + b, M4_CLEAR / 2), along_y(a, -44, -37, 24 + b, 3.7))
    part("pulley", pul, mass=25)
    hub = sb(-16, 16, -33, -25, 24 - 12.7, 24 + 12.7) & along_y(0, -33, -25, 24, 16)
    hub = fuse(solid(hub), along_y(0, -35, -32.99, 24, 7))
    hub = cut(hub, hexx(ox - 36, ox - 24, AXIS_Y, AXIS_Z, HEX_AF))
    for a, b in holes:
        hub = cut(hub, along_y(a, -36, -24, 24 + b, 2.0))
    bought(f"pulley hub {side}", hub, "1309-0016-2005", None, "sourced", mass_g=14)
    for i, (a, b) in enumerate(holes):
        screw(f"pulley {side} {i}", P(a, -37, 24 + b), (1, 0, 0), 12, 4)
    # each end: two rollers on one bracket, its foot on rail 0 (bottom) or rail 3 (top). Shape assumed (box only).
    for nm, lx, mv, foot in (("bottom", -32, None, (0, 4)), ("top", -245, "s3", (34, 36.3))):
        br = sb(lx - 4, lx + 4, -35.01, -33, -11, 43)
        br = fuse(br, sb(lx - 4, lx + 4, -33.01, -21.5, *foot), along_y(lx, -48.4, -35, -8, 3.9), along_y(lx, -48.4, -35, 40, 3.9))
        part(f"idler {nm}", br, mv, mass=16)
    return P, sb


SLIDE = {side: slide(sx, side) for sx, side in ((-1, "left"), (1, "right"))}

# ---------- poses: lift of the carriage, mm (the arm's, from interfaces.md) ----------
import cad as _cad  # noqa: E402
_arm_model = _cad.load(Path(__file__).resolve().parents[3] / "cad" / "model.py")
LIFTS = {k: v[0] * 25.4 for k, v in _arm_model.MOVES.items()} | {"hang_partway": 190.0}
HANG = ["hang_up", "hang_partway", "hang_end"]
for e in sorted(set(LIFTS.values()), key=lambda v: v != LIFTS["start"]):
    at = [k for k, v in LIFTS.items() if v == e]
    for side, (P, sb) in SLIDE.items():
        top = -245 - 0.75 * e
        bought(f"slide belt front {side} at {e:.0f}", sb(top, -32, -41, -35, -13.4, -11.95), "3210-0004-0004 slide kit",
               None, "assumed", mass_g=10, uses=0, poses=at)
        bought(f"slide belt rear {side} at {e:.0f}", sb(top, 0, -41, -35, 44.05, 45.5), "3210-0004-0004 slide kit",
               None, "assumed", mass_g=10, uses=0, poses=at)


# =====================================================================================
# Bearing blocks in the motor-end cubes; cross shaft; gears; motors
def bearing(name, face, inward, y, z, part, moves=None):
    """REV through-bore bearing: flange 2 thick inside `face`, barrel going `inward` (+1 or -1 along X)."""
    barrel = 9.0 if part == "REV-41-1329" else 3.0
    s = fuse(cylx(*sorted((face - inward * 2.0, face)), y, z, 6.5), cylx(*sorted((face, face + inward * barrel)), y, z, 4.5))
    s = cut(s, hexx(face - 12, face + 12, y, z, HEX_AF))
    bought(f"bearing {name}", s, part, moves, "sourced", mass_g=1)


def bearing_block(side, x0, x1, hole_x):
    """Flange sits in a counterbore on the -X face, so the pulley hub clears it."""
    s = box(x0, x1, AXIS_Y + 24 - 45.3, AXIS_Y + 24 - 0.2, AXIS_Z - 21.3, AXIS_Z + 21.3)
    s = cut(s, cylx(x0 - 1, x0 + 2.0, AXIS_Y, AXIS_Z, FLANGE_SEAT / 2), cylx(x0 - 1, x0 + 11.05, AXIS_Y, AXIS_Z, BEARING_SEAT / 2),
            cylx(x0, x1 + 1, AXIS_Y, AXIS_Z, 3.6))
    for dz in (-16, -8, 8, 16):          # from behind, through the cube's rear wall (its own 4 mm holes)
        z = AXIS_Z + dz
        s = cut(s, tear_y(hole_x, z, INSERT4_D / 2, AXIS_Y - 21.4, AXIS_Y - 21.3 + INSERT4_L, (-1, 0)),
                tear_y(hole_x, z, 2.2, AXIS_Y - 21.4 + INSERT4_L, AXIS_Y - 11.5, (-1, 0)))
        tag = f"block {side} {dz:+d}"
        insert(tag, (hole_x, AXIS_Y - 21.3, z), (0, 1, 0), 4)
        screw(tag, (hole_x, FACE_Y, z), (0, 1, 0), 12, 4)
    printed(f"bearing block {side}", s, None, up=(0, 90, 0), walls=5, infill=50)
    bearing(f"cube {side}", x0 + 2.0, 1, AXIS_Y, AXIS_Z, "REV-41-1329")


bearing_block("left", -168.4, -152.4, -160.4)
bearing_block("right", 136.4, 156.4, 144.4)

bought("cross shaft", hexx(-188, 148, AXIS_Y, AXIS_Z, HEX_AF), "REV-41-1362, cut to 336", None, "sourced", mass_g=50, uses=0.84)


def gear(name, y, z, phase):
    n, m = 45, 0.75
    ro, rr = (n + 2) * m / 2, (n - 2.5) * m / 2
    pts = []
    for i in range(n):
        a = radians(phase + 360 * i / n)
        for r, d in ((rr, -2.3), (ro, -0.9), (ro, 0.9), (rr, 2.3)):
            pts.append((y + r * cos(a + radians(d)), z + r * sin(a + radians(d))))
    mid = (GEAR_X[0] + GEAR_X[1]) / 2
    s = fuse(prism_x(pts, mid - 5.5, mid + 5.5), cylx(GEAR_X[0], GEAR_X[1], y, z, 4.4))
    bought(f"gear 45T {name}", cut(s, hexx(GEAR_X[0] - 1, GEAR_X[1] + 1, y, z, HEX_AF)), "REV-41-1334", None, "assumed", mass_g=10)


gear("shaft", AXIS_Y, AXIS_Z, 0)
gear("motor A", *MOT_A, 0)
gear("motor B", *MOT_B, 7.9)


def motor(name, y, z):
    """UltraPlanetary with a 5:1 and a 4:1 cartridge (18.9:1): 38 across flats (flats face +/-Y), 110 long, boss 22 x 6."""
    s = fuse(prism_x(hexpts(y, z, 38.0, 30), MOT_FACE, MOT_FACE + 110), cylx(MOT_FACE - 6, MOT_FACE + 0.01, y, z, 11))
    s = cut(s, hexx(MOT_FACE - 7, MOT_FACE + 4.2, y, z, HEX_AF))
    for a in (60, 120, 240, 300):
        s = cut(s, cylx(MOT_FACE - 0.1, MOT_FACE + 7, y + 16 * cos(radians(a)), z + 16 * sin(radians(a)), 1.5))
    bought(f"lift motor {name}", s, "REV-41-1600 with 5:1 and 4:1 cartridges, 18.9:1", None, "sourced", mass_g=400)
    bought(f"lift motor {name} plugs", box(MOT_FACE + 110, MOT_FACE + 122, y - 12, y + 12, z - 12, z + 12),
           "space for the motor plugs, not a part", None, "assumed", mass_g=5, uses=0)
    for a in (60, 120, 240, 300):
        screw(f"motor {name} {a}", (INNER[0] + 3.2, y + 16 * cos(radians(a)), z + 16 * sin(radians(a))), (1, 0, 0), 8)
    bought(f"stub {name}", hexx(-117.0, -86.0, y, z, HEX_AF), "REV-41-1347, cut to 31", None, "sourced", mass_g=5, uses=0.42)
    bearing(f"stub {name}", OUTER[1], -1, y, z, "REV-41-1326")


motor("A", *MOT_A)
motor("B", *MOT_B)
bearing("cross inner", INNER[1], -1, AXIS_Y, AXIS_Z, "REV-41-1326")
bearing("cross outer", OUTER[1], -1, AXIS_Y, AXIS_Z, "REV-41-1326")


# ---------- motor plates (J7) ----------
def plate_outline():
    pts = circle(*MOT_A, 21) + circle(*MOT_B, 21) + circle(AXIS_Y, AXIS_Z, 10)
    for y, z in SPACERS:
        pts += circle(y, z, 6, 24)
    pts += [(-110, BEAM_Z1), (-70, BEAM_Z1)]
    pts = [(min(max(y, -128.4), -53), max(z, BEAM_Z1)) for y, z in pts]
    return hull(pts)


FOOT_X = -108.0                     # the outer plate's foot screw; the inner plate hangs on its three spacers


def inner_plate():
    s = prism_x(plate_outline(), *INNER)
    for y, z in (MOT_A, MOT_B):
        s = cut(s, cylx(INNER[0] - 1, INNER[1] + 1, y, z, MOTOR_BOSS_HOLE / 2))
        for a in (60, 120, 240, 300):
            p = (y + 16 * cos(radians(a)), z + 16 * sin(radians(a)))
            s = cut(s, cylx(INNER[0] - 1, INNER[1] + 1, *p, M3_CLEAR / 2), cylx(INNER[0] - 1, INNER[0] + 3.2, *p, 3.1),
                    Solid.make_cone(3.1, 1.7, 1.4, Plane(origin=(INNER[0] + 3.19, *p), z_dir=(1, 0, 0))))
    s = cut(s, cylx(INNER[0] - 1, INNER[1] + 1, AXIS_Y, AXIS_Z, 3.6), cylx(INNER[1] - 3.05, INNER[1] + 1, AXIS_Y, AXIS_Z, BEARING_SEAT / 2))
    for y, z in SPACERS:
        s = cut(s, cylx(INNER[0] - 1, INNER[1] + 1, y, z, M3_CLEAR / 2), cylx(INNER[1] - 3.2, INNER[1] + 1, y, z, 3.1))
    return s


def outer_plate():
    x0, x1 = OUTER
    pts = plate_outline() + circle(-76.6, 184.4, 6, 24) + circle(-76.6, 200.4, 6, 24)
    s = prism_x(hull(pts), x0, x1)
    s = fuse(s, box(x1 - 0.01, -104, -103, -82.5, BEAM_Z1, BEAM_Z1 + 4))
    for y, z in SPACERS:
        s = fuse(s, cylx(x1 - 0.01, INNER[0], y, z, 4.5))
    for y, z in (MOT_A, MOT_B):          # blind seats: the stubs cannot leave
        s = cut(s, cylx(x1 - 3.05, x1 + 1, y, z, BEARING_SEAT / 2))
    s = cut(s, cylx(x0 - 1, x1 + 1, AXIS_Y, AXIS_Z, 3.6), cylx(x1 - 3.05, x1 + 1, AXIS_Y, AXIS_Z, BEARING_SEAT / 2))
    for y, z in SPACERS:
        s = cut(s, cylx(INNER[0] - 8, INNER[0] + 1, y, z, INSERT_D / 2))
    s = cut(s, box(x0 - 1, x1 + 1, -105.2, -84.0, 175.8, 197.0))                  # window for the slide's end bracket
    for z in (184.4, 200.4):
        s = cut(s, cylx(x0 - 1, x1 + 1, -76.6, z, M4_CLEAR / 2))
    s = cut(s, cylz(BEAM_Z1 - 1, BEAM_Z1 + 6, FOOT_X, BEAM_YC, M3_CLEAR / 2))
    return s


printed("motor plate", inner_plate(), None, up=(0, -90, 0), walls=5, infill=50)
printed("outer plate", outer_plate(), None, up=(0, -90, 0), walls=5, infill=50)
for i, (y, z) in enumerate(SPACERS):
    insert(f"spacer {i}", (INNER[0], y, z), (-1, 0, 0))
    screw(f"spacer {i}", (INNER[1] - 3.2, y, z), (-1, 0, 0), 8)
for z in (184.4, 200.4):
    screw(f"J7 channel {z:g}", (OUTER[1], -76.6, z), (-1, 0, 0), 12, 4)
    nut(f"J7 channel {z:g}", (-122.9, -76.6, z), (-1, 0, 0), 4, flat=(0, 1, 0))
screw("J7 foot outer", (FOOT_X, BEAM_YC, BEAM_Z1 + 4), (0, 0, -1), 8)
nut("J7 foot outer", (FOOT_X, BEAM_YC, BEAM_Z1 - 3.7), (0, 0, 1), flat=(0, 1, 0))


def slot_nut(name, x, face, axis):
    """M3 nut in an extrusion slot, 1.3 to 3.7 under the face; axis: the way out of the extrusion."""
    at = tuple(Vector(*face) - Vector(*axis) * 3.7)
    nut(name, at, axis, 3, flat=(0, 1, 0) if axis[2] else (0, 0, 1))


# ---------- top beam, bulkhead, side plates (J1 to J6) ----------
bought("top beam 353", extrusion(BEAM_X0, BEAM_X1, BEAM_YC, BEAM_ZC), "REV-41-1432, cut to 352.8", None, "sourced", mass_g=95, uses=0.84)
for x in (-136.4, -128.4, 168.4, 176.4):          # J6, through the cube's lower wall
    screw(f"J6 {x:g}", (x, BEAM_YC, BEAM_Z1 + 2.5), (0, 0, -1), 8)
    nut(f"J6 {x:g}", (x, BEAM_YC, BEAM_Z1 - 3.7), (0, 0, 1), flat=(0, 1, 0))

BULK_X = [s * v for s in (-1, 1) for v in (26, 78, 130)]


def bulkhead():
    s = box(-148, 148, BEAM_Y1, BEAM_Y1 + PLATE_T, 61, 128)
    for x in BULK_X:
        for z in (68.5, BEAM_ZC):
            s = cut(s, cyly(BEAM_Y1 - 1, BEAM_Y1 + 5, x, z, M3_CLEAR / 2))
    for x in (36, 44, -36, -44):                                 # ties for the motor leads
        s = cut(s, cyly(BEAM_Y1 - 1, BEAM_Y1 + 5, x, 100, 2.0))
    for x in (-104, 0, 104):                                      # lighter
        s = cut(s, cyly(BEAM_Y1 - 1, BEAM_Y1 + 5, x, 94, 17))
    return s


alu("bulkhead", bulkhead())
for x in BULK_X:
    for z, nm in ((68.5, "J1"), (BEAM_ZC, "J2")):
        screw(f"{nm} {x:g}", (x, BEAM_Y1 + PLATE_T, z), (0, -1, 0), 8)
        slot_nut(f"{nm} {x:g}", x, (x, BEAM_Y1, z), (0, 1, 0))

J3_Y = (-81.0, -60.0, -40.0)
PORT_Y, PORT_Z = -63.0, 76.0    # computed: in front of this and above this the plate would cover the drive's hubs (Y -62, Z 78.5)


def side_plate(x0, x1):
    s = prism_x([(-100, 61), (-30, 61), (-30, PORT_Z), (PORT_Y, PORT_Z), (PORT_Y, 170), (-91, 170), (-91, 130), (-100, 130)], x0, x1)
    for y in J3_Y:
        s = cut(s, cylx(x0 - 1, x1 + 1, y, 68.5, M3_CLEAR / 2))
    for z in (136.4, 152.4, 160.4):
        s = cut(s, cylx(x0 - 1, x1 + 1, -76.6, z, M4_CLEAR / 2))
    s = cut(s, cylx(x0 - 1, x1 + 1, BEAM_YC, BEAM_ZC, M3_CLEAR / 2))
    return s


for sx, side, x0, x1 in ((-1, "left", -171.4, -168.4), (1, "right", 184.4, 187.4)):
    alu(f"side plate {side}", side_plate(x0, x1))
    outer, d = (x0, (1, 0, 0)) if sx < 0 else (x1, (-1, 0, 0))
    for y in J3_Y:
        if sx > 0:
            bought(f"washer J3 head {-y:g}", cut(cylx(x1, x1 + 1, y, 68.5, 3.5), cylx(x1 - 1, x1 + 2, y, 68.5, 1.7)),
                   "M3 washer, 1 thick", None, "assumed", mass_g=0.2)
        screw(f"J3 {side} {-y:g}", (outer if sx < 0 else x1 + 1, y, 68.5), d, 12 if sx < 0 else 30)
        slot_nut(f"J3 {side} {-y:g}", None, (sx * 163, y, 68.5), (sx, 0, 0))
    for z in (136.4, 152.4, 160.4):
        screw(f"J4 {side} {z:g}", (outer, -76.6, z), d, 12, 4)
        inner = x1 + 2.5 if sx < 0 else x0 - 2.5
        nut(f"J4 {side} {z:g}", (inner, -76.6, z), d, 4, flat=(0, 1, 0))
    screw(f"J5 {side}", (outer, BEAM_YC, BEAM_ZC), d, 12)
spacer = box(169.4, 184.4, -88, -33, 61, 76)
for w, d0, d1 in ((3.5, -0.1, 1.3), (5.7, 1.2, 4.0)):
    for face, sg in ((169.4, 1), (184.4, -1)):
        spacer = cut(spacer, box(*sorted((face + sg * d0, face + sg * d1)), -89, -32, 68.5 - w / 2, 68.5 + w / 2))
for y in J3_Y:
    spacer = cut(spacer, cylx(168, 186, y, 68.5, M3_CLEAR / 2))
bought("spacer offcut 55", spacer, "REV-41-1432, offcut drilled 3.4", None, "computed", mass_g=15, uses=0.13)
for y in J3_Y:
    bought(f"washer J3 {-y:g}", cut(cylx(168.4, 169.4, y, 68.5, 3.5), cylx(168, 170, y, 68.5, 1.7)), "M3 washer, 1 thick", None, "assumed", mass_g=0.2)


# the arm cable's fixed tie (ruling 11), at the top of the left channel: through its top outer flange hole (Z 408.4) and
# over the channel's end. It stays inside X -177.4, where the top idler sweeps past.
CH_X = -SX + 8 - 24.0           # the channel's outer face, -168.4
tie = fuse(box(-177.2, -176.0, -78.4, -74.8, 407.6, 418.2), box(-176.01, CH_X + 3.5, -77.8, -75.4, 407.8, 409.0),
           box(-176.01, CH_X + 3.5, -77.8, -75.4, 416.8, 418.0), box(CH_X + 2.6, CH_X + 3.5, -77.8, -75.4, 408.99, 416.81))
bought("arm cable tie", tie, "zip tie, 2.5 wide", None, "assumed", mass_g=0.3)


# =====================================================================================
# Hang hooks and latch tab, on the arm's cross plate (J8, J9)
def slot(x, z0, z1):
    return box(x - 1.7, x + 1.7, PLATE_REAR - 0.5, FACE_Y + 0.5, z0, z1)


HOOK_SLOT_Z = (178.0, 189.0)        # low in the plate, so the hook bears on the rear face above its slot
LATCH_SLOT_Z = (197.5, 214.5)
CUTS = [("arm: cross plate", slot(sx * HOOK_X, *HOOK_SLOT_Z), "slot for a hang hook tab (J8)") for sx in (-1, 1)]
CUTS += [("arm: cross plate", slot(LATCH_X, *LATCH_SLOT_Z), "slot for the latch tab (J9)")]
TAB_END = FACE_Y + 8.0          # latch tab
HOOK_TAB_END = -126.8           # hook tabs stop short of lift motor B (rear face Y -126.4)
HOOK_TAB_Z = (178.5, 188.5)
HOOK_SCREW_Y, HOOK_SCREW_Z = -129.6, 183.5


def hook_profile():
    t_u, c_u, t30 = tan(radians(HOOK_UNDER)), cos(radians(HOOK_UNDER)), tan(radians(30))
    y0 = RUNG_Y - (RUNG_D / 2) / c_u - (RUNG_D / 2) * t_u                # rear lip inner face at the seat: rung tangent
    tip = y0 + HOOK_DEPTH * t_u                                          # undercut
    front_tip = tip + HOOK_GAP
    front = front_tip - 16 * t30                                         # front lip flared 30 deg
    back = y0 - 4.45
    low = SEAT_Z - HOOK_DEPTH
    # fillet R10 in the rear corner (smaller than the rung's radius, so the rung never touches it)
    R = 10.0
    c = (y0 + R * t_u + R / c_u, SEAT_Z - R)
    a0, a1 = 90.0, 180.0 + HOOK_UNDER
    arc = [(c[0] + R * cos(radians(a0 + (a1 - a0) * i / 8)), c[1] + R * sin(radians(a0 + (a1 - a0) * i / 8))) for i in range(9)]
    z0, z1 = HOOK_TAB_Z
    pts = [(PLATE_REAR, 212.0), (back, 212.0), (back, low - 8), (tip - 6, low - 8), (tip, low)]   # rear tip flared
    pts += arc[::-1]
    pts += [(front, SEAT_Z), (front_tip, SEAT_Z - 16), (front_tip + 7, SEAT_Z - 16), (front + 14, SEAT_Z),
            (-150, SEAT_Z), (PLATE_REAR, 176.0),
            (PLATE_REAR, z0), (HOOK_TAB_END - 0.8, z0), (HOOK_TAB_END, z0 + 0.8),
            (HOOK_TAB_END, z1 - 0.8), (HOOK_TAB_END - 0.8, z1), (PLATE_REAR, z1)]
    return pts


for sx, side in ((-1, "left"), (1, "right")):
    s = prism_x(hook_profile(), sx * HOOK_X - PLATE_T / 2, sx * HOOK_X + PLATE_T / 2)
    s = cut(s, cylx(sx * HOOK_X - 3, sx * HOOK_X + 3, HOOK_SCREW_Y, HOOK_SCREW_Z, M3_CLEAR / 2))
    alu(f"hang hook {side}", s, "lift")
    screw(f"J8 {side}", (sx * HOOK_X - PLATE_T / 2, HOOK_SCREW_Y, HOOK_SCREW_Z), (1, 0, 0), 8, 3, "lift")
    nut(f"J8 {side}", (sx * HOOK_X + PLATE_T / 2, HOOK_SCREW_Y, HOOK_SCREW_Z), (1, 0, 0), 3, "lift", flat=(0, 1, 0))

# the latch tab has a shoulder above and below its slot on the plate's rear face, so it cannot rock
tab = prism_x([(PLATE_REAR, 218.0), (-164, 218.0), (-164, 196.0), (-160, 192.0), (PLATE_REAR, 192.0), (PLATE_REAR, 197.6),
               (TAB_END - 2, 197.6), (TAB_END, 199.6), (TAB_END, 214.0), (PLATE_REAR, 214.0)],
              LATCH_X - PLATE_T / 2, LATCH_X + PLATE_T / 2)
pin_top = PIN_Z + HEX_AF / sqrt(3)
LATCH_HOLE = (PIN_Y - 3.5, PIN_Y + 3.5, pin_top + 0.5 - 9.0, pin_top + 0.5)     # 7 in Y, 9 in Z, long side below the pin
tab = cut(tab, box(LATCH_X - 3, LATCH_X + 3, *LATCH_HOLE), cylx(LATCH_X - 3, LATCH_X + 3, TAB_SCREW_Y, 206.0, M3_CLEAR / 2))
alu("latch tab", tab, "lift")
screw("J9", (LATCH_X + PLATE_T / 2, TAB_SCREW_Y, 206.0), (-1, 0, 0), 8, 3, "lift")
nut("J9", (LATCH_X - PLATE_T / 2, TAB_SCREW_Y, 206.0), (-1, 0, 0), 3, "lift", flat=(0, 1, 0))


# =====================================================================================
# Latch: printed bracket from the beam (J10), servo, horn, pin carrier, 5 hex pin
def servo_body(tip_z, x, y):
    """REV-41-3334, spline +Z, long end of the case toward +X."""
    def bx(u0, u1, v0, v1, h0, h1):
        return box(x - u1, x - u0, y + v0, y + v1, tip_z - h1, tip_z - h0)

    def cy(u, v, h0, h1, r):
        return cylz(tip_z - h1, tip_z - h0, x - u, y + v, r)

    s = fuse(bx(-30, 10, -10.07, 10.07, 5.7, 43.6), cy(0, 0, 4.2, 5.8, 6.0), cy(0, 0, 0, 4.3, 3.0),
             bx(-37, 17, -10.07, 10.07, 14.3, 17.1))
    for u, end in ((-34.8, -37.5), (14.7, 17.5)):
        for v in (-5, 5):
            s = cut(s, cy(u, v, 14, 17.5, 2.25), bx(*sorted((u, end)), v - 1.15, v + 1.15, 14, 17.5))
    return cut(s, cy(0, 0, -0.1, 6, 1.5))


bought("latch servo", servo_body(SPLINE_TIP, SPLINE_X, SPLINE_Y), "REV-41-3334", None, "sourced", mass_g=62)
EAR_TOP = SPLINE_TIP - 14.3          # top of the servo's flange
FLANGE_Z = SPLINE_TIP - 17.1         # its underside, on the pillars
# three of the four: a key cannot reach the fourth, under the inner pin ear
SERVO_HOLES = [(SPLINE_X - u, SPLINE_Y + v) for u, v in ((-34.8, -5), (14.7, -5), (14.7, 5))]
J10_X = (-154.0, -122.0)


def latch_bracket():
    zf = BEAM_Z0 - 0.4
    s = box(-162, -116, BEAM_Y0 - 5, BEAM_Y0, zf, BEAM_Z1)                        # foot on the beam's rear face
    s = fuse(s, box(-147, -129, -146, BEAM_Y0 - 4.99, zf, zf + 12))               # tongue under the slide end and the plate
    s = fuse(s, box(-172, -118, -150, -143, zf, FLANGE_Z))                        # wall behind the plate
    for x0, x1 in ((-172, -165.3), (-124.7, -118)):                               # servo pillars
        s = fuse(s, box(x0, x1, SPLINE_Y - 10, -149.99, zf, FLANGE_Z))
    for x0, x1 in ((-132.0, -127.4), (-122.6, -118.0)):                           # pin ears, 45 degrees underneath
        s = fuse(s, prism_x([(-143, FLANGE_Z - 0.01), (-150, FLANGE_Z - 0.01), (-150, 191.0), (-164, 205.0), (-164, 213.5), (-143, 213.5)], x0, x1))
        s = cut(s, hexx(x0 - 1, x1 + 1, PIN_Y, PIN_Z, HEX_AF + 0.25, 30))
    # the case passes down between the pillars, with 0.2 round it
    s = cut(s, box(SPLINE_X - 10.2, SPLINE_X + 30.2, SPLINE_Y - 10.3, SPLINE_Y + 10.3, zf - 1, SPLINE_TIP - 5.5))
    for x, y in SERVO_HOLES:
        s = cut(s, cylz(FLANGE_Z - 9, FLANGE_Z + 0.1, x, y, INSERT_D / 2))
    for x in J10_X:
        s = cut(s, tear_y(x, BEAM_ZC, M3_CLEAR / 2, -170, BEAM_Y0 + 1), tear_y(x, BEAM_ZC, 3.5, -176, BEAM_Y0 - 5))
    for x in (-160, -150, -140):                                                  # cable ties
        s = cut(s, tear_y(x, 160, 2.0, -152, -141))
    return s


printed("latch bracket", latch_bracket(), None, walls=5, infill=40)
for i, (x, y) in enumerate(SERVO_HOLES):
    insert(f"latch servo {i}", (x, y, FLANGE_Z), (0, 0, -1))
    screw(f"latch servo {i}", (x, y, EAR_TOP), (0, 0, -1), 8)
for x in J10_X:
    screw(f"J10 latch {x:g}", (x, BEAM_Y0 - 5, BEAM_ZC), (0, 1, 0), 10)
    slot_nut(f"J10 latch {x:g}", x, (x, BEAM_Y0, BEAM_ZC), (0, -1, 0))

# horn 1828: disc 40 x 3.5, boss 9 x 3.5 on the spline; crank screw in the hole 8 from the centre
crank = (SPLINE_X + CRANK_R * sin(radians(CRANK_A)), SPLINE_Y + CRANK_R * cos(radians(CRANK_A)))    # pin in
HZ0, HZ1 = SPLINE_TIP - 0.5, SPLINE_TIP + 3.0
horn = fuse(cylz(HZ0, HZ1, SPLINE_X, SPLINE_Y, 20), cylz(SPLINE_TIP - 4, HZ0 + 0.01, SPLINE_X, SPLINE_Y, 4.5))
horn = cut(horn, cylz(SPLINE_TIP - 5, SPLINE_TIP + 0.1, SPLINE_X, SPLINE_Y, 3.0), cylz(SPLINE_TIP, HZ1 + 1, SPLINE_X, SPLINE_Y, 4.25),
           cylz(0, 250, SPLINE_X, SPLINE_Y, 1.6), cylz(HZ0 - 1, HZ1 + 1, *crank, 1.25))
bought("latch horn", horn, "REV-41-1828", "horn", "sourced", mass_g=8)
screw("latch horn centre", (SPLINE_X, SPLINE_Y, SPLINE_TIP + 0.2), (0, 0, -1), 8, 3, "horn")
screw("latch crank", (crank[0], crank[1], HZ0), (0, 0, 1), 8, 3, "horn")

car = box(crank[0] - 4, crank[0] + 7, -167.5, -148.5, HZ1 + 0.3, 214)
car = cut(car, hexx(crank[0] - 1.7, crank[0] + 8, PIN_Y, PIN_Z, HEX_AF + 0.05, 30),
          box(crank[0] - 1.65, crank[0] + 1.65, -160, -151.5, HZ1, HZ0 + 8.5),          # yoke slot, along Y; 1 under the pin bore
          cyly(-168, -163.5, crank[0] + 3.2, PIN_Z, INSERT_D / 2), cyly(-163.6, PIN_Y, crank[0] + 3.2, PIN_Z, 1.7))
printed("latch pin carrier", car, "pin", walls=5, infill=80)
PIN_TIP = -118.5
pin = hexx(crank[0] - 1.7, PIN_TIP, PIN_Y, PIN_Z, HEX_AF, 30) & fuse(        # 1.2 chamfer on the engaging end
    cylx(crank[0] - 3, PIN_TIP - 1.2, PIN_Y, PIN_Z, 3.0),
    Solid.make_cone(3.0, 1.7, 1.2, Plane(origin=(PIN_TIP - 1.2, PIN_Y, PIN_Z), z_dir=(1, 0, 0))))
bought("latch pin", solid(pin), "REV-41-1347, cut to 32", "pin", "sourced", mass_g=5, uses=0.45)
insert("latch pin grub", (crank[0] + 3.2, -167.5, PIN_Z), (0, 1, 0), 3, "pin")
screw("latch pin grub", (crank[0] + 3.2, -167.5, PIN_Z), (0, 1, 0), 8, 3, "pin")


# =====================================================================================
# Lift home touch sensor on its post (J10)
SENS_X = BTN_X - 5.6                 # flange middle; the button is 5.6 from it
S0 = 175.0 - 15.9                    # flange back: button top at the cross plate's lower edge at lift 0
SENS_HOLES = (SENS_X - 16, SENS_X + 16)


def sensor():
    s = box(SENS_X - 23, SENS_X + 23, SENS_Y - 7.5, SENS_Y + 7.5, S0, S0 + 3)
    s = fuse(s, box(SENS_X - 12, SENS_X + 12, SENS_Y - 7.5, SENS_Y + 7.5, S0 + 2.99, S0 + 14),
             box(BTN_X - 4, BTN_X + 4, SENS_Y - 5, SENS_Y + 5, S0 + 13.99, S0 + 15.9))
    for x in SENS_HOLES:
        s = cut(s, cylz(S0 - 1, S0 + 4, x, SENS_Y, M3_CLEAR / 2))
    return s


bought("lift home touch sensor", sensor(), "REV-31-1425", None, "sourced", mass_g=10)
J10S_X = (37.0, 74.0)


def sensor_post():
    zf = BEAM_Z0 - 0.4
    s = box(30, 81, BEAM_Y0 - 5, BEAM_Y0, zf, BEAM_Z1)
    s = fuse(s, box(46, 65, -131, BEAM_Y0 - 4.99, zf, zf + 10))
    s = fuse(s, box(30.5, 79, -141.5, -130, zf, S0))
    s = fuse(s, prism_x([(-130.01, S0 - 9), (-126.5, S0 - 5.5), (-126.5, S0), (-130.01, S0)], 30.5, 79))
    for x in SENS_HOLES:
        s = cut(s, cylz(S0 - 9, S0 + 0.1, x, SENS_Y, INSERT_D / 2))
    for x in J10S_X:
        s = cut(s, tear_y(x, BEAM_ZC, M3_CLEAR / 2, -150, BEAM_Y0 + 1), tear_y(x, BEAM_ZC, 3.5, -150, BEAM_Y0 - 5))
    for x in (50, 60):
        s = cut(s, tear_y(x, 140, 2.0, -142, -129))
    return s


printed("sensor post", sensor_post(), None, walls=4, infill=40)
for x in SENS_HOLES:
    insert(f"sensor {x:g}", (x, SENS_Y, S0), (0, 0, -1))
    screw(f"sensor {x:g}", (x, SENS_Y, S0 + 3), (0, 0, -1), 8)
for x in J10S_X:
    screw(f"J10 sensor {x:g}", (x, BEAM_Y0 - 5, BEAM_ZC), (0, 1, 0), 10)
    slot_nut(f"J10 sensor {x:g}", x, (x, BEAM_Y0, BEAM_ZC), (0, -1, 0))

# =====================================================================================
# Field: the RUNG where the hooks seat it, in the robot's frame
add("rung", "field", cylx(-RUNG_LONG / 2, RUNG_LONG / 2, RUNG_Y, RUNG_Z, RUNG_D / 2), moves="rung", poses=HANG)
add("TILES", "field", box(-400, 400, -260, 120, -10, 0))

# ---------- neighbours ----------
PARTS += neighbours(__file__, "drive")
_arm = ("cross plate", "screw carriage", "screw cheek", "nut cheek", "left cheek", "right cheek", "Core Hex")
for p in neighbours(__file__, "arm"):
    n = p["name"].split(": ", 1)[1]
    if n.startswith(_arm):               # these ride on the carriages: take them back from the start pose to lift 0
        s = Location((0, 0, -LIFTS["start"])) * p["solid"]
        if n == "cross plate":
            for _, tool, _ in CUTS:
                s = cut(s, tool)
        PARTS.append(p | {"solid": s, "moves": "lift"})


# =====================================================================================
def about_z(x, y, deg):
    return Location((x, y, 0)) * Location((0, 0, 0), (0, 0, deg)) * Location((-x, -y, 0))


def pose(name):
    e = LIFTS[name]
    up = lambda f: Location((0, 0, e * f))
    out = {"s1": up(0.25), "s2": up(0.5), "s3": up(0.75), "lift": up(1), "rung": up(1)}
    if name != "hang_end":           # latch open: pin drawn back, crank turned the other way
        out["pin"] = Location((-PIN_TRAVEL, 0, 0))
        out["horn"] = about_z(SPLINE_X, SPLINE_Y, 2 * CRANK_A)     # positive Z turn moves the crank from +X to -X
    return out


POSES = {k: pose(k) for k in LIFTS}

OK = [
    ("screw motor *", "lift motor *", "screw in the motor's tapped hole"),
    ("screw pulley *", "pulley hub *", "screw in the hub's tapped M4 hole"),
    ("screw latch horn centre", "latch servo", "screw in the spline"),
    ("screw latch crank", "latch horn", "screw in the horn's tapped hole"),
    ("screw J5 *", "top beam 353", "screw tapped into the extrusion's end hole"),
    ("arm: screw carriage *", "slide carriage *", "screw in the carriage's tapped hole"),
    ("gear 45T *", "gear 45T *", "meshing teeth, simplified profile"),
]


# =====================================================================================
# 1:1 DXF of every aluminium part, from the solids above (mm): python model.py
if __name__ == "__main__":
    from build123d import ExportDXF, Unit
    out = Path(__file__).resolve().parent / "dxf"
    out.mkdir(exist_ok=True)
    for p in PARTS:
        if not str(p.get("part", "")).startswith("SpeedyMetals-2406") or p["name"].startswith(("arm:", "drive:")):
            continue
        size = p["solid"].bounding_box().size
        turn = (-90, 0, 0) if size.Y < 4 else (0, -90, 0)        # lay the plate's thickness along Z
        flat = Location((0, 0, 0), turn) * p["solid"]
        face = max(flat.faces(), key=lambda f: f.area)
        face = Location((0, 0, -face.center().Z)) * face
        bb = face.bounding_box()
        face = Location((-bb.min.X, -bb.min.Y, 0)) * face
        dxf = ExportDXF(unit=Unit.MM)
        dxf.add_shape(face)
        path = out / (p["name"].replace(" ", "-") + ".dxf")
        dxf.write(path)
        print(f"{path.name}: {bb.size.X:.2f} x {bb.size.Y:.2f} mm, {len(face.inner_wires())} holes")
