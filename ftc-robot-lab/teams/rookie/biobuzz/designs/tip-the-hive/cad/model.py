"""Intake and ramp of tip-the-hive: nose to gate. mm, X right, Y forward, Z up, Z=0 on the TILES."""
from math import sin, cos, tan, asin, atan2, sqrt, pi, radians, degrees, acos
from build123d import *

# ---- fits (assumed; print a test coupon first)
CL_SCREW = 3.4      # M3 clearance hole
CB_D, CB_H = 6.4, 3.2   # M3 socket head counterbore
INS_D, INS_OD, INS_L = 4.0, 4.6, 4.0   # M3 heat-set insert: printed hole, insert outside, length
BORE = 8.15         # 8 mm rod through a printed bore (grub screw or nothing holds it)
TPU_BORE = 7.8      # 8 mm rod pressed into the TPU flap roller, drives it by friction
D_FLAT = 3.3        # axis to the short flats filed where a grub screw sits
BRG_D = 22.1        # 608 pocket (press)
RELIEF, RELIEF_H = 14.0, 1.0   # clear of the inner race behind a 608
HEX = 5.0           # REV hex shaft across flats (sourced: kit list)
CL_HEX = 0.15       # added to hex bores across flats

# ---- pieces and field
POLLEN = {"S": 67.3, "L": 74.9}      # 2.8 +/- 0.15 in (assumed, gaps.md 5)
RING_HOLE, RING_R, RING_T = 70.9, 61.0, 10.9   # lower ring: hole, t sourced field-58/65; outer radius assumed
MID_Z, MID_ID = 90.2, 101.6          # middle ring underside 3.55 in (field-63); inside 4 in (assumed)

# ---- ramp geometry
TH = radians(36.0)                   # belt top run from level (sourced: concept)
T = (-cos(TH), sin(TH))              # up the ramp, in (y, z)
N = (sin(TH), cos(TH))               # away from the belt, in (y, z)
A = (132.0, 12.0)                    # lower roller axis (computed)
BELT_T = 2.0                         # assumed
R_A, R_B = 4.0, 10.0                 # rod radius, upper sleeve radius
S0 = (A[0] + (R_A + BELT_T) * N[0], A[1] + (R_A + BELT_T) * N[1])   # belt surface at the lower roller
S_B = 228.0 / cos(TH)                # along the ramp to the upper roller (computed, from layout)
B = (S0[0] + S_B * T[0] - (R_B + BELT_T) * N[0], S0[1] + S_B * T[1] - (R_B + BELT_T) * N[1])
F = (188.0, 82.0)                    # flap roller axis (computed: see cad.md)
FLAP_R, FLAP_W, HUB_R = 40.0, 76.0, 6.0    # 80 across: less bite on a NECTAR, still meets a POLLEN at y 244
GAP_MIN, GAP_MAX = 63.5, 76.2        # sprung plate, sourced: concept 2.50 to 3.00 in
PLATE_T = 3.0
W_IN, W_T = 42.5, 10.0               # channel half width (85 inside, keeps a 3.6 in NECTAR out), wall
W_OUT = W_IN + W_T
SP_IN, SP_OUT = 157.6, 167.6         # side plates (assumed: layout)

# ---- drive
MOD = 1.5; Z_M, Z_R = 20, 40         # printed gears
CTR = MOD * (Z_M + Z_R) / 2 + 0.25   # 45.25 with backlash
M = (B[0] - CTR * cos(radians(30)), B[1] - CTR * sin(radians(30)))   # intake motor axis
PR_M, PR_F = 9.0, 27.0               # round-belt pitch radii, ratio 3
BELT_D = 5.0                         # round PU belt (assumed: prices.csv)
MOT_FACE = 80.0                      # motor front face, X
MOT_L = 100.0                        # REV-41-1600, one cartridge (sourced: drawing)
PUL_X0, PUL_W = 60.0, 13.4
PUL_X = PUL_X0 + PUL_W / 2
FP_X0 = 77.0                         # flap pulley: 16 mm outside the FLOWER middle ring (assumed radius)
FP_X = FP_X0 + PUL_W / 2
SF = 256.0                           # gate finger place along the ramp (computed)
HF = 40.0                            # middle of the gate finger, from the belt
QX = -68.0                           # finger pivot X
TIP_X = -12.0                        # finger tip
ARM_H = 34.0                         # gate arm REV-41-1820: plate from here to +3.5, boss 3.5 below (measured: STEP)
PILOT = 2.7                          # M3 cutting its own thread, light loads only (assumed; on the coupon)
GUARD_X = 200.0                      # inside face of the motor guard: 20 behind the motor for plugs (assumed)
IDLER_S, IDLER_R = 258.0, 4.0        # tensioner: place along the ramp, bare 8 mm rod radius
IDLER_D = (4.0, 8.0, 12.0)           # push on the return run, set by two 4 mm shims (computed)


def P(s, h):
    """(y, z) of a point s up the ramp and h off the belt."""
    return (S0[0] + s * T[0] + h * N[0], S0[1] + s * T[1] + h * N[1])


def V(x, p):
    return Vector(x, p[0], p[1])


def prism(pts, x0, x1):
    """Polygon in (y, z) pulled from x0 to x1."""
    w = Wire.make_polygon([Vector(x0, y, z) for y, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(x1 - x0, 0, 0))


def cyl(p0, d, r, h):
    d = Vector(*d).normalized()
    return Solid.make_cylinder(r, h, Plane(origin=Vector(*p0), z_dir=d))


def xcyl(x0, x1, p, r):
    return cyl((x0, p[0], p[1]), (1, 0, 0), r, x1 - x0)


def box(x0, x1, y0, y1, z0, z1):
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane(origin=(x0, y0, z0)))


def rbox(x0, x1, s0, s1, h0, h1):
    """Box lying along the ramp."""
    return prism([P(s0, h0), P(s1, h0), P(s1, h1), P(s0, h1)], x0, x1)


def one(s):
    ss = s.solids()
    return max(ss, key=lambda q: q.volume) if len(ss) > 1 else ss[0]


parts, screw_no = {}, [0]
hardware = []


def printed(name, solid, up, material="PETG", walls=4, infill=30, soft=False, moves=None, poses=None):
    parts[name] = {"name": name, "kind": "printed", "solid": solid, "material": material, "up": up,
                   "walls": walls, "infill": infill, "qty": 1}
    if soft:
        parts[name]["soft"] = True
    if moves:
        parts[name]["moves"] = moves


def bought(name, solid, part, basis="assumed", moves=None, poses=None, soft=False, **more):
    q = {"name": name, "kind": "bought", "solid": solid, "part": part, "basis": basis, **more}
    if moves:
        q["moves"] = moves
    if poses:
        q["poses"] = poses
    if soft:
        q["soft"] = True
    hardware.append(q)


