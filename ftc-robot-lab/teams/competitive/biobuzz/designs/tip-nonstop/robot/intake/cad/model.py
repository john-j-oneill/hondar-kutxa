"""Intake of tip-nonstop: finger roller, cheeks, chain drive and funnel. Millimetres. X right, Y forward, Z up.

Positions come from ../../interfaces.md. Left is -X: the motor, chain and guard are there.
"""
import sys
from math import sin, cos, radians, hypot, sqrt, pi
from pathlib import Path
from build123d import Solid, Face, Wire, Vector, Plane, Location

sys.path.insert(0, str(Path(__file__).resolve().parents[7] / "scripts"))
from robot import neighbours

# ---------------------------------------------------------------- clearances (assumed, for an H2D)
BEARING_SEAT = 9.10
SCREW_CLEAR = 3.40
CBORE_D = 6.40
INSERT_HOLE, INSERT_L = 4.00, 4.0       # M3 heat-set insert
HEX_BORE = 5.20                         # printed bore on 5 mm hex (flats)
SHAFT_HOLE = 6.5                        # plain hole beyond a bearing seat
SQ_BORE = 8.10                          # TPU disc on the 8 square tube: a light grip
SQ_SOCKET = 8.20                        # PETG end hub on the tube
SLIDE = 0.15                            # bearing block in its slot, each side

# ---------------------------------------------------------------- balls (field.md; spread assumed)
BALLS = {"small pollen": 67.3, "big nectar": 95.3}
BALL_GAP = 0.05

# ---------------------------------------------------------------- roller (interfaces.md)
AXLE = (160.0, 127.0)                   # (Y, Z)
CORE_R, TIP_R = 6.5, 74.0
TUBE, TUBE_WALL = 8.0, 1.0              # bought: square tube 8 x 8 x 1, 6061-T6 (to buy)
PITCH_X, DISC_W = 12.0, 11.6
SLOTS = 24                              # x from -144 to 144
NO_DISC = (-48.0, -12.0, 0.0, 36.0)     # left edges of the slots the ramp's first finger roller uses
FINGER_W, FINGER_T0, FINGER_T1 = 11.4, 3.0, 2.4
FINGERS = (60, 180, 300)                # degrees from the snap slit
SLIT = 6.0                              # opening the tube snaps through
HUB_X0, HUB_X1 = 144.2, 158.7           # end hubs
TUBE_X = 150.5
SHAFT_L, SHAFT_R = -182.0, 178.0
SPAN = 326.0                            # computed: between the bearings' middles

# ---------------------------------------------------------------- cheeks, brace
CH_IN, CH_OUT = 161.0, 167.0
CH_Y0, CH_Y1, CH_Z0, CH_Z1 = 105.0, 215.0, 70.0, 256.0
SLOT_H, SLOT_Y0 = 8.0, 152.0            # half height and rear end of the bearing block's slot
FL_T = 3.0                              # block flange on the cheek's outer face
BLOCK_SCREWS = [(186.0, AXLE[1] - 13.5), (186.0, AXLE[1] + 13.5)]
BRACE_Y, BRACE_Z, BRACE_X = (200.0, 215.0), (196.0, 211.0), 161.0
BRACE_SCREWS = [(202.5, 198.5), (212.5, 208.5)]
PLATE_SCREWS = [(y, z) for y in (115.0, 150.0, 190.0) for z in (80.0, 98.0)]
GUARD_SCREWS = [(139.0, 167.0), (146.0, 215.0)]

# ---------------------------------------------------------------- drive
MOTOR = (175.0, 233.9)                  # (Y, Z): 107.95 from the axle = 44 links of #25 with two 10 tooth
ADJ = 1.5                               # motor slots, upward
MOTOR_AF, MOTOR_L = 38.0, 110.0         # sourced REV-41-1600, two cartridges
MOTOR_CAP_D, MOTOR_CAP_L = 38.8, 12.0
MOTOR_BOSS_D, MOTOR_BOSS_L = 22.0, 6.0
MOTOR_SOCKET, MOTOR_SET_AT = 10.0, 4.3  # sourced model
# the upper four of the face's six holes (32 circle), so no key has to pass the chain
MOTOR_SCREWS = [(MOTOR[0] + 16 * cos(radians(a)), MOTOR[1] + 16 * sin(radians(a))) for a in (0, 60, 120, 180)]
CB_MOTOR = 1.2                          # head counterbore, so it stays clear of the guard
SPR_PD, SPR_OD, SPR_W, SPR_PLATE, SPR_BOSS = 20.55, 23.36, 15.0, 2.8, 9.0   # sourced REV-41-1338 model
CHAIN_X, CHAIN_W, CHAIN_H = 174.5, 7.8, 5.8       # width and height assumed
LINKS = 44

# ---------------------------------------------------------------- funnel
F0 = (69.7, 72.6)                       # channel floor at its entrance (launcher)
SL = radians(46.0)
T = (-cos(SL), sin(SL))                 # up the ramp
N = (sin(SL), cos(SL))                  # out of the floor
FLOOR_T = 4.0
FLOOR_END = 72.0                        # mm down the floor from the channel entrance: end of the PETG
LIP_S0, LIP_S1 = 50.0, 92.9             # TPU lip under the floor's front edge
LIP_T, TIP_T = 4.4, 1.4
LIP_SCREW_S = 57.0
LIP_SCREW_X = (16.0, 72.0, 124.0)
WALL_T = 3.8
TAB_X = (146.0, 149.0)
TAB_SCREWS = [(146.0, 30.0), (146.0, 60.0)]
TAB_CB = 1.0


def floor(s, n=0.0):
    "(Y, Z) of the point s mm DOWN the floor from the channel entrance, n out of it."
    return (F0[0] - s * T[0] + n * N[0], F0[1] - s * T[1] + n * N[1])


def yback(x):
    return 87.4 + (abs(x) - 78.2) / 1.413


# ================================================================ helpers
def xcyl(x0, x1, c, r):
    x0, x1 = sorted((x0, x1))
    return Solid.make_cylinder(r, x1 - x0, Plane(origin=(x0, c[0], c[1]), z_dir=(1, 0, 0)))


def prism(pts, x0, x1):
    x0, x1 = sorted((x0, x1))
    w = Wire.make_polygon([Vector(x0, y, z) for y, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(x1 - x0, 0, 0))


def plan(pts, z0, z1):
    "Prism standing on a polygon of (X, Y)."
    w = Wire.make_polygon([Vector(x, y, z0) for x, y in pts], close=True)
    return Solid.extrude(Face(w), Vector(0, 0, z1 - z0))


def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1))
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane((x0, y0, z0)))


def hexpts(c, af):
    r = af / 2 / cos(pi / 6)
    return [(c[0] + r * cos(i * pi / 3), c[1] + r * sin(i * pi / 3)) for i in range(6)]


def hexbar(x0, x1, c, af=5.0):
    return prism(hexpts(c, af), x0, x1)


def sq(c, a, x0, x1):
    h = a / 2
    return box(x0, x1, c[0] - h, c[0] + h, c[1] - h, c[1] + h)


def hull(circles, n=36):
    pts = sorted({(round(c[0] + r * cos(2 * pi * i / n), 4), round(c[1] + r * sin(2 * pi * i / n), 4))
                  for c, r in circles for i in range(n)})

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out
    lo, up = half(pts), half(pts[::-1])
    return lo[:-1] + up[:-1]


def one(s, what):
    sols = s.solids()
    big = max(sols, key=lambda q: q.volume)
    lost = sum(q.volume for q in sols) - big.volume
    assert lost < 1.0, f"{what}: {lost:.0f} mm3 came loose"
    return big


def fuse(what, *s):
    return one(s[0].fuse(*s[1:]).clean(), what)


def cut(what, s, *tools):
    return one(s.cut(*tools), what)


PARTS, OK = [], []
ROLL = "roller"
FITTED = None     # poses of things that come off before the roller comes out; set below


def printed(name, solid, up, material="PETG", walls=4, infill=30, **kw):
    PARTS.append({"name": name, "kind": "printed", "solid": solid, "material": material, "up": up,
                  "walls": walls, "infill": infill, "qty": 1, **kw})


def bought(name, solid, part, basis="assumed", **kw):
    if not part.startswith(("REV-", "Adafruit-")):
        part += " (to choose)"
    PARTS.append({"name": name, "kind": "bought", "solid": solid, "part": part, "basis": basis, **kw})


def screw_x(name, seat, c, sx, length, **kw):
    "M3 along X. seat = X under the head; sx = +1 if the head is on the +X side."
    head = cut(name, xcyl(seat, seat + 3 * sx, c, 2.75), xcyl(seat + sx, seat + 3 * sx, c, 1.25))
    bought(f"screw {name}", fuse(name, head, xcyl(seat, seat - length * sx, c, 1.5)), f"M3x{length} socket head", "assumed", **kw)


def insert_x(name, x0, x1, c, **kw):
    bought(f"insert {name}", cut(name, xcyl(x0, x1, c, INSERT_HOLE / 2), xcyl(x0, x1, c, 1.5)), "M3 heat-set insert, 4 long", **kw)


# ================================================================ roller
def rot(c, deg, r, w=0.0):
    "Point r out and w across from axle c, at deg from +Y toward +Z."
    a = radians(deg)
    return (c[0] + r * cos(a) - w * sin(a), c[1] + r * sin(a) + w * cos(a))