def screw(head, d, length, thru, into, cb=CB_H, insert=True, label="", cone=False):
    """M3 socket head screw. head = where the head sits on the outer surface, d = drive direction.
    thru parts get clearance and counterbore; `into` gets an insert at the screw's far end."""
    screw_no[0] += 1
    n = screw_no[0]
    d = Vector(*d).normalized()
    o = Vector(*head)
    under = o + d * (cb - 1.05 if cone else cb)     # underside of head
    grip = length
    tip = under + d * grip
    for name in thru:
        s = parts[name]["solid"]
        s = s - cyl(tuple(o - d * 0.1), tuple(d), CL_SCREW / 2, cb + grip + 0.1)
        if cb:
            if cone:            # the seat faces the bed: a 45 degree floor prints without support
                s = s - cyl(tuple(o - d * 0.5), tuple(d), CB_D / 2, cb - 1.5 + 0.5)
                s = s - Solid.make_cone(CB_D / 2, CL_SCREW / 2, 1.5, Plane(origin=o + d * (cb - 1.5), z_dir=d))
            else:
                s = s - cyl(tuple(o - d * 0.5), tuple(d), CB_D / 2, cb + 0.5)
        parts[name]["solid"] = one(s)
    body = cyl(tuple(under), tuple(d), 1.5, grip) + cyl(tuple(under - d * 3.0), tuple(d), 2.75, 3.0)
    bought(f"screw {n:02d} M3x{length} {label}", one(body), f"ebay-168480201567 M3x{length} socket head" if length in (8, 12) else f"M3x{length} socket head (to choose)", "assumed")
    return n, under, d, tip


def insert(name, face, d, depth=5.5):
    """Heat-set insert pressed into part `name` from `face`, going along d."""
    screw_no[0] += 1
    d = Vector(*d).normalized()
    f = Vector(*face)
    s = parts[name]["solid"] - cyl(tuple(f - d * 0.1), tuple(d), INS_D / 2, depth + 0.1)
    parts[name]["solid"] = one(s)
    ins = cyl(tuple(f), tuple(d), INS_OD / 2, INS_L) - cyl(tuple(f), tuple(d), 1.5, INS_L)
    bought(f"insert {screw_no[0]:02d} in {name}", ins, "walmart-14560424380 M3 heat-set insert", "assumed")


def flat_rod(x0, x1, p, spans=(), dia=8.0, flat=D_FLAT):
    """Rod with short filed flats on top, one per (from, to) span."""
    c = xcyl(x0, x1, p, dia / 2)
    for a, b in spans:
        c = c - box(a, b, p[0] - 6, p[0] + 6, p[1] + flat, p[1] + 8)
    return one(c)


def ring(x0, x1, p, ro, ri):
    return one(xcyl(x0, x1, p, ro) - xcyl(x0 - 1, x1 + 1, p, ri))


def hull(pts):
    pts = sorted(set((round(a, 4), round(b, 4)) for a, b in pts))
    def half(ps):
        h = []
        for p in ps:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h
    return half(pts)[:-1] + half(pts[::-1])[:-1]


def circles(cs, n=120):
    return hull([(c[0] + r * cos(2 * pi * i / n), c[1] + r * sin(2 * pi * i / n)) for c, r in cs for i in range(n)])


def hex_prism(x0, x1, p, af, ang=0):
    r = af / sqrt(3)
    return prism([(p[0] + r * cos(radians(60 * i + ang)), p[1] + r * sin(radians(60 * i + ang))) for i in range(6)], x0, x1)


def gear_pts(c, z, phase, backlash=0.12):
    rp = MOD * z / 2; rb = rp * cos(radians(20)); ra = rp + MOD; rf = rp - 1.25 * MOD
    def inv(r):
        a = acos(min(1, rb / r)); return tan(a) - a
    half = pi / (2 * z) - backlash / (2 * rp)
    pts = []
    for i in range(z):
        th = phase + 2 * pi * i / z
        rs = [max(rb, rf)] + [max(rb, rf) + (ra - max(rb, rf)) * k / 4 for k in range(1, 5)]
        lo = [(rf, th - half - inv(rp))] + [(r, th - half - inv(rp) + inv(r)) for r in rs]
        hi = [(r, th + half + inv(rp) - inv(r)) for r in reversed(rs)] + [(rf, th + half + inv(rp))]
        pts += lo + hi
    return [(c[0] + r * cos(a), c[1] + r * sin(a)) for r, a in pts]


def belt_loop(c1, r1, c2, r2, n=48):
    """Outline of a belt round two circles (radius to the outline)."""
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = sqrt(dx * dx + dy * dy); base = atan2(dy, dx)
    al = acos((r1 - r2) / d)            # angle of tangent points from the centre line
    pts = []
    for k in range(n + 1):              # around c2, the far end
        a = base - al + 2 * al * k / n
        pts.append((c2[0] + r2 * cos(a), c2[1] + r2 * sin(a)))
    for k in range(n + 1):
        a = base + al + (2 * pi - 2 * al) * k / n
        pts.append((c1[0] + r1 * cos(a), c1[1] + r1 * sin(a)))
    return pts


def belt(c1, r1, c2, r2, t, x0, x1):
    return one(prism(belt_loop(c1, r1 + t, c2, r2 + t), x0, x1) - prism(belt_loop(c1, r1, c2, r2), x0 - 1, x1 + 1))


# ======================= 1. rollers, bearings, piece path =======================
def brg608(x0, x1, p):
    return one(xcyl(x0, x1, p, 11) - xcyl(x0 - 1, x1 + 1, p, 4))

def brg608(x0, x1, p):
    return ring(x0, x1, p, 11, 4)


# return run without the tensioner: tangent under both rollers, at IDLER_S along the ramp
def _sh(p):
    return ((p[0] - S0[0]) * T[0] + (p[1] - S0[1]) * T[1], (p[0] - S0[0]) * N[0] + (p[1] - S0[1]) * N[1])


_sa, _ha = _sh(A); _sb, _hb = _sh(B)
_h_ret = (_ha - R_A) + ((_hb - R_B) - (_ha - R_A)) * (IDLER_S - _sa) / (_sb - _sa)
IH = {d: _h_ret + IDLER_R - d for d in IDLER_D}      # idler axis height for each shim setting
I_AX = P(IDLER_S, IH[8.0])

# flap axle: 8 mm rod between 608s in the side plates
FX = 165.0
bought("flap axle 8mm rod", flat_rod(-FX, FX, F, [(FP_X0 + PUL_W, FP_X0 + PUL_W + 9)]), "walmart-14691867887 8 mm rod, cut to 330", "sourced", uses=0.81)
for sx, nm in ((-1, "left"), (1, "right")):
    xa, xb = sorted((sx * SP_IN, sx * (SP_IN + 7)))
    bought(f"608 flap axle {nm}", brg608(xa, xb, F), "walmart-15065414976 608", "sourced")
    for who, p in (("upper roller", B), ("lower roller", A), ("tension idler", I_AX)):
        bought(f"608 {who} {nm}", brg608(*sorted((sx * W_IN, sx * (W_IN + 7))), p), "walmart-15065414976 608", "sourced")

# flap roller (TPU)
fl = xcyl(-FLAP_W / 2, FLAP_W / 2, F, HUB_R)
for k in range(4):
    a = radians(45 + 90 * k)
    u, v = (cos(a), sin(a)), (-sin(a), cos(a))
    fl = fl + prism([(F[0] + u[0] * r + v[0] * w, F[1] + u[1] * r + v[1] * w) for r, w in
                     ((4.8, -0.9), (FLAP_R, -0.7), (FLAP_R, 0.7), (4.8, 0.9))], -FLAP_W / 2, FLAP_W / 2)
printed("flap roller", one(fl - xcyl(-50, 50, F, TPU_BORE / 2)), (0, 90, 0), "TPU", 3, 20, soft=True)

# upper (driven) roller: round bore, one grub screw on a filed flat
bought("upper roller 8mm rod", flat_rod(-49.8, 73.0, B, [(-7, 7), (60, 73)]), "walmart-14691867887 8 mm rod, cut to 123", "sourced", uses=0.30)
x = W_IN - 0.3
sl = xcyl(-x + 3, x - 3, B, R_B)
sl = sl + Solid.make_cone(7.0, R_B, 3.0, Plane(origin=(-x, B[0], B[1]), z_dir=(1, 0, 0)))
sl = sl + Solid.make_cone(7.0, R_B, 3.0, Plane(origin=(x, B[0], B[1]), z_dir=(-1, 0, 0)))
printed("upper roller sleeve", one(sl - xcyl(-60, 60, B, BORE / 2)), (0, 90, 0), "PETG", 4, 40)
bought("lower roller 8mm rod", xcyl(-49.8, 49.8, A, 4.0), "walmart-14691867887 8 mm rod, cut to 99", "sourced", uses=0.24)
bought("tension idler 8mm rod", xcyl(-49.8, 49.8, I_AX, 4.0), "walmart-14691867887 8 mm rod, cut to 99", "sourced", uses=0.24)

_rolls = lambda t: circles([(A, R_A + 0.03 + t), (B, R_B + 0.03 + t), (I_AX, IDLER_R + 0.03 + t)])
printed("conveyor belt", one(prism(_rolls(BELT_T - 0.03), -38, 38) - prism(_rolls(0), -40, 40)), (90, -10, 90), "TPU", 4, 20, soft=True)

# ======================= 2. walls, bed, plate, lips, side plates =======================
def wall_pts(right):
    pts = [(NOSE[1], 48), (166, 48), P(60, 86), P(190, 86), P(190, 46)]
    if right:
        pts += [P(296, 46), (-90, 195), (-95, 190), (-103, 188), (-108, 184), (-118, 180)]
        pts += [(-170, 182), (-170, 112), (-140, 110), (-108, 130)]
    else:                       # longer, for the gate finger slot
        pts += [P(318, 46), (-99, 188), (-108, 184), (-118, 180), (-118, 160)]
    pts += [(-104, 130), (-76, 126), (-20, 77), (40, 49), (62, 49), (62, 30), (104, 30), (118, 4), (168, 4), (174, 15), (NOSE[1], 15)]
    return pts


def slot_yz(c1, c2, r):
    return circles([(c1, r), (c2, r)])


LIP = [(139.0, 17.6), (141.0, 17.6), (162.0, 5.2), (162.0, 3.6), (160.0, 3.6), (139.0, 16.0)]
LIP_TAB = (148.0, 158.0)        # only the tabs go into the walls, clear of the lower bearing
NOSE = (232.0, 238.0, 7.0)      # lead-in ahead of the throat: from, to, sideways (computed: catches +/-12 to 16)
SPLIT = 0.0
TABS = (105.0, 185.0)           # plate tab places along the ramp
for sx, nm, up in ((-1, "left", (0, -90, 0)), (1, "right", (0, 90, 0))):
    xa, xb = sorted((sx * W_IN, sx * W_OUT))
    w = prism(wall_pts(sx > 0), xa, xb)
    # floor lip groove, 3 deep, for the tabs only
    groove = prism([(138.8, 17.9), (141.1, 17.9), (162.3, 5.4), (162.3, 3.3), (159.9, 3.3), (138.8, 15.8)], *sorted((sx * (W_IN - 1), sx * (W_IN + 3))))
    w = w - (groove & box(-60, 60, LIP_TAB[0] - 0.3, LIP_TAB[1] + 0.3, -5, 50))
    # lead-in at the nose
    y0, y1, dx = NOSE
    w = w - Solid.extrude(Face(Wire.make_polygon([Vector(sx * W_IN, y0, 0), Vector(sx * W_IN, y1 + 0.1, 0), Vector(sx * (W_IN + dx), y1 + 0.1, 0), Vector(sx * (W_IN + dx), y1, 0)], close=True)), Vector(0, 0, 60))
    # 608 pockets with a relief behind the inner race; the lower one opens through the bottom edge
    into = sorted((sx * (W_IN - 1), sx * (W_IN + 7.0)))
    back = sorted((sx * (W_IN - 1), sx * (W_IN + 7.0 + RELIEF_H)))
    for p in (A, B):
        w = w - xcyl(*into, p, BRG_D / 2) - xcyl(*back, p, RELIEF / 2)
    # tensioner: slot for the bearing and its shims
    c1, c2 = P(IDLER_S, IH[4.0]), P(IDLER_S, IH[12.0])
    w = w - prism(slot_yz(c1, c2, BRG_D / 2), *into) - prism(slot_yz(c1, c2, RELIEF / 2), *back)
    if sx > 0:
        w = w - xcyl(sx * (W_IN - 1), W_OUT + 1, B, 5.5)     # rod goes out to the gear
    # plate tab slots
    for s_ in TABS:
        w = w - rbox(*sorted((sx * (W_IN - 1), sx * (W_OUT + 1))), s_ - 4.2, s_ + 4.2, GAP_MIN, GAP_MAX + PLATE_T + 0.2)
    if sx > 0:      # outboard support for the motor's hex shaft
        w = w - xcyl(W_IN - 1, W_IN + 7.0, M, BRG_D / 2) - xcyl(W_IN - 1, W_IN + 7.0 + RELIEF_H, M, RELIEF / 2) - xcyl(W_IN, W_OUT + 1, M, 4.2)
    else:           # gate finger and arm: open to the top, so there is no thin strip to break
        w = w - rbox(-W_OUT - 1, -W_IN + 1, SF - 8, 420, ARM_H - 1, 90)
    lo = w & box(-60, 60, SPLIT + 0.1, 300, -5, 300)
    hi = w & box(-60, 60, -300, SPLIT - 0.1, -5, 300)
    printed(f"{nm} channel wall front", one(lo), up, "PETG", 4, 25)
    printed(f"{nm} channel wall rear", one(hi), up, "PETG", 4, 25)
    printed(f"{nm} wall splice", box(*sorted((sx * W_OUT, sx * (W_OUT + 4))), -16, 16, 108, 136), up, "PETG", 4, 40)
    # tensioner shims: all four the same; two above the bearing = most tension
    n3 = Vector(0, N[0], N[1])
    for where, cc, other in (("upper", P(IDLER_S, IH[8.0] + 4), I_AX), ("lower", P(IDLER_S, IH[8.0] - 4), I_AX)):
        sh = xcyl(*sorted((sx * W_IN, sx * (W_IN + 7))), cc, 11.0) - xcyl(-60, 60, other, 11.02)
        sh = sh & rbox(-60, 60, IDLER_S - 9.5, IDLER_S + 9.5, -60, 0)
        printed(f"{nm} tension shim {where}", one(sh), up, "PETG", 3, 60)