def disc(x0, turn, fingers=True):
    "Snap-on finger disc: square bore, slit on one face. turn = 0, 90, 180 or 270."
    body = [xcyl(x0, x0 + DISC_W, AXLE, CORE_R)]
    if fingers:
        for a in FINGERS:
            d = a + turn
            body.append(prism([rot(AXLE, d, 5.0, -FINGER_T0 / 2), rot(AXLE, d, TIP_R, -FINGER_T1 / 2),
                               rot(AXLE, d, TIP_R, FINGER_T1 / 2), rot(AXLE, d, 5.0, FINGER_T0 / 2)],
                              x0 + (DISC_W - FINGER_W) / 2, x0 + (DISC_W + FINGER_W) / 2))
    s = fuse("disc", *body)
    slit = prism([rot(AXLE, turn, 0, -SLIT / 2), rot(AXLE, turn, 8.0, -SLIT / 2), rot(AXLE, turn, 8.0, SLIT / 2), rot(AXLE, turn, 0, SLIT / 2)],
                 x0 - 1, x0 + DISC_W + 1)
    return cut("disc", s, sq(AXLE, SQ_BORE, x0 - 1, x0 + DISC_W + 1), slit)


k_disc = 0
for k in range(SLOTS):
    x0 = -144.0 + PITCH_X * k
    mid = x0 + PITCH_X / 2
    if x0 in NO_DISC:
        printed(f"roller spacer {k}", disc(x0 + 0.2, 90 * (k % 4), False), (0, -90, 0), material="TPU", walls=3, infill=30, moves=ROLL)
    else:
        printed(f"finger disc {k}", disc(x0 + 0.2, 90 * (k_disc % 4)), (0, -90, 0), material="TPU", walls=3, infill=25, soft=True, moves=ROLL)
        k_disc += 1

bought("roller tube", cut("tube", sq(AXLE, TUBE, -TUBE_X, TUBE_X), sq(AXLE, TUBE - 2 * TUBE_WALL, -TUBE_X, TUBE_X)),
       "square tube 8 x 8 x 1, aluminium 6061-T6, 301 long", "assumed", moves=ROLL, mass_g=23)
bought("roller shaft", hexbar(SHAFT_L, SHAFT_R, AXLE), "REV-41-1362 5 mm hex, cut to 360", "computed", moves=ROLL, uses=0.9)

SET_X = 154.8
for side, lab in ((1, "right"), (-1, "left")):
    h = cut("end hub", xcyl(side * HUB_X0, side * HUB_X1, AXLE, 8.0), sq(AXLE, SQ_SOCKET, *sorted((side * (HUB_X0 - 1), side * (TUBE_X + 0.2)))),
            hexbar(*sorted((side * HUB_X0, side * (HUB_X1 + 1))), AXLE, HEX_BORE),
            *([Solid.make_cylinder(INSERT_HOLE / 2, 8.0, Plane(origin=(SET_X, AXLE[0], AXLE[1] + 1.0), z_dir=(0, 0, 1)))] if side > 0 else []))
    printed(f"roller end hub {lab}", h, (0, 90 * side, 0), infill=60, walls=5, moves=ROLL)

# the right hub is the only thing clamped to the shaft inside; with the collar outside it straddles the right bearing
_ins = Solid.make_cylinder(INSERT_HOLE / 2, INSERT_L, Plane(origin=(SET_X, AXLE[0], AXLE[1] + 3.9), z_dir=(0, 0, 1)))
bought("insert hub set", cut("i", _ins, Solid.make_cylinder(1.5, 6, Plane(origin=(SET_X, AXLE[0], AXLE[1] + 3), z_dir=(0, 0, 1)))),
       "M3 heat-set insert, 4 long", moves=ROLL)
bought("screw hub set", Solid.make_cylinder(1.5, 6.0, Plane(origin=(SET_X, AXLE[0], AXLE[1] + 2.5), z_dir=(0, 0, 1))),
       "M3x6 set screw", moves=ROLL)


def bearing(name, side, long):
    b = fuse(name, xcyl(side * CH_IN, side * (CH_IN + (9 if long else 3)), AXLE, 4.5), xcyl(side * (CH_IN - 2), side * CH_IN, AXLE, 6.5))
    bought(f"bearing {name}", cut(name, b, hexbar(-200, 200, AXLE)),
           "REV-41-1329 through bore bearing long" if long else "REV-41-1326 through bore bearing short", "sourced", moves=ROLL, mass_g=1.0)


bearing("roller left", -1, False)
bearing("roller right", 1, True)