lip = prism(LIP, -W_IN + 0.2, W_IN - 0.2) + (prism(LIP, -W_IN - 2.8, W_IN + 2.8) & box(-60, 60, LIP_TAB[0], LIP_TAB[1], -5, 50))
printed("floor lip", one(lip), (0, 90, 0), "TPU", 6, 20, soft=True)
# bed: 9 thick where the screws are, 7 at the low end to miss the return run
bed = prism([P(14, -BELT_T - 0.3), P(250, -BELT_T - 0.3), P(250, -11.3), P(70, -11.3), P(40, -9.3), P(14, -9.3)], -W_IN + 0.1, W_IN - 0.1)
printed("belt bed", bed, (216, 0, 0), "PETG", 3, 20)

# sprung plate with tabs, and wheel slot with two rails at the top end
h0, h1 = GAP_MIN, GAP_MIN + PLATE_T
PLATE_S0 = 87.0
pl = rbox(-42.1, 42.1, PLATE_S0, 294, h0, h1)
for s_ in TABS:
    pl = pl + rbox(-W_OUT - 4, W_OUT + 4, s_ - 4, s_ + 4, h0, h1)
pl = pl - rbox(-15.5, 15.5, 232, 300, h0 - 10, h1 + 5)
for sx in (-1, 1):
    pl = pl + prism([P(232, h0 + 0.01), P(240, h0 - 3), P(294, h0 - 3), P(294, h0 + 0.01)], *sorted((sx * 15.5, sx * 19)))
printed("sprung plate", one(pl), (216, 0, 0), "PETG", 3, 20, moves="plate")
# entry ramp, 19 degrees, glued over the plate's front edge
printed("plate entry ramp", prism([P(99, h1), P(PLATE_S0, h1), P(PLATE_S0, h0), P(45, h0 + 14.5), P(45, h0 + 16.5), P(85, h1 + 2), P(99, h1 + 2)], -42.1, 42.1),
        (0, 90, 0), "PETG", 6, 20, moves="plate")

# side plate pieces
FRONT = [(20, 65), (40, 65), (60, 20), (170, 20), (196, 62), (207, 82), (200, 100), (188, 104), (20, 105)]
REAR = [(-175, 60), (-175, 190), (-110, 190), (-20, 130), (40, 105), (40, 65), (20, 65), (-12, 20), (-72, 20), (-82, 60)]
for sx, nm in ((-1, "left"), (1, "right")):
    xa, xb = sorted((sx * SP_IN, sx * SP_OUT))
    mid = sx * (SP_IN + 5)
    lap = [(19.9, 64), (40.1, 64), (40.1, 106), (19.9, 106)]
    f = prism(FRONT, xa, xb) - prism(lap, *sorted((sx * (SP_IN - 1), mid)))    # keeps outer half
    f = f - xcyl(*sorted((sx * (SP_IN - 1), sx * (SP_IN + 7.2))), F, BRG_D / 2)
    f = f - xcyl(*sorted((sx * (SP_IN - 1), sx * (SP_IN + 8))), F, RELIEF / 2)   # 2 mm end wall traps the rod
    r = prism(REAR, xa, xb) - prism(lap, *sorted((mid, sx * (SP_OUT + 1))))    # keeps inner half
    if sx > 0:
        r = r - hex_prism(xa - 1, xb + 1, M, 39.5, 0)
    for z in (80.0, 100.0):     # cable tie holes
        r = r - xcyl(xa - 1, xb + 1, (-128.0, z), 2.2)
    printed(f"{nm} side plate front", one(f), (0, 90 * sx, 0), "PETG", 4, 30)
    printed(f"{nm} side plate rear", one(r), (0, -90 * sx, 0), "PETG", 4, 30)

# cross braces between side plates and channel walls
BRACES = {"nose": (160.0, 34.0), "low": (75.0, 45.0), "high": (-20.0, 87.0)}
for sx, nm in ((-1, "left"), (1, "right")):
    for bn, (y, z) in BRACES.items():
        br_ = box(*sorted((sx * W_OUT, sx * SP_IN)), y - 7, y + 7, z - 12, z + 12)
        if bn == "high":            # cable tie holes
            for cx in (95.0, 125.0):
                br_ = br_ - cyl((sx * cx, y, z - 13), (0, 0, 1), 2.2, 26)
        printed(f"{nm} {bn} brace", one(br_), (0, 0, 0), "PETG", 4, 30)

# bench feet (off the robot, take them off)
FEET = {"front": 120.0, "rear": -45.0}
for sx, nm in ((-1, "left"), (1, "right")):
    for fn, y in FEET.items():
        ft = box(*sorted((sx * (SP_IN - 6), sx * SP_IN)), y - 14, y + 14, 0, 44) + box(*sorted((sx * (SP_IN - 28), sx * SP_IN)), y - 14, y + 14, 0, 6)
        for dy in (-7, 7):
            ft = ft - cyl((sx * (SP_IN - 17), y + dy, -1), (0, 0, 1), 2.25, 10)
        printed(f"{nm} {fn} bench foot", one(ft), (90, 0, 0), "PETG", 3, 30)

# ======================= 3. drive =======================
ang = atan2(B[1] - M[1], B[0] - M[0])
# motor gear + pulley in one, on the 5 mm hex shaft
mg = prism(gear_pts(M, Z_M, ang), W_OUT + 0.5, PUL_X0)


def pulley(x0, p, pr):
    root, out = pr - BELT_D / 2, pr - BELT_D / 2 + 4.0
    mid = x0 + PUL_W / 2
    g0, g1 = mid - 2.6, mid + 2.6
    prof = [(x0, 0), (x0, out), (g0 - 4.0, out), (g0, root), (g1, root), (g1 + 4.0, out), (x0 + PUL_W, out), (x0 + PUL_W, 0)]
    w = Wire.make_polygon([Vector(x, p[0] + r, p[1]) for x, r in prof], close=True)
    return Solid.revolve(Face(w), 360, Axis((0, p[0], p[1]), (1, 0, 0)))


mg = mg + pulley(PUL_X0, M, PR_M)
printed("motor gear pulley", one(mg - hex_prism(40, 90, M, HEX + CL_HEX)), (0, -90, 0), "PETG", 5, 60)
GRUB_X = 67.0
rg = prism(gear_pts(B, Z_R, ang + pi + pi / Z_R), W_OUT + 0.5, PUL_X0 - 0.5) + xcyl(W_OUT + 0.5, 74.5, B, 9.5)
printed("upper roller gear", one(rg - xcyl(40, 90, B, BORE / 2)), (0, -90, 0), "PETG", 5, 60)
fp = pulley(FP_X0, F, PR_F) + xcyl(FP_X0 + PUL_W - 0.1, FP_X0 + PUL_W + 8, F, 9.5)
for k in range(5):
    a = radians(72 * k + 90)
    fp = fp - xcyl(50, FP_X0 + PUL_W, (F[0] + 16 * cos(a), F[1] + 16 * sin(a)), 5.0)
printed("flap pulley", one(fp - xcyl(40, 120, F, BORE / 2)), (0, -90, 0), "PETG", 4, 30)
# axle spacers hold the roller and pulley where they belong; 1, 2 or 3 grooves name them
for name, x0, x1, marks in (("flap spacer left", -SP_IN + 0.3, -FLAP_W / 2 - 0.1, 1),
                            ("flap spacer middle", FLAP_W / 2 + 0.1, FP_X0 - 0.1, 2),
                            ("flap spacer right", FP_X0 + PUL_W + 8.1, SP_IN - 0.3, 3)):
    sp = ring(x0, x1, F, HUB_R, BORE / 2)
    for k in range(marks):
        sp = sp - ring(x0 + 5 + 3 * k, x0 + 6 + 3 * k, F, HUB_R + 1, HUB_R - 0.6)
    printed(name, one(sp), (0, 90, 0), "PETG", 4, 20)

# motor, shaft, round belt
# the shaft's far end runs in a 608 through a printed cup: it carries the belt and gear load
bought("608 motor shaft", brg608(W_IN, W_IN + 7, M), "walmart-15065414976 608", "sourced")
cup = xcyl(W_IN, W_IN + 7, M, 4.0) + xcyl(W_IN + 7, W_IN + 7.8, M, 5.0)
printed("motor shaft cup", one(cup - hex_prism(W_IN + 1.0, W_IN + 9, M, HEX + CL_HEX)), (0, -90, 0), "PETG", 4, 60)
bought("motor hex shaft", hex_prism(W_IN + 1.2, MOT_FACE + 4, M, HEX), "REV-41-1347 5 mm hex shaft 75 mm (in the REV-41-1600 box), cut to 40", "sourced")
mot = hex_prism(MOT_FACE, MOT_FACE + MOT_L, M, 38.0, 0) + one(xcyl(MOT_FACE - 6, MOT_FACE, M, 11.0))
# socket (measured: REV's STEP): 9 mouth 2 deep in the boss, then hex to 4.2 past the face
mot = mot - xcyl(MOT_FACE - 7, MOT_FACE - 4, M, 4.5) - hex_prism(MOT_FACE - 4.1, MOT_FACE + 4.2, M, HEX + 0.02)
for a in (90, 270):      # middle of a flat side (sourced: dimensions.csv, drawing)
    mot = mot - xcyl(MOT_FACE - 1, MOT_FACE + 7, (M[0] + 16 * cos(radians(a)), M[1] + 16 * sin(radians(a))), 1.5)
bought("intake motor", one(mot), "REV-41-1600 with the 5:1 cartridge (REV-41-1603)", "sourced")
# round belt: wraps each pulley flat, strands run at a slight angle between the two planes (2.9 degrees)
_ri = (PR_M - BELT_D / 2 + 0.05, PR_F - BELT_D / 2 + 0.05)
_d = sqrt((F[0] - M[0]) ** 2 + (F[1] - M[1]) ** 2)
_base = atan2(F[1] - M[1], F[0] - M[0])
_al = acos((_ri[0] - _ri[1]) / _d)
_w = BELT_D - 0.05
rb = None
for c, ri, x, a0, a1 in ((M, _ri[0], PUL_X, _base + _al, _base + 2 * pi - _al), (F, _ri[1], FP_X, _base - _al, _base + _al)):
    q = [(a0 + (a1 - a0) * k / 40) for k in range(41)]
    arc = prism([(c[0] + (ri + _w) * cos(a), c[1] + (ri + _w) * sin(a)) for a in q] +
                [(c[0] + ri * cos(a), c[1] + ri * sin(a)) for a in q[::-1]], x - 2.5, x + 2.5)
    rb = arc if rb is None else rb + arc
for sgn in (1, -1):
    a = _base + sgn * _al
    ends = []
    for c, ri, x in ((M, _ri[0], PUL_X), (F, _ri[1], FP_X)):
        ends.append(Wire.make_polygon([Vector(x + dx, c[0] + r_ * cos(a), c[1] + r_ * sin(a))
                                       for dx, r_ in ((-2.5, ri), (2.5, ri), (2.5, ri + _w), (-2.5, ri + _w))], close=True))
    rb = rb + Solid.make_loft(ends, True)
bought("round belt", one(rb), "walmart-6740950971 5 mm PU round belt, welded", "assumed")

# motor mount: plate with two posts, against the right channel wall
POSTS = [(M[0] + 30 * cos(radians(a)), M[1] + 30 * sin(radians(a))) for a in (135, 248)]
mp = None
for p0, r0, p1, r1 in ((M, 19, POSTS[0], 6), (M, 19, POSTS[1], 6), (M, 19, B, 10)):
    q = prism(belt_loop(p0, r0, p1, r1, 24), MOT_FACE - 5, MOT_FACE)
    mp = q if mp is None else mp + q
for p in POSTS:
    mp = mp + xcyl(W_OUT, MOT_FACE - 4, p, 5.5)
mp = mp - xcyl(MOT_FACE - 7, MOT_FACE + 1, M, 11.25)
printed("intake motor mount", one(mp), (0, 90, 0), "PETG", 5, 50)
# guard over the motor's back end, outside the right side plate; leads leave fore or aft
gd = box(SP_OUT, SP_OUT + 3, M[0] - 15, M[0] + 15, M[1] - 34, M[1] + 34) - box(SP_OUT - 1, SP_OUT + 4, M[0] - 16, M[0] + 16, M[1] - 20.5, M[1] + 20.5)
for s_ in (-1, 1):
    gd = gd + box(SP_OUT, GUARD_X + 3, M[0] - 15, M[0] + 15, *sorted((M[1] + s_ * 20.5, M[1] + s_ * 23.5)))
gd = gd + box(GUARD_X, GUARD_X + 3, M[0] - 15, M[0] + 15, M[1] - 23.5, M[1] + 23.5)
printed("motor end guard", one(gd), (90, 0, 0), "PETG", 4, 30)

# ======================= 4. gate =======================
def QP(s, x, h):
    p = P(s, h); return (x, p[0], p[1])


ND = (0, N[0], N[1])
TD = (0, T[0], T[1])
# servo REV-41-3334 (sourced: drawing and STEP). Spline tip at h 34, shaft 10 from one end of the 40 case.
EARS = (SF - 34.8, SF + 14.7)           # hole places along the case; two holes at x = QX +/-5 at each
srv = rbox(QX - 10.1, QX + 10.1, SF - 30, SF + 10, -9.6, 28.3)
srv = srv + rbox(QX - 10.1, QX + 10.1, SF - 37, SF + 17, 16.9, 19.7)
srv = srv + cyl(QP(SF, QX, 28.3), ND, 5.0, 1.5) + cyl(QP(SF, QX, 29.8), ND, 2.9, 4.2)
srv = srv - cyl(QP(SF, QX, 28), ND, 1.5, 7)
for s_, end in zip(EARS, (SF - 37.1, SF + 17.1)):
    for dx in (-5, 5):
        srv = srv - cyl(QP(s_, QX + dx, 16), ND, 2.25, 5)
        srv = srv - rbox(QX + dx - 1.15, QX + dx + 1.15, min(s_, end), max(s_, end), 16, 21)