def block(side):
    y0, z = SLOT_Y0, AXLE[1]
    tongue = box(side * CH_IN, side * CH_OUT, y0, CH_Y1, z - SLOT_H + SLIDE, z + SLOT_H - SLIDE)
    fl = prism([(y0, z - SLOT_H), (174, z - 18), (193, z - 18), (CH_Y1, z - SLOT_H + SLIDE),
                (CH_Y1, z + SLOT_H - SLIDE), (193, z + 18), (174, z + 18), (y0, z + SLOT_H)], side * CH_OUT, side * (CH_OUT + FL_T))
    s = fuse("block", tongue, fl)
    tools = [xcyl(side * (CH_OUT - 1), side * 200, c, SCREW_CLEAR / 2) for c in BLOCK_SCREWS]
    if side > 0:      # long bearing: seat right through, collar thrusts on the bearing's end
        tools.append(xcyl(side * (CH_IN - 1), side * 200, AXLE, BEARING_SEAT / 2))
    else:             # short bearing: seat, 45 degree step, then the face the sprocket's boss thrusts on
        d, r = CH_IN + 3.2, SHAFT_HOLE / 2
        tools += [xcyl(side * (CH_IN - 1), side * d, AXLE, BEARING_SEAT / 2),
                  Solid.make_cone(BEARING_SEAT / 2, r, BEARING_SEAT / 2 - r, Plane(origin=(side * d, *AXLE), z_dir=(side, 0, 0))),
                  xcyl(side * d, side * CH_OUT, AXLE, r), xcyl(side * CH_OUT, side * 200, AXLE, 5.0)]
    return cut("block", s, *tools)


for side, lab in ((1, "right"), (-1, "left")):
    printed(f"bearing block {lab}", block(side), (0, 90 * side, 0), walls=5, infill=60, moves=ROLL)

collar = cut("collar", xcyl(170.0, 178.0, AXLE, 6.5), xcyl(170, 178, AXLE, 3.0),
             Solid.make_cylinder(1.23, 6.5, Plane(origin=(174.0, *AXLE), z_dir=(0, 0, 1))))
bought("collar roller", collar, "REV-41-1327 shaft collar", "sourced", moves=ROLL)


def sprocket(name, c, **kw):
    s = fuse(name, xcyl(-CHAIN_X - SPR_PLATE / 2, -CHAIN_X + SPR_PLATE / 2, c, SPR_OD / 2), xcyl(-167.0, -182.0, c, SPR_BOSS / 2))
    bought(f"sprocket {name}", cut(name, s, hexbar(-200, 0, c)), "REV-41-1338 10 tooth #25", "sourced", mass_g=5, **kw)


sprocket("roller", AXLE, moves=ROLL)
sprocket("motor", MOTOR)

# ================================================================ motor, stub, chain
def motor():
    face, c = -CH_IN, MOTOR
    r = MOTOR_AF / 2 / cos(pi / 6)
    body = prism([(c[0] + r * cos(i * pi / 3 + pi / 2), c[1] + r * sin(i * pi / 3 + pi / 2)) for i in range(6)], face, face + MOTOR_L)
    boss = xcyl(face - MOTOR_BOSS_L, face, c, MOTOR_BOSS_D / 2)
    m = fuse("motor", body, boss, xcyl(face + MOTOR_L - MOTOR_CAP_L, face + MOTOR_L, c, MOTOR_CAP_D / 2))
    tip = face - MOTOR_BOSS_L
    m = cut("motor", m, hexbar(tip, tip + MOTOR_SOCKET, c, 5.05), xcyl(tip, tip + 2, c, 4.5),
            Solid.make_cylinder(1.5, MOTOR_BOSS_D / 2, Plane(origin=(tip + MOTOR_SET_AT, *c), z_dir=(0, 0, 1))),
            *[xcyl(face, face + 7, q, 1.5) for q in MOTOR_SCREWS])
    bought("intake motor", m, "REV-41-1600 UltraPlanetary HD Hex", "sourced")


motor()
bought("motor stub shaft", hexbar(-182.0, -(CH_IN + MOTOR_BOSS_L - MOTOR_SOCKET), MOTOR), "REV-41-1347 5 mm hex, 25 mm piece", "computed", uses=0.34)
for i, c in enumerate(MOTOR_SCREWS):
    screw_x(f"motor {i}", -(CH_OUT - CB_MOTOR), c, -1, 10)


def band(r_out, r_in, x0, x1, centres):
    s = prism(hull([(c, r_out) for c in centres], 60), x0, x1)
    return s.cut(prism(hull([(c, r_in) for c in centres], 60), x0 - 1, x1 + 1)) if r_in else s


_v = (MOTOR[0] - AXLE[0], MOTOR[1] - AXLE[1])
CENTRES = hypot(*_v)
CHAIN_LEN = 2 * CENTRES + 10 * 6.35
bought("chain", one(band(SPR_PD / 2 + CHAIN_H / 2, SPR_PD / 2 - CHAIN_H / 2, -CHAIN_X - CHAIN_W / 2, -CHAIN_X + CHAIN_W / 2, [AXLE, MOTOR]), "chain"),
       f"REV-41-1365 #25 chain, {LINKS} links", "computed", uses=LINKS / 480, poses="fitted", mass_g=39)

# ================================================================ cheeks
COVER_SIDE = {1: (150.0, 222.0), -1: (134.0, 237.0)}                    # (Y, Z) of the roller cover's screw through each cheek
def cheek(side):
    s = prism([(CH_Y0, CH_Z0), (CH_Y1, CH_Z0), (CH_Y1, CH_Z1), (140, CH_Z1), (CH_Y0, 200)], side * CH_IN, side * CH_OUT)
    X = lambda c, d: xcyl(side * (CH_IN - 1), side * (CH_OUT + 1), c, d / 2)
    tools = [box(side * (CH_IN - 1), side * (CH_OUT + 1), SLOT_Y0 - 0.3, CH_Y1 + 1, AXLE[1] - SLOT_H, AXLE[1] + SLOT_H)]
    tools += [X(c, INSERT_HOLE) for c in BLOCK_SCREWS]
    tools += [X(c, SCREW_CLEAR) for c in PLATE_SCREWS + BRACE_SCREWS]
    # zip ties for the motor lead, down the rear edge of the left cheek (both cheeks have them: one print file each anyway)
    tools += [X((y, z + d), 4.0) for y, z in ((112.0, 185.0), (112.0, 140.0), (112.0, 120.0)) for d in (-4, 4)]
    tools.append(X(COVER_SIDE[side], SCREW_CLEAR))
    if side < 0:
        tools.append(prism(hull([(MOTOR, 11.2), ((MOTOR[0], MOTOR[1] + ADJ), 11.2)]), side * (CH_IN - 1), side * (CH_OUT + 1)))
        for c in MOTOR_SCREWS:
            for r, a, b in ((SCREW_CLEAR / 2, CH_IN - 1, CH_OUT + 1), (CBORE_D / 2, CH_OUT - CB_MOTOR, CH_OUT + 1)):
                tools.append(prism(hull([(c, r), ((c[0], c[1] + ADJ), r)]), side * a, side * b))
        tools += [X(c, INSERT_HOLE) for c in GUARD_SCREWS]
        # key hole from the top edge to the motor's set screw (its angle on the motor is assumed)
        xs = CH_IN + MOTOR_BOSS_L - MOTOR_SET_AT
        tools.append(Solid.make_cylinder(1.6, CH_Z1 - MOTOR[1], Plane(origin=(side * xs, MOTOR[0], MOTOR[1]), z_dir=(0, 0, 1))))
    return cut("cheek", s, *tools)


for side, lab in ((1, "right"), (-1, "left")):
    printed(f"cheek {lab}", cheek(side), (0, -90 * side, 0), walls=5, infill=40)

brace = box(-BRACE_X, BRACE_X, *BRACE_Y, *BRACE_Z)
mid = ((BRACE_Y[0] + BRACE_Y[1]) / 2, (BRACE_Z[0] + BRACE_Z[1]) / 2)
brace = cut("brace", brace, *[xcyl(-200, 200, (mid[0] + a, mid[1] + b), 1.25) for a, b in ((0, 0), (5, 5), (-5, -5), (5, -5), (-5, 5))],
            *[box(-200, 200, mid[0] + a0, mid[0] + a1, mid[1] + b0, mid[1] + b1)
              for a0, a1, b0, b1 in ((-1.75, 1.75, 2.0, 8), (-1.75, 1.75, -8, -2.0), (2.0, 8, -1.75, 1.75), (-8, -2.0, -1.75, 1.75),
                                     (-2.85, 2.85, 3.5, 6.3), (-2.85, 2.85, -6.3, -3.5), (3.5, 6.3, -2.85, 2.85), (-6.3, -3.5, -2.85, 2.85))])
bought("top brace", brace, "REV-41-1432 15 mm extrusion, cut to 322", "sourced", uses=0.77, mass_g=round(brace.volume * 2.7e-3, 1))
OK.append(("screw brace *", "top brace", "self-tapped into the end holes"))

for side, lab in ((1, "right"), (-1, "left")):
    for i, c in enumerate(BRACE_SCREWS):
        screw_x(f"brace {lab} {i}", side * CH_OUT, c, side, 10)
    for i, c in enumerate(BLOCK_SCREWS):
        screw_x(f"block {lab} {i}", side * (CH_OUT + FL_T), c, side, 8, poses="fitted")
        insert_x(f"block {lab} {i}", side * (CH_OUT - INSERT_L), side * CH_OUT, c)
    for i, c in enumerate(PLATE_SCREWS):
        screw_x(f"cheek plate {lab} {i}", side * CH_OUT, c, side, 10)

# ================================================================ cover over the roller (G407): nothing from the HIVE rests on the fingers
# Right piece: one slope from the right bay roof's front edge down over the brace. Left piece: a ridge over the motor and its plugs.
COVER_T, COVER_SPLIT = 1.8, -25.0
COVER_R = [(103.0, 245.6), (215.0, 213.8)]                                # (Y, Z) of the top face
COVER_L = [(103.0, 245.6), (175.0, 260.5), (196.0, 249.0), (215.0, 214.0)]
BRACE_NUT_Y, NUT_SEAT = 207.5, 214.0
COVER_BRACE_X = {1: (-12.0, 90.0), -1: (-90.0,)}                     # screws down into nuts in the brace's top slot
LID_SLOPE = (278.9 - 204.1) / (151.2 - 79.0)                              # the launcher lid's top face