bought("gate servo", one(srv), "REV-41-3334", "sourced")
# metal double arm on the spline: 40 x 13 x 7, M3 threads 8 each side (measured: STEP)
arm = rbox(QX - 20, QX + 20, SF - 6.5, SF + 6.5, ARM_H, ARM_H + 3.5) + cyl(QP(SF, QX, ARM_H - 3.5), ND, 4.45, 3.5)
arm = arm - cyl(QP(SF, QX, ARM_H - 4), ND, 3.0, 4.0) - cyl(QP(SF, QX, ARM_H - 1), ND, 1.6, 6) - cyl(QP(SF, QX, ARM_H + 1.25), ND, 4.25, 3)
for k, rr in ((-16, 1.6), (-8, 1.5), (8, 1.5), (16, 1.6)):
    arm = arm - cyl(QP(SF, QX + k, ARM_H - 1), ND, rr, 6)
arm = arm + cyl(QP(SF, QX, ARM_H + 1.25), ND, 2.75, 3.0) + cyl(QP(SF, QX, ARM_H - 3.0), ND, 1.5, 4.4)   # its centre screw
bought("gate servo arm", one(arm), "REV-41-1820 aluminium double servo arm", "sourced", moves="gate", mass_g=4.4)
_t = ARM_H + 3.5
fg = cyl(QP(SF, QX, _t), ND, 12.0, 5.0) + rbox(QX, TIP_X - 5, SF - 5, SF + 5, _t, _t + 5) + cyl(QP(SF, TIP_X - 5, _t), ND, 5.0, 5.0)
fg = fg - cyl(QP(SF, QX, _t - 0.1), ND, 3.2, 1.6)         # clears the arm's centre screw
printed("gate finger", one(fg), (36, 0, 0), "PETG", 5, 60, moves="gate")
br = rbox(-W_OUT - 4, -W_OUT, SF - 41, SF + 21, -3, 17)
for s0, s1 in ((SF - 41, SF - 30.5), (SF + 10.5, SF + 21)):
    br = br + rbox(QX - 9, -W_OUT - 3.9, s0, s1, 11, 16.9)
printed("gate servo bracket", one(br), (0, 90, 0), "PETG", 4, 40)

# ======================= 5. fasteners =======================
# finger into the metal arm's two M3 threads, heads on top
for k in (-8, 8):
    screw(QP(SF, QX + k, ARM_H + 8.5), (0, -N[0], -N[1]), 8, ["gate finger"], None, cb=0.0, insert=False, label="finger to arm")
    hardware[-1]["moves"] = "gate"
# grub screws onto the filed flats: upper roller sleeve, its gear, the flap pulley
for part, x_, p, ro in (("upper roller sleeve", 0.0, B, R_B), ("upper roller gear", GRUB_X, B, 9.5), ("flap pulley", FP_X0 + PUL_W + 4.5, F, 9.5)):
    insert(part, (x_, p[0], p[1] + ro - 0.4), (0, 0, -1), ro - 4.3)
    parts[part]["solid"] = one(parts[part]["solid"] - cyl((x_, p[0], p[1] + ro - 0.5), (0, 0, 1), INS_OD / 2, 2.0))
    bought(f"grub screw {part}", one(cyl((x_, p[0], p[1] + D_FLAT), (0, 0, 1), 1.5, 4.0)), "M3x4 grub screw (to choose)", "assumed")
# motor end guard to the right side plate
for s_ in (-1, 1):
    screw((SP_OUT + 3, M[0], M[1] + s_ * 29), (-1, 0, 0), 8, ["motor end guard"], None, cb=0.0, label="guard")
    p_ = (SP_OUT + 0.1, M[0], M[1] + s_ * 29)          # pilot only: no insert
    parts["right side plate rear"]["solid"] = one(parts["right side plate rear"]["solid"] - cyl(p_, (-1, 0, 0), PILOT / 2, 6.1))
# wall splices: 4 screws each, into the walls
for sx, nm in ((-1, "left"), (1, "right")):
    for y, half in ((8.0, "front"), (-8.0, "rear")):
        for z in (115.0, 129.0):
            screw((sx * (W_OUT + 4), y, z), (-sx, 0, 0), 8, [f"{nm} wall splice"], None, cb=2.0, label="splice")
            insert(f"{nm} channel wall {half}", (sx * W_OUT, y, z), (-sx, 0, 0), 6.4)
# braces
for sx, nm in ((-1, "left"), (1, "right")):
    for bn, (y, z) in BRACES.items():
        half = "front" if y > SPLIT else "rear"
        plate = f"{nm} side plate " + ("front" if y > 30 else "rear")
        for dz in (-6, 6):
            screw((sx * W_IN, y, z + dz), (sx, 0, 0), 12, [f"{nm} channel wall {half}"], None, label="brace to wall")
            insert(f"{nm} {bn} brace", (sx * W_OUT, y, z + dz), (sx, 0, 0))
            screw((sx * SP_OUT, y, z + dz), (-sx, 0, 0), 12, [plate], None, cb=4.0, label="plate to brace", cone=True)
            insert(f"{nm} {bn} brace", (sx * SP_IN, y, z + dz), (-sx, 0, 0), 6.5)
# belt bed
for sx, nm in ((-1, "left"), (1, "right")):
    for s in (90.0, 235.0):
        p = P(s, -6.8)
        half = "front" if p[0] > SPLIT else "rear"
        screw((sx * W_OUT, p[0], p[1]), (-sx, 0, 0), 12, [f"{nm} channel wall {half}"], None, label="bed", cone=True)
        insert("belt bed", (sx * (W_IN - 0.1), p[0], p[1]), (-sx, 0, 0))
# side plate lap joints
for sx, nm in ((-1, "left"), (1, "right")):
    for z in (75.0, 96.0):
        screw((sx * SP_OUT, 30, z), (-sx, 0, 0), 8, [f"{nm} side plate front"], None, cb=3.0, label="lap", cone=True)
        insert(f"{nm} side plate rear", (sx * (SP_IN + 5), 30, z), (-sx, 0, 0), 5.0)
# bench feet
for sx, nm in ((-1, "left"), (1, "right")):
    for fn, y in FEET.items():
        for dy in (-7, 7):
            screw((sx * (SP_IN - 6), y + dy, 33), (sx, 0, 0), 12, [f"{nm} {fn} bench foot"], None, cb=0.0, label="foot")
            insert(f"{nm} side plate {'front' if y > 0 else 'rear'}", (sx * SP_IN, y + dy, 33), (sx, 0, 0), 6.4)
# intake motor to mount (into the gearbox face), mount to right wall
for a in (90, 270):
    p = (M[0] + 16 * cos(radians(a)), M[1] + 16 * sin(radians(a)))
    screw((MOT_FACE - 5, p[0], p[1]), (1, 0, 0), 8, ["intake motor mount"], None, label="motor")
for p in POSTS:
    half = "front" if p[0] > SPLIT else "rear"
    screw((MOT_FACE, p[0], p[1]), (-1, 0, 0), 30, ["intake motor mount"], None, label="mount")
    insert(f"right channel wall {half}", (W_OUT, p[0], p[1]), (-1, 0, 0), 6.5)
# servo ears to bracket (one screw an end, on a diagonal), bracket to left wall
for s, x in zip(EARS, (QX - 5, QX + 5)):
    screw(QP(s, x, 22.7), (0, -N[0], -N[1]), 8, [], None, cb=3.0, label="servo")
    insert("gate servo bracket", QP(s, x, 16.9), (0, -N[0], -N[1]), 6.0)
for s in (SF - 36, SF + 16):
    screw((-W_OUT - 4, *P(s, 4)), (1, 0, 0), 8, ["gate servo bracket"], None, cb=0.0, label="bracket")
    insert("left channel wall rear", (-W_OUT, *P(s, 4)), (1, 0, 0), 5.5)
# rubber band pegs: one screw under each plate tab
for sx, nm in ((-1, "left"), (1, "right")):
    for s in TABS:
        p = P(s, 30)
        half = "front" if p[0] > SPLIT else "rear"
        screw((sx * (W_OUT + 2.0), p[0], p[1]), (-sx, 0, 0), 8, [], None, cb=0.0, label="band peg")
        w_ = f"{nm} channel wall {half}"                   # pilot only: no insert
        parts[w_]["solid"] = one(parts[w_]["solid"] - cyl((sx * (W_OUT + 0.1), p[0], p[1]), (-sx, 0, 0), PILOT / 2, 6.6))

# ======================= poses, balls, field, keep-outs =======================
def gate_loc(deg):
    base = Plane(origin=Vector(*QP(SF, QX, 0)), z_dir=ND).location
    return base * Location((0, 0, 0), (0, 0, deg)) * base.inverse()


def plate_loc(gap):
    d = gap - GAP_MIN
    return Location((0, N[0] * d, N[1] * d))


# pick the turning direction that carries the tip up the ramp
_tip = Vertex(*QP(SF, -25, HF))
GATE_SIGN = 1 if ((gate_loc(30) * _tip).Y - _tip.Y) * T[0] > 0 else -1
OPEN = 75 * GATE_SIGN


def lead_s(r):
    return SF - sqrt((r + 5) ** 2 - (TIP_X - 5) ** 2 - max(0.0, ARM_H + 3.5 - r) ** 2)


def on_ramp(s, r):
    y, z = P(s, r); return (y, max(z, r))


def lip_spot(r):
    y = 175.0
    def dist(y):
        best = 1e9
        for (a, b) in ((LIP[1], LIP[2]), (LIP[0], LIP[1])):
            for k in range(101):
                q = (a[0] + (b[0] - a[0]) * k / 100, a[1] + (b[1] - a[1]) * k / 100)
                best = min(best, sqrt((y - q[0]) ** 2 + (r - q[1]) ** 2))
        return best
    while dist(y) > r + 0.02:
        y -= 0.05
    return (y, r)


POSES, balls, plate_gap = {}, [], {}


def pose(name, ball_list=(), gap=GAP_MIN, gate=0):
    d = {}
    if gap != GAP_MIN:
        d["plate"] = plate_loc(gap)
    if gate:
        d["gate"] = gate_loc(gate)
    POSES[name] = d
    plate_gap[name] = gap
    for tag, p, dia in ball_list:
        balls.append({"name": f"ball {tag} ({name})", "kind": "ball", "poses": [name],
                      "solid": Solid.make_sphere(dia / 2, Plane(origin=(0, p[0], p[1])))})


FLOWER_Y = F[0] + 48.0
pose("empty")
pose("plate at top of travel", gap=GAP_MAX)
pose("launching", gap=GAP_MAX, gate=OPEN)     # no ball: used by the whole robot
for k, d in POLLEN.items():
    r = d / 2
    lift = max(GAP_MIN, d)
    pose(f"floor pickup {k}", [("1", (F[0] + 52, r), d)])
    pose(f"flower pickup {k}", [("1", (FLOWER_Y, r), d), ("above", (FLOWER_Y, 3 * r), d)])
    pose(f"on lip {k}", [("1", lip_spot(r), d)])
    pose(f"entering plate {k}", [("1", on_ramp(72, r), d)], gap=lift)
    pose(f"halfway {k}", [("1", on_ramp(120, r), d)], gap=lift)
    pose(f"at gate {k}", [("1", on_ramp(lead_s(r), r), d)], gap=lift)
    pose(f"four held {k}", [(str(i + 1), on_ramp(lead_s(r) - 2 * r * i, r), d) for i in range(4)], gap=lift)
    pose(f"gate half open {k}", [("1", on_ramp(lead_s(r), r), d), ("2", on_ramp(lead_s(r) - d, r), d)], gap=lift, gate=OPEN / 2)
    pose(f"gate open {k}", [("1", on_ramp(lead_s(r) + 30, r), d), ("2", on_ramp(lead_s(r) + 30 - d, r), d)], gap=lift, gate=OPEN)

# rubber bands from each tab down to its peg, drawn for each plate height
for gap in sorted(set(plate_gap.values())):
    who = [n for n, g in plate_gap.items() if g == gap]
    for sx, nm in ((-1, "left"), (1, "right")):
        for s in TABS:
            bought(f"rubber band {nm} {int(s)} gap {gap:.1f}", rbox(*sorted((sx * (W_OUT + 0.6), sx * (W_OUT + 1.8))), s - 1.5, s + 1.5, 30, gap + PLATE_T + 1),
                   "#32 rubber band, about 0.3 N pull as fitted (to choose)", "assumed", poses=who, soft=True)

FIELD = []

# fit coupon, away from the mechanism: print before anything else
cp = box(250, 330, -40, 20, 0, 9)
cp = cp - cyl((266, -22, 2), (0, 0, 1), BRG_D / 2, 8) - cyl((266, -22, 1), (0, 0, 1), RELIEF / 2, 9)     # 608 press, relief
cp = cp - cyl((292, -28, -1), (0, 0, 1), BORE / 2, 11)                                                   # rod bore
cp = cp - cyl((306, -28, -1), (0, 0, 1), INS_D / 2, 11) - cyl((318, -28, -1), (0, 0, 1), CL_SCREW / 2, 11)
cp = cp - cyl((318, -28, 9 - CB_H), (0, 0, 1), CB_D / 2, 5)                                              # insert, screw, counterbore
cp = cp - Solid.extrude(Face(Wire.make_polygon([Vector(292 + (HEX + CL_HEX) / sqrt(3) * cos(radians(60 * i)), -8 + (HEX + CL_HEX) / sqrt(3) * sin(radians(60 * i)), -1) for i in range(6)], close=True)), Vector(0, 0, 11))
cp = cp - cyl((318, -8, -1), (0, 0, 1), 4.2, 11)                                                          # shaft hole in the wall skin
cp = cp - cyl((306, -8, -1), (0, 0, 1), PILOT / 2, 11)                                                  # self-tapped M3
cp = cp - box(284, 292.4, 6, 9.2, -1, 10)                                                                # plate tab slot
printed("fit coupon petg", one(cp), (0, 0, 0), "PETG", 4, 25)
printed("fit coupon tpu", one(cyl((345, -10, 0), (0, 0, 1), HUB_R, 15) - cyl((345, -10, -1), (0, 0, 1), TPU_BORE / 2, 17)), (0, 0, 0), "TPU", 3, 20)
for n_ in ("fit coupon petg", "fit coupon tpu"):
    parts[n_]["poses"] = ["fit coupon"]