def shell(line, x0, x1):
    "A sheet COVER_T thick (measured upright, so never thinner than COVER_T * cos of its slope) under the line."
    out = []
    for (y0, z0), (y1, z1) in zip(line, line[1:]):
        k = hypot(y1 - y0, z1 - z0) / (y1 - y0)
        t = min(COVER_T * k, 3.2)
        out.append(prism([(y0, z0), (y1, z1), (y1, z1 - t), (y0, z0 - t)], x0, x1))
        out.append(xcyl(x0, x1, (y1, z1 - t / 2 - 0.2), t / 2 - 0.2)) if y1 < line[-1][0] else None
    return out


def slots(x0, x1, line):
    "6 wide along the fall line, so the drivers see in and a ball rolls across them."
    tools = []
    x = x0
    while x + 6 <= x1:
        tools.append(box(x, x + 6, line[0], line[1], 195, 290))
        x += 12.0
    return tools


def lid_room():
    z = lambda y: 278.9 - (y - 79.0) * LID_SLOPE + 0.4
    return prism([(60, 150), (170, 150), (170, z(170)), (60, z(60))], -56.5, 56.5)


def top_of(line, y):
    for (y0, z0), (y1, z1) in zip(line, line[1:]):
        if y0 <= y <= y1:
            return z0 + (z1 - z0) * (y - y0) / (y1 - y0)


for side, lab, line in ((1, "right", COVER_R), (-1, "left", COVER_L)):
    x0, x1 = (COVER_SPLIT, BRACE_X) if side > 0 else (-BRACE_X, COVER_SPLIT)
    bits = shell(line, x0, x1)
    y, z = COVER_SIDE[side]
    under = lambda a: (a, top_of(line, a) - 0.5)      # inside the sheet, so nothing stands proud of the face on the bed
    tab = prism([(y - 5.0, z - 4.5), (y + 5.0, z - 4.5), under(y + 5.0), under(y - 5.0)], side * 155.0, side * BRACE_X)
    bits.append(tab)
    holes = COVER_BRACE_X[side]
    if side > 0:
        bits += [prism([(202.0, BRACE_Z[1]), (213.0, BRACE_Z[1]), under(213.0), under(202.0)], bx - 6, bx + 6) for bx in holes]
        # a rib down the free edge
        bits.append(prism([(112.0, top_of(line, 112.0) - 6.0), (210.0, top_of(line, 210.0) - 6.0), under(210.0), under(112.0)], x0, x0 + 2.0))
    else:
        bits.append(box(x0, x1, 200.0, 215.0, BRACE_Z[1], NUT_SEAT))      # a foot the whole width: prints on its side
    s = fuse(f"cover {lab}", *bits)
    tools = [xcyl(side * 154.0, side * 162.0, (y, z), INSERT_HOLE / 2), lid_room(),
             box(-200, 200, 215.0, 240, 150, 300), box(-200, 200, 200.0, 240, 150, BRACE_Z[1])]
    for bx in holes:
        tools += [Solid.make_cylinder(SCREW_CLEAR / 2, 80, Plane(origin=(bx, BRACE_NUT_Y, 190), z_dir=(0, 0, 1))),
                  Solid.make_cylinder(3.3, 60, Plane(origin=(bx, BRACE_NUT_Y, NUT_SEAT), z_dir=(0, 0, 1)))]
    tools += slots(x0 + 6, x1 - 14, (118.0, 190.0)) if side > 0 else []      # the left one is over the motor
    printed(f"roller cover {lab}", cut(f"cover {lab}", s, *tools), (196, 0, 0) if side > 0 else (0, -90, 0), walls=3, infill=40)
    for i, bx in enumerate(holes):
        up = lambda z: Plane(origin=(bx, BRACE_NUT_Y, z), z_dir=(0, 0, 1))
        bought(f"nut cover {lab} {i}", cut("nut", box(bx - 2.75, bx + 2.75, BRACE_NUT_Y - 2.75, BRACE_NUT_Y + 2.75, BRACE_Z[1] - 3.3, BRACE_Z[1] - 1.3),
                                           Solid.make_cylinder(1.5, 6, up(BRACE_Z[1] - 5))), "M3 extrusion nut", mass_g=0.4)
        head = cut("h", Solid.make_cylinder(2.75, 3, up(NUT_SEAT)), Solid.make_cylinder(1.25, 2, up(NUT_SEAT + 1)))
        bought(f"screw cover brace {lab} {i}", fuse("s", head, Solid.make_cylinder(1.5, 8, up(NUT_SEAT - 8))), "M3x8 socket head")
    screw_x(f"cover side {lab}", side * CH_OUT, (y, z), side, 10)
    insert_x(f"cover {lab}", side * (BRACE_X - INSERT_L), side * BRACE_X, (y, z))
OK.append(("screw cover brace *", "nut cover *", "thread"))

# ================================================================ chain guard
G_IN, G_FACE, G_OUT = 169.2, 182.4, 184.4
CS = [AXLE, MOTOR, (MOTOR[0], MOTOR[1] + ADJ)]
R_IN = SPR_PD / 2 + CHAIN_H / 2 + 1.4
gd = prism(hull([(c, R_IN + 1.8) for c in CS], 60), -G_OUT, -G_IN)
gd = gd.cut(prism(hull([(c, R_IN) for c in CS], 60), -G_FACE, -G_IN + 1))
gd = one(gd, "guard shell")
ears = [prism(hull([(c, 5.0), ((c[0] + 14, c[1]), 3.0)]), -G_OUT, -CH_OUT) for c in GUARD_SCREWS]
gd = fuse("guard", gd, *[e.cut(prism(hull([(c, R_IN) for c in CS], 60), -200, -100)) for e in ears])
tools = [xcyl(-200, -100, c, SCREW_CLEAR / 2) for c in GUARD_SCREWS]
tools += [xcyl(-200, -(CH_OUT + FL_T), c, CBORE_D / 2) for c in GUARD_SCREWS]
tools.append(box(-(CH_OUT + FL_T + 0.3), -100, 150, 215, AXLE[1] - 18.4, AXLE[1] + 18.4))    # round the bearing block's flange
tools += [xcyl(-(CH_OUT + FL_T + 3.3), -100, c, 3.3) for c in BLOCK_SCREWS]
printed("chain guard", cut("guard", gd, *tools), (0, -90, 0), walls=3, infill=25, poses="fitted")
for i, c in enumerate(GUARD_SCREWS):
    screw_x(f"guard {i}", -(CH_OUT + FL_T), c, -1, 8, poses="fitted")
    insert_x(f"guard {i}", -CH_OUT, -(CH_OUT - INSERT_L), c)

# ================================================================ funnel: two halves (floor, wall and tab in one) and a TPU lip
def slab(s0, s1, n0, n1, x0, x1):
    return prism([floor(s0, n0), floor(s1, n0), floor(s1, n1), floor(s0, n1)], x0, x1)


def normal_cyl(x, s, n0, n1, r):
    c = floor(s, n0)
    return Solid.make_cylinder(r, n1 - n0, Plane(origin=(x, c[0], c[1]), z_dir=(0, N[0], N[1])))


def funnel(side):
    mx = lambda pts: [(side * x, y) for x, y in pts]
    off = WALL_T * sqrt(1 + 1 / 1.413 ** 2)
    xk = 78.2 + (104.0 - 87.4) * 1.413
    fl = slab(0, FLOOR_END, -FLOOR_T, 0, 0, side * TAB_X[0])
    fl = fl & plan(mx([(0, 55), (50, 55), (50, yback(50)), (xk, 104), (TAB_X[0], 104), (TAB_X[0], 200), (0, 200)]), -10, 200)
    fl = one(fl, "floor")
    # the front edge slopes down to the lip, so a ball meets no step
    fl = cut("floor", fl, prism([floor(60, 0), floor(FLOOR_END + 1, -3.45), floor(FLOOR_END + 1, 3), floor(60, 3)], -200, 200))
    wall = plan(mx([(50, yback(50)), (TAB_X[0], yback(TAB_X[0])), (TAB_X[0], yback(TAB_X[0]) + off), (50, yback(50) + off)]), 3.0, 101)
    wall = wall & prism([(40, 3), (200, 3), (200, 70), (125, 70), (95, 100), (40, 100)], -200, 200)
    wall = one(wall, "wall clip")
    wall = cut("wall", wall, slab(-60, 200, -60, -FLOOR_T, -200, 200))
    y1 = yback(TAB_X[0]) + 1.0
    tab = prism([(y1, 23), (152, 23), (152, 67), (y1, 67)], side * (TAB_X[0] - 0.5), side * TAB_X[1])
    tab = tab.cut(box(0, side * TAB_X[0], y1 + off - 1.0, 200, 0, 100))
    s = fuse(f"funnel {side}", fl, wall, one(tab, "tab"))
    tools = [xcyl(side * 68, side * 92, (89.0, 69.4), 4.0)]                    # the launcher's full beam
    tools += [xcyl(side * 100, side * 200, c, SCREW_CLEAR / 2) for c in TAB_SCREWS]
    # heads sunk 1, so they stop 0.3 short of the end fingers
    tools += [xcyl(side * (TAB_X[0] - 4), side * (TAB_X[0] + TAB_CB), c, CBORE_D / 2) for c in TAB_SCREWS]
    tools += [normal_cyl(side * x, LIP_SCREW_S, -FLOOR_T - 1, 0.5, INSERT_HOLE / 2) for x in LIP_SCREW_X]
    return cut("funnel", s, *tools)