pose("fit coupon")


def label(name, text, at, normal, x_dir, size=7.0):
    """Letters cut 0.6 deep into a face that prints upward."""
    pl_ = Plane(origin=Vector(*at), x_dir=Vector(*x_dir), z_dir=Vector(*normal))
    sk = pl_ * Text(text, font_size=size, font_style=FontStyle.BOLD)
    cut = extrude(sk, amount=-0.6, dir=Vector(*normal))
    s_ = parts[name]["solid"]
    for c in cut.solids():
        v0 = s_.volume
        s_ = one(s_ - c)
        assert v0 - s_.volume > 0.05, (name, text)
    parts[name]["solid"] = s_


for sx, nm, tag in ((-1, "left", "L"), (1, "right", "R")):
    face = (-sx, 0, 0)          # inner faces of walls and front plates print upward
    label(f"{nm} channel wall front", tag + "F", (sx * W_IN, 40, 75), face, (0, -sx, 0), 10)
    label(f"{nm} channel wall rear", tag + "R", (sx * W_IN, -40, 118), face, (0, -sx, 0), 10)
    label(f"{nm} wall splice", tag, (sx * W_OUT, 0, 122), face, (0, -sx, 0), 8)
    label(f"{nm} side plate front", tag + " FRONT", (sx * SP_IN, 120, 75), face, (0, -sx, 0), 9)
    label(f"{nm} side plate rear", tag + " REAR", (sx * SP_OUT, -80, 120), (sx, 0, 0), (0, sx, 0), 9)
    for bn, (y, z) in BRACES.items():
        label(f"{nm} {bn} brace", tag + " " + bn.upper(), (sx * 112 if bn != "high" else sx * 75, y, z + 12), (0, 0, 1), (1, 0, 0), 6)
    for fn, y in FEET.items():
        label(f"{nm} {fn} bench foot", tag + fn[0].upper(), (sx * (SP_IN - 16), y, 6), (0, 0, 1), (1, 0, 0), 7)


def field(name, solid, poses=None):
    q = {"name": name, "kind": "field", "solid": solid}
    if poses:
        q["poses"] = poses
    FIELD.append(q)


flower = [n for n in POSES if n.startswith("flower")]
ring = lambda z0, z1, ri: one(cyl((0, FLOWER_Y, z0), (0, 0, 1), RING_R, z1 - z0) - cyl((0, FLOWER_Y, z0 - 1), (0, 0, 1), ri, z1 - z0 + 2))
field("flower lower ring", ring(0, RING_T, RING_HOLE / 2), flower)
field("flower middle ring", ring(MID_Z, MID_Z + 10, MID_ID / 2), flower)

# keep-outs: where the early layout puts things this mechanism does not include (inches -> mm, X = -layout y)
I = 25.4


def lbox(name, at, size, rot=0):
    x, y, z = at; dx, dy, dz = size
    s = Solid.make_box(dy * I, dx * I, dz * I, Plane(origin=(-dy * I / 2, -dx * I / 2, -dz * I / 2)))
    s = Location((-y * I, x * I, z * I), (rot, 0, 0)) * s
    field("keepout " + name, s)


def lcyl(name, at, d, w):
    x, y, z = at
    field("keepout " + name, cyl((-y * I - w * I / 2, x * I, z * I), (1, 0, 0), d * I / 2, w * I))


lcyl("flywheel", (-1.5, 0, 11.0), 3.543, 1.0)
lcyl("flywheel shaft", (-1.5, -0.055, 11.0), 0.197, 5.3)
lcyl("flywheel motor", (-1.5, 4.4, 11.0), 1.46, 3.0)
lcyl("flywheel coupler", (-1.5, 2.625, 11.0), 0.8, 0.75)
lcyl("disc guard", (-1.5, -2.6, 11.0), 3.9, 0.7)
lbox("left bearing mount", (-1.5, 2.05, 10.1), (1.6, 0.3, 3.0))
lbox("right bearing mount", (-1.5, -2.05, 10.1), (1.6, 0.3, 3.0))
for i, (x, z, a) in enumerate([(-5.79, 11.912, 102), (-5.886, 11.0, 90), (-5.79, 10.088, 78), (-5.507, 9.216, 66), (-5.048, 8.422, 54), (-4.435, 7.741, 42)]):
    lbox(f"hood {i + 1}", (x, 0, z), (0.922, 3.8, 0.2), -a)
lbox("control hub", (1.015, 5.62, 6.03), (5.63, 1.16, 4.06))
lbox("battery", (0.035, 0, 1.355), (4.47, 3.56, 0.91))
lbox("battery tray", (0.1, 0, 0.85), (6.2, 4.0, 0.1))
lbox("main switch", (-7.5, -7.1, 6.0), (2.0, 1.0, 1.0))
lbox("left sign", (0.5, 6.675, 6.5), (7, 0.15, 3))
lbox("right sign", (0.5, -6.675, 6.5), (7, 0.15, 3))
for sy, nm in ((1, "left"), (-1, "right")):
    lcyl(f"{nm} drive wheel", (-6.5, sy * 7.4, 1.77), 3.543, 0.6)
    lcyl(f"{nm} omni wheel", (4.5, sy * 7.1, 1.77), 3.543, 0.6)
    lcyl(f"{nm} drive motor", (-6.5, sy * 4.025, 1.77), 1.75, 4.35)
for x, z, nm in ((-3.2, 0.9, "mid"), (3.4, 0.9, "front")):
    lbox(f"{nm} low frame brace", (x, 0, z), (0.4, 12.4, 0.4))

PARTS = list(parts.values()) + hardware + balls + FIELD

OK = [
    ("608 flap axle *", "*side plate front", "bearing pressed into its pocket"),
    ("608 upper roller *", "*channel wall rear", "bearing pressed into its pocket"),
    ("608 lower roller *", "*channel wall front", "bearing pressed into its pocket"),
    ("608 tension idler *", "*channel wall rear", "bearing pressed into its pocket"),
    ("608 motor shaft", "right channel wall rear", "bearing pressed into its pocket"),
    ("flap axle 8mm rod", "flap roller", "rod pressed into the soft TPU bore, 0.1 per side"),
    ("rubber band *", "sprung plate", "band loops over the tab"),
    ("rubber band *", "screw * band peg", "band loops round the peg screw"),
    ("screw * band peg", "*channel wall*", "M3 cuts its own thread in a 2.7 pilot"),
    ("screw * guard", "right side plate rear", "M3 cuts its own thread in a 2.7 pilot"),
]
OK += [
    (q["name"], q["name"].split(" in ", 1)[1], "heat-set insert melted into a hole 0.3 per side under its size")
    for q in hardware if q["name"].startswith("insert ")
] + [
    ("flap roller", "flower middle ring", "soft TPU flaps fold under the ring; the rigid hub and rod stay below it"),
]