for side, lab in ((1, "right"), (-1, "left")):
    printed(f"funnel half {lab}", funnel(side), (46, 0, 0), walls=3, infill=20)
    for i, c in enumerate(TAB_SCREWS):
        screw_x(f"funnel tab {lab} {i}", side * (TAB_X[0] + TAB_CB), c, -side, 6)
    for i, x in enumerate(LIP_SCREW_X):
        ins = cut("i", normal_cyl(side * x, LIP_SCREW_S, -FLOOR_T, 0, INSERT_HOLE / 2), normal_cyl(side * x, LIP_SCREW_S, -FLOOR_T - 1, 1, 1.5))
        bought(f"insert lip {lab} {i}", ins, "M3 heat-set insert, 4 long")
        head = cut("h", normal_cyl(side * x, LIP_SCREW_S, -FLOOR_T - LIP_T - 3, -FLOOR_T - LIP_T, 2.75),
                   normal_cyl(side * x, LIP_SCREW_S, -FLOOR_T - LIP_T - 3, -FLOOR_T - LIP_T - 1, 1.25))
        sh = normal_cyl(side * x, LIP_SCREW_S, -FLOOR_T - LIP_T, -FLOOR_T - LIP_T + 8, 1.5)
        bought(f"screw lip {lab} {i}", fuse("s", head, sh), "M3x8 socket head")

# flat on top, so it prints top face down; the underside thins toward the nose
lip = prism([floor(LIP_S0, -FLOOR_T), floor(LIP_S1, -FLOOR_T), floor(LIP_S1, -FLOOR_T - TIP_T + 0.5), floor(LIP_S1 - 0.8, -FLOOR_T - TIP_T),
             floor(64, -FLOOR_T - LIP_T), floor(LIP_S0, -FLOOR_T - LIP_T)], -TAB_X[0], TAB_X[0])
lip = cut("lip", lip, *[normal_cyl(side * x, LIP_SCREW_S, -20, 5, SCREW_CLEAR / 2) for side in (1, -1) for x in LIP_SCREW_X])
printed("floor lip", lip, (226, 0, 0), material="TPU", walls=3, infill=50)

# ================================================================ the launcher's parts, cut back round the roller
_sweep = xcyl(-70, 70, AXLE, 75.0)
CUTS = [(f"launcher: {n}", _sweep, "room for the intake's core and fingers") for n in
        ("side plate left", "side plate right", "channel half left", "channel half right", "lid")]

# ================================================================ poses and balls
_a = (AXLE[0] - F0[0], AXLE[1] - F0[1])
S_PINCH = -(_a[0] * T[0] + _a[1] * T[1])    # down the floor to the point nearest the axle
NAMED = {"small pollen floor": ("small pollen", (250.0, 33.7)), "small pollen roller": ("small pollen", (160.0, 33.7)),
         "big nectar floor": ("big nectar", (262.0, 47.7)), "big nectar roller": ("big nectar", (170.0, 47.7))}
NAMED["big nectar pinch"] = ("big nectar", floor(S_PINCH, BALLS["big nectar"] / 2 + BALL_GAP))
NAMED["small pollen on floor"] = ("small pollen", floor(40.0, BALLS["small pollen"] / 2 + BALL_GAP))
POSES = {"empty": {}, **{k: {} for k in NAMED}, "two pollen": {}, "roller out": {ROLL: Location((0, 75, 0))}}
for name, (label, c) in NAMED.items():
    PARTS.append({"name": f"ball {label} in {name}", "kind": "ball", "poses": [name], "solid": Solid.make_sphere(BALLS[label] / 2, Plane((0, c[0], c[1])))})
# two POLLEN side by side on the floor, each touching its wall: where they could arch
_r = BALLS["small pollen"] / 2
_y = yback(_r) + (WALL_T + _r + BALL_GAP) * sqrt(1 + 1 / 1.413 ** 2)
_z = F0[1] + (_r + BALL_GAP - (_y - F0[0]) * N[0]) / N[1]
ARCH = (_r, _y, _z)
for side, lab in ((1, "right"), (-1, "left")):
    PARTS.append({"name": f"ball arch {lab}", "kind": "ball", "poses": ["two pollen"], "solid": Solid.make_sphere(_r, Plane((side * (_r + 0.05), _y, _z)))})

FITTED = [p for p in POSES if p != "roller out"]
for p in PARTS:
    if p.get("poses") == "fitted":
        p["poses"] = FITTED

OK += [("screw *", "insert *", "thread"),
       ("screw hub set", "roller shaft", "set screw on a flat"),
       ("chain", "sprocket *", "chain on teeth"),
       ("finger disc *", "funnel half *", "TPU fingers brush the low end of the wall, as interfaces.md sets it")]

PARTS += neighbours(__file__, "launcher", "drive", cuts=CUTS)
