"""hive-tips: the intake and lift, from a POLLEN ball leaving the FLOWER opening to the magazine's S1 gate,
on a frame that stands on a bench board (the bench stand is bench-only and is left out of the chain sweep).

Built in the layout frame (x forward, y left, z up; inches written as S * value) and turned into CAD
(X right, Y forward, Z up, mm) by one rotation of +90 deg about Z at the end (`cad()`).
Launcher, drive, deck and electronics come in as field parts where they meet it.
"""
import math

from build123d import Axis, Box, Location, Plane, Rotation, Solid, Sphere, Vector

S = 25.4  # mm per inch

# ---- dimensions (mm) and where each comes from ---------------------------------------------------
BALL_D = 2.8 * S        # sourced: games/biobuzz/field.md, POLLEN diameter ~2.8 in
BALL_MIN_D = 2.65 * S   # assumed: lower end of the range the concept's flight check uses (not measured)
BALL_MAX_D = 2.95 * S   # assumed: upper end of the same range
HEX5 = 5.77             # sourced: REV-41-1362 5 mm hex shaft, across corners (library json)
GRIP_D = 25.4           # sourced: REV-41-2150 1 in grip wheel
GRIP_W = 15.0           # sourced: REV-41-2150 width (dimensions.csv)
SPR_OD = 33.68          # sourced: REV-41-1339 15-tooth #25 sprocket OD (dimensions.csv)
SPR_W = 15.0            # sourced: REV-41-1339 width
BRG_OD = 9.0            # sourced: REV-41-1326 through-bore bearing OD (dimensions.csv)
BRG_L = 5.0             # sourced: REV-41-1326 length
BRG_BORE = 5.9          # assumed: bore that takes the 5 mm hex shaft; REV-41-1326 bore not in the files
SEAT_D = 8.8            # computed: printed bearing seat, 0.2 mm under the bearing OD (press fit, PETG assumed)
PIN_D = HEX5            # sourced: REV-41-1347 5 mm hex hinge pin
PIN_CUT = 1.2           # cut from the 75 mm REV-41-1347 pin
COLLAR_D = 13.0         # sourced: REV-41-1327 shaft collar OD
COLLAR_L = 8.0          # sourced: REV-41-1327 length
CHAIN_W = 6.35          # assumed: #25 chain width, NOT in the files; to measure on the kit chain
PITCH_R = 0.6           # computed: chain pitch radius on the 15T #25 sprocket (30.5 mm dia)
M3_D = 3.0              # sourced: M3 screw shank (FIT0224 kit)
M3_HOLE = 3.6           # computed: clearance hole for M3 (3.0 mm shank plus 0.3 mm each side)
M3_HEAD_D = 5.5         # sourced: M3 truss head (FIT0224 kit)
M3_HEAD_H = 2.0         # sourced: M3 truss head height
M3_NUT_D = 6.4          # computed: M3 nut across corners
M3_NUT_H = 2.4          # sourced: M3 nut thickness (FIT0224 kit)
INS_OD = 4.2            # assumed: M3 heat-set insert OD; the printed hole is the same size (press in)
INS_L = 6.0             # assumed: M3 heat-set insert length
SERVO_U, SERVO_V, SERVO_H = 40.05, 20.15, 37.9   # sourced: REV-41-3334 body (case)
EAR_L = 54.0            # sourced: REV-41-3334 ears, tip to tip
EAR_T = 2.8             # sourced: REV-41-3334 ear thickness
HORN_L, HORN_W, HORN_T = 40.0, 13.0, 7.0          # sourced: REV-41-1820 double arm, 25T spline
PRINT_MATERIAL = "PETG"

# standard M3 lengths (mm) that can be bought; each screw uses the shortest one that fits its stack
STD_MM = [8, 10, 12, 16, 20, 25, 30, 35]
STD_IN = [m / S for m in STD_MM]
NUT_T = M3_NUT_H / S
PROTRUDE = 1.0 / S      # the thread must stand out of a nut by at least 1 mm
ENG_MIN = 2.0 / S       # thread engagement in tapped or insert material: at least 2 mm ...
TAP_MAX = 5.5 / S       # ... and at most 5.5 mm in a motor face
WOOD_MIN = 8.0 / S      # screws into the bench board: at least 8 mm
HEAD_H = M3_HEAD_H / S

# ---- helpers -------------------------------------------------------------------------------------
def P(*v):
    return Vector(*(c * S for c in v))


def turn(r):
    """Layout convention, copied from scripts/layout.py: rotate about x, then y, then z, all fixed axes."""
    return Rotation(0, 0, r[2]) * Rotation(0, r[1], 0) * Rotation(r[0], 0, 0)


def unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def add(a, b, s=1.0):
    return tuple(x + s * y for x, y in zip(a, b))


def dist(a, b):
    return math.dist(a, b)


D_VEC = (-0.5456, 0.0, 0.8379)           # chain direction up the lift (x, z), toward the top sprocket
N_VEC = (0.8379, 0.0, 0.5457)            # normal to the chain plane, toward the carrying side
H_VEC = (-0.8380, 0.0, -0.5457)          # door height direction (= -N)
DOOR_C = (1.9763, 5.9, 8.2541)           # side door centre
DOOR_ROT = (0, -123.09743776395024, 0)
LIFT_ROT = DOOR_ROT
B = (4.75, 4.0, 2.9)                     # lift bottom sprocket centre
T = (-2.2565, 4.0, 13.649)               # lift top sprocket centre
Y_LANE = 4.0                             # the chain and the POLLEN lane
BASE_Z = 0.636                           # top of the base plates (bench stand)
FOOT_Z = BASE_Z + 0.236                  # top of a foot bolted to the base

PARTS = []
HOLES = []       # clearance holes (layout frame), cut from printed parts and field parts
PLATE_SLOTS = []  # slots in the side plates only (top block tension)
BENCH_NAMES = ("base plate", "bench post", "M3 x 30 screw bench", "bench board")


def add_part(name, kind, solid, **kw):
    PARTS.append({"name": name, "kind": kind, "solid": solid, **kw})


def printed(name, solid, **kw):
    add_part(name, "printed", solid, material=PRINT_MATERIAL, walls=4, infill=30, **kw)


def bought(name, solid, part, basis="sourced", **kw):
    add_part(name, "bought", solid, part=part, basis=basis, **kw)


def field(name, solid, **kw):
    add_part(name, "field", solid, **kw)


def ball_part(name, solid, poses):
    add_part(name, "ball", solid, poses=poses)


def bx(c, size, rot=(0, 0, 0)):
    return Location(P(*c)) * turn(rot) * Box(*(v * S for v in size))


def cyl(p0, p1, d_mm):
    """Cylinder from layout point p0 to p1 (inches), diameter in mm."""
    v = add(p1, p0, -1.0)
    L = math.sqrt(sum(c * c for c in v))
    return Solid.make_cylinder(d_mm / 2, L * S, Plane(origin=P(*p0), z_dir=Vector(*unit(v))))


def cyl_c(c, d_mm, length_in, axis):
    """Cylinder centred on c along a layout axis 'x', 'y' or 'z'."""
    u = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[axis]
    half = tuple(c_ / 2 * length_in for c_ in u)
    return cyl(add(c, half, -1.0), add(c, half), d_mm)


def ball(c, d=BALL_D):
    return Location(P(*c)) * Sphere(d / 2)


def shift(c, v, s):
    return (c[0] + s * v[0], c[1] + s * v[1], c[2] + s * v[2])


def bearing(c, axis="y"):
    """REV-41-1326 through-bore bearing: sourced OD and length, bore assumed. Press fit in its seat."""
    return cyl_c(c, BRG_OD, BRG_L / S, axis) - cyl_c(c, BRG_BORE, 1.0, axis)


def seat(c, axis="y", length=2.0):
    """Bearing seat through a printed block: SEAT_D, under the bearing OD."""
    return cyl_c(c, SEAT_D, length, axis)


def collar(c, axis="y"):
    """REV-41-1327 shaft collar, bored to the 5 mm shaft (touching)."""
    return cyl_c(c, COLLAR_D, COLLAR_L / S, axis) - cyl_c(c, HEX5, 1.0, axis)


def wheel(c, d_mm, w_in, axis="y"):
    """Wheel or sprocket with its 5 mm hex bore (touching the shaft)."""
    return cyl_c(c, d_mm, w_in, axis) - cyl_c(c, HEX5, 1.0, axis)


def std_at_least(need_in):
    for L in STD_IN:
        if L >= need_in - 1e-9:
            return L
    raise ValueError(f"no standard M3 length for {need_in * S:.1f} mm")


def fasten(name, head, axis, stack, mode):
    """One M3 screw. head: the point on the outer face where the head sits; axis: unit vector into the joint;
    stack: distance from the head face to the far material (nut, insert or thread start).
    mode 'nut': a nut on the far face, length = stack + nut + 1 mm.
    mode 'insert': a heat-set insert starts at the far face, 6 mm deep, screw engages 2 mm or more.
    mode 'tap': the screw threads into the far material (2 to 5.5 mm).
    mode 'wood': into the bench board, at least 8 mm.
    Length is the shortest buyable length that fits; the drawn shank is exactly that length."""
    a = unit(axis)
    if mode == "nut":
        L = std_at_least(stack + NUT_T + PROTRUDE)
    elif mode == "insert":
        L = std_at_least(stack + ENG_MIN)
        assert L <= stack + INS_L / S + 1e-6, f"{name}: insert too shallow for {L * S:.0f} mm screw"
    elif mode == "tap":
        L = std_at_least(stack + ENG_MIN)
        assert L <= stack + TAP_MAX + 1e-6, f"{name}: thread too deep"
    elif mode == "wood":
        L = std_at_least(stack + WOOD_MIN)
    else:
        raise ValueError(mode)
    mm = round(L * S)
    tip = add(head, a, L)
    back = add(head, a, -HEAD_H)
    label = f"M3 x {mm} screw {name}"
    bought(label, cyl(head, tip, M3_D) + cyl(back, head, M3_HEAD_D), "M3 screw (FIT0224 kit)" if mm in (8, 10, 12) else "M3 screw (buy)")
    HOLES.append(cyl(add(back, a, -0.02), add(tip, a, 0.03), M3_HOLE))
    if mode == "nut":
        n0 = add(head, a, stack)
        bought(f"M3 nut for {label}", cyl(n0, add(n0, a, NUT_T), M3_NUT_D), "M3 nut (FIT0224 kit)")
    if mode == "insert":
        i0 = add(head, a, stack)
        i1 = add(i0, a, INS_L / S)
        HOLES.append(cyl(i0, i1, INS_OD))
        bought(f"insert M3 for {label}", cyl(i0, i1, INS_OD) - cyl(i0, i1, M3_D), "M3 heat-set insert", basis="assumed")
    return mm


def grub(name, outer, inward, length_in):
    """M3 grub screw: no head, from the collar's outer face into the shaft."""
    bought(f"M3 x 6 grub screw {name}", cyl(outer, inward, M3_D), "M3 grub screw (buy)", basis="sourced")


# ---- the chain loop: one path for the strands, the wraps and the flights -----------------------------------
B2 = (B[0], B[2])
T2 = (T[0], T[2])
DV2 = (D_VEC[0], D_VEC[2])
NV2 = (N_VEC[0], N_VEC[2])
LSTR = dist(B2, T2)
A0 = math.degrees(math.atan2(NV2[1], NV2[0]))      # where the carry strand leaves the top sprocket (33 deg)
LARC = PITCH_R * math.pi
LOOP = 2 * LSTR + 2 * LARC
HALF_PI = math.pi / 180 * PITCH_R                  # inches of loop per degree of wrap
TYPE = {"carry": (1.05, 1.9), "return": (0.85, 1.5), "wrap": (1.1, 1.8)}   # (offset of the plate centre, height)


def loop_at(s):
    """Point on the chain pitch line at loop distance s: (x, z) point, tangent t, outward normal o, segment."""
    s = s % LOOP
    if s < LSTR:
        p = (B2[0] + PITCH_R * NV2[0] + s * DV2[0], B2[1] + PITCH_R * NV2[1] + s * DV2[1])
        return p, DV2, NV2, "carry"
    if s < LSTR + LARC:
        th = math.radians(A0 + (s - LSTR) / HALF_PI)
        p = (T2[0] + PITCH_R * math.cos(th), T2[1] + PITCH_R * math.sin(th))
        return p, (-math.sin(th), math.cos(th)), (math.cos(th), math.sin(th)), "top"
    if s < 2 * LSTR + LARC:
        sig = s - LSTR - LARC
        p = (T2[0] - PITCH_R * NV2[0] - sig * DV2[0], T2[1] - PITCH_R * NV2[1] - sig * DV2[1])
        return p, (-DV2[0], -DV2[1]), (-NV2[0], -NV2[1]), "return"
    th = math.radians(A0 + 180 + (s - 2 * LSTR - LARC) / HALF_PI)
    p = (B2[0] + PITCH_R * math.cos(th), B2[1] + PITCH_R * math.sin(th))
    return p, (-math.sin(th), math.cos(th)), (math.cos(th), math.sin(th)), "bottom"


def flight_frame(s, kind):
    """Flight plate centre (layout 3D), plane (origin, x = tangent, z = -normal) and the segment it is on."""
    p, t, o, seg = loop_at(s)
    off, h = TYPE[kind]
    centre = (p[0] + off * o[0], Y_LANE, p[1] + off * o[1])
    return centre, t, o, h, seg


def flight_plane(s, kind):
    centre, t, o, h, seg = flight_frame(s, kind)
    return Plane(origin=P(*centre), x_dir=Vector(t[0], 0, t[1]), z_dir=Vector(-o[0], 0, -o[1]))


def flight_solid(s, kind, foot=True):
    """A flight: a 0.15 in plate standing on the chain, with a foot on the chain's top face (carry and return)."""
    centre, t, o, h, seg = flight_frame(s, kind)
    phi = math.degrees(math.atan2(-t[1], t[0]))
    rot = (0, phi, 0)
    plate = bx(centre, (0.15, 0.9, h), rot)
    if not foot:
        return plate
    p, _, _, _ = loop_at(s)
    foot_c = (p[0] + 0.2 * o[0], Y_LANE, p[1] + 0.2 * o[1])
    return plate + bx(foot_c, (0.6, 0.9, 0.2), rot)


def s_on_straight_carry(p2):
    return (p2[0] - (B2[0] + PITCH_R * NV2[0])) * DV2[0] + (p2[1] - (B2[1] + PITCH_R * NV2[1])) * DV2[1]


def s_of_flight(c, kind):
    """Loop distance of a flight whose centre is at layout point c (x, y, z), from its layout position."""
    x, z = c[0], c[2]
    if kind == "carry":
        return s_on_straight_carry((x, z))
    if kind == "return":
        sig = ((T2[0] - PITCH_R * NV2[0] - x) * DV2[0] + (T2[1] - PITCH_R * NV2[1] - z) * DV2[1])
        return LSTR + LARC + sig
    ang = math.degrees(math.atan2(z - B2[1], x - B2[0])) % 360
    rel = (ang - (A0 + 180)) % 360
    return 2 * LSTR + LARC + rel * HALF_PI


def s_top_arc(theta_deg):
    return LSTR + ((theta_deg - A0) % 360) * HALF_PI


def s_bottom_arc(theta_deg):
    return 2 * LSTR + LARC + ((theta_deg - (A0 + 180)) % 360) * HALF_PI


def to_cad_loc(loc):
    R = Location((0, 0, 0), (0, 0, 90))
    return R * loc * R.inverse()


def cad(s):
    """Layout frame -> CAD frame: X right, Y forward."""
    return Location((0, 0, 0), (0, 0, 90)) * s


# ---- the POLLEN positions in the hand-overs (x, z in layout inches) and the solved flight angles -------
def seg_dist(p, cen, a, r0, r1):
    best = 9.0
    for i in range(201):
        r = r0 + (r1 - r0) * i / 200
        q = (cen[0] + r * math.cos(math.radians(a)), cen[1] + r * math.sin(math.radians(a)))
        best = min(best, math.dist(p, q))
    return best


def solve_angle(ball_xz, cen, lo, hi, r0, r1, want=1.478):
    best = None
    for k in range(int(lo * 20), int(hi * 20) + 1):
        a = k / 20.0
        d = abs(seg_dist(ball_xz, cen, a, r0, r1) - want)
        if best is None or d < best[1]:
            best = (a, d)
    return best[0]


ROLL_BALL_XZ = (7.6, 3.4)                           # POLLEN on the grip wheel top
ANG_BOTTOM = solve_angle(ROLL_BALL_XZ, B2, -40, -5, 0.7, 2.5)   # wrap flight pushing it from behind
TOP_BALL_XZ = (T[0] + 2.73 * math.cos(math.radians(-9.8)), T[2] + 2.73 * math.sin(math.radians(-9.8)))
OVER_BALL_ANG = 95.0                                 # POLLEN riding the top wrap, 2.1 in from the sprocket centre
OVER_BALL_XZ = (T[0] + 2.1 * math.cos(math.radians(OVER_BALL_ANG)), T[2] + 2.1 * math.sin(math.radians(OVER_BALL_ANG)))
ANG_TOP_OVER = solve_angle(OVER_BALL_XZ, T2, 0, 90, 0.7, 2.6)   # carry flight 3 on the wrap, behind the POLLEN

# ---- bench stand: board, base plates on posts, bolts into the board (bench only; not in the chain sweep)
field("bench board (stand-in, 3/4 in plywood)", bx((3.25, 0.5, -0.375), (18.5, 19.0, 0.75)))
POST_Z = 0.4
POSTS = {
    "a": ((6.2, 7.0), (-1.2, -0.4)), "b": ((6.2, 7.0), (-6.45, -5.65)), "c": ((6.2, 7.0), (2.475, 3.275)),
    "d": ((6.22, 7.02), (6.28, 7.08)), "e": ((8.0, 8.8), (6.9, 7.7)), "f": ((3.5, 4.3), (0.9, 2.0)),
    "g": ((5.2, 6.0), (0.9, 2.0)), "h": ((2.6, 3.4), (7.4, 8.2)), "i": ((3.8, 4.6), (7.4, 8.2)),
    "j": ((2.6, 3.4), (-6.6, -5.8)), "k": ((3.8, 4.6), (-6.6, -5.8)),
}
for k, ((x0, x1), (y0, y1)) in POSTS.items():
    add_part(f"bench post {k} (on board)", "printed", bx(((x0 + x1) / 2, (y0 + y1) / 2, POST_Z / 2),
                                                      (x1 - x0, y1 - y0, POST_Z)),
             material=PRINT_MATERIAL, walls=4, infill=30)
printed("base plate A (on posts)", bx((6.0, -3.2, (POST_Z + BASE_Z) / 2), (6.9, 6.4, BASE_Z - POST_Z)))
printed("base plate B (on posts)", bx((5.55, 4.0, (POST_Z + BASE_Z) / 2), (6.0, 7.6, BASE_Z - POST_Z)))


# ---- intake: motor, flanges, bearing blocks, shaft, wheels, collars ----------------------------------------------
bought("intake Core Hex motor (REV-41-1300)", bx((7.6, -3.57, 1.5), (1.44, 3.94, 1.36)), "REV-41-1300 Core Hex")
# near flange: plate on the motor's output face (y -1.6), foot on the base; two M3 tapped into the motor's 16 mm circle
printed("intake motor flange, output side (with foot)",
        bx((7.6, -1.48, 1.5), (1.44, 0.24, 1.36)) - cyl((7.6, -2.0, 1.5), (7.6, 0.0, 1.5), 6.2)
        + bx((7.5, -0.8, (BASE_Z + FOOT_Z) / 2), (2.0, 1.6, FOOT_Z - BASE_Z)))
for dx in (-0.315, 0.315):
    fasten(f"intake motor flange to output face (x {dx:+.3f})", (7.6 + dx, -1.36, 1.5), (0, -1, 0), 0.24, "tap")
# far flange: plate on the motor's other face (y -5.54), foot on the base
printed("intake motor flange, far side (with foot)",
        bx((7.6, -5.64, 1.5), (1.44, 0.2, 1.36))
        + bx((7.5, -6.07, (BASE_Z + FOOT_Z) / 2), (2.0, 0.66, FOOT_Z - BASE_Z)))
for dx in (-0.315, 0.315):
    fasten(f"intake motor flange to far face (x {dx:+.3f})", (7.6 + dx, -5.74, 1.5), (0, 1, 0), 0.2, "tap")
bought("intake shaft", cyl((7.6, -1.6, 1.5), (7.6, 7.315, 1.5), HEX5), "REV-41-1362 cut 8.9 in")
bought("intake grip wheel", wheel((7.6, 4.0, 1.5), GRIP_D, GRIP_W / S), "REV-41-2150 1 in grip wheel")
bought("intake sprocket 15T", wheel((7.6, 5.75, 1.5), SPR_OD, SPR_W / S), "REV-41-1339 15T")
for nm, y in (("grip inboard", 3.5475), ("grip outboard", 4.4525), ("sprocket inboard", 5.2975),
              ("sprocket outboard", 6.2025), ("shaft end", 7.1575)):
    bought(f"collar intake {nm}", collar((7.6, y, 1.5)), "REV-41-1327 collar")
    grub(f"intake {nm}", (7.6, y, 1.5 + COLLAR_D / 2 / S), (7.6, y, 1.5), COLLAR_D / 2 / S)
# inboard intake block: bearing 2.9 in from the motor (was 0.9), so the grip pinch moment halves
printed("intake bearing block, inboard (with foot)",
        bx((7.6, 2.875, (BASE_Z + 2.0) / 2), (1.2, 0.95, 2.0 - BASE_Z)) - seat((7.6, 2.875, 1.5), "y", 1.5)
        + bx((7.5, 2.875, (BASE_Z + FOOT_Z) / 2), (2.0, 0.95, FOOT_Z - BASE_Z)))
bought("intake bearing (inboard)", bearing((7.6, 2.875, 1.5)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
# outboard intake block: slotted foot for chain 2 tension
printed("intake bearing block, outboard (with slotted foot)",
        bx((7.6, 6.68, (BASE_Z + 2.2) / 2), (1.2, 0.64, 2.2 - BASE_Z)) - seat((7.6, 6.68, 1.5), "y", 1.5)
        + bx((7.5, 6.68, (BASE_Z + FOOT_Z) / 2), (2.0, 0.64, FOOT_Z - BASE_Z)))
HOLES.append(bx((6.62, 6.68, 0.6), (0.5, 0.14, 3.0)))           # slot for the bolt at x 6.62 (chain 2 tension)
bought("intake bearing (outboard)", bearing((7.6, 6.68, 1.5)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
fasten("intake outboard block to base, slot (x 6.62)", (6.62, 6.68, FOOT_Z), (0, 0, -1), FOOT_Z, "wood")
fasten("intake outboard block to base (x 8.40)", (8.40, 6.68, FOOT_Z), (0, 0, -1), FOOT_Z, "wood")
# nose colour sensor on its bracket, the bracket screwed to the outboard block through its own face
bought("nose colour sensor REV-31-1557", bx((8.0, 6.25, 2.6), (1.634, 0.661, 0.591)), "REV-31-1557 Color Sensor V3")
printed("nose sensor bracket", bx((8.0, 6.2025, 2.4), (1.9, 0.315, 1.2)))
for x in (7.3, 7.9):
    fasten(f"nose sensor bracket to block (x {x})", (x, 6.045, 1.95), (0, 1, 0), 0.315, "insert")

# ---- lift bottom: shaft, sprockets, blocks, outboard part ----------------------------------------------------
bought("lift bottom shaft", cyl((4.75, 0.95, 2.9), (4.75, 7.315, 2.9), HEX5), "REV-41-1362 cut 6.4 in")
bought("lift bottom sprocket 15T", wheel(B, SPR_OD, SPR_W / S), "REV-41-1339 15T")
bought("lift chain 2 sprocket 15T", wheel((4.75, 5.75, 2.9), SPR_OD, SPR_W / S), "REV-41-1339 15T")
for nm, y in (("sprocket inboard", 3.5475), ("chain 2 inboard", 5.2975), ("chain 2 outboard", 6.2025),
              ("shaft end", 7.1575)):
    bought(f"collar lift bottom {nm}", collar((4.75, y, 2.9)), "REV-41-1327 collar")
    grub(f"lift bottom {nm}", (4.75, y, 2.9 + COLLAR_D / 2 / S), (4.75, y, 2.9), COLLAR_D / 2 / S)
printed("lift bearing block, inboard (tall, with foot)",
        bx((4.75, 1.45, (BASE_Z + 5.0) / 2), (1.2, 1.1, 5.0 - BASE_Z)) - seat((4.75, 1.2, 2.9), "y", 2.0)
        + bx((4.75, 1.45, (BASE_Z + FOOT_Z) / 2), (2.5, 1.1, FOOT_Z - BASE_Z)))
bought("lift bearing bottom inboard", bearing((4.75, 1.2, 2.9)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
for (x, y) in ((3.9, 1.1), (3.9, 1.8), (5.6, 1.1), (5.6, 1.8)):
    fasten(f"lift tall block to base (x {x}, y {y})", (x, y, FOOT_Z), (0, 0, -1), FOOT_Z, "wood")
printed("lift bearing block, outboard, with standoff to the +Y side plate",
        bx((4.75, 6.68, 2.9), (1.2, 0.64, 0.9)) - seat((4.75, 6.68, 2.9), "y", 1.5)
        + bx((4.375, 7.3, 2.9), (0.45, 0.6, 0.9)))
bought("lift bearing bottom outboard", bearing((4.75, 6.68, 2.9)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
# standoff screws: diagonal (the standoff is 0.45 in wide), inserts in the standoff, from the plate's outer face
for (x, z) in ((4.27, 2.6), (4.50, 3.2)):
    fasten(f"standoff to +Y side plate (x {x}, z {z})", (x, 7.8, z), (0, -1, 0), 0.2, "insert")

# ---- lift top: one sprocket, shaft with three bearings, the inboard block that carries the ramp ---------------
bought("lift top sprocket 15T", wheel(T, SPR_OD, SPR_W / S), "REV-41-1339 15T")
bought("lift top shaft", cyl((T[0], 2.9, T[2]), (T[0], 7.3, T[2]), HEX5), "REV-41-1362 cut 4.4 in")
for nm, y in (("inboard", 3.5475), ("outboard", 4.4525)):
    bought(f"collar lift top {nm}", collar((T[0], y, T[2])), "REV-41-1327 collar")
    grub(f"lift top {nm}", (T[0], y, T[2] + COLLAR_D / 2 / S), (T[0], y, T[2]), COLLAR_D / 2 / S)
TOP_IN_Y = (3.0, 3.35)
RAMP_C = (-4.2841, 2.495, 14.0666)          # transfer ramp, moved 0.1 in toward the magazine so its outer edge is
printed("top inboard block with transfer ramp",   # clear of the flight band (y 3.55 to 4.45)
        bx((T[0] - 0.6, 3.175, 13.65), (1.2, 0.35, 1.2)) - seat((T[0], 3.175, T[2]), "y", 1.5)
        + bx((-2.95, 3.25, 13.55), (0.2, 0.5, 0.6))
        + bx(RAMP_C, (2.4, 2.1, 0.2), (153.43, -135, 0)), up=(45, -26.57, 0))
bought("lift top bearing inboard", bearing((T[0], 3.175, T[2])), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
printed("top outboard block (two bearing seats)",
        bx((T[0] - 0.6, 6.125, 13.65), (1.2, 2.95, 1.2)) - seat((T[0], 4.9, T[2]), "y", 1.5)
        - seat((T[0], 6.9, T[2]), "y", 1.5))
for yy in (4.9, 6.9):
    bought(f"lift top bearing {yy}", bearing((T[0], yy, T[2])), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
# plate screws to the outboard top block: through the plate's slot (tension), into inserts in the block
for x in (T[0] - 0.6 - 0.3, T[0] - 0.6 + 0.3):
    fasten(f"top block to +Y side plate (x {x:.2f})", (x, 7.8, 13.65), (0, -1, 0), 0.2, "insert")
    PLATE_SLOTS.append((((x), 6.7, 13.65), D_VEC, 0.5, 0.14))

# ---- chain strands, chain 2 ---------------------------------------------------------------------------------
Mx = ((B2[0] + T2[0]) / 2, (B2[1] + T2[1]) / 2)
carry_c = (Mx[0] + PITCH_R * NV2[0], Y_LANE, Mx[1] + PITCH_R * NV2[1])
ret_c = (Mx[0] - PITCH_R * NV2[0], Y_LANE, Mx[1] - PITCH_R * NV2[1])
bought("lift carry strand (#25 chain)", bx(carry_c, (LSTR, CHAIN_W / S, 0.2), LIFT_ROT), "REV-41-1365 #25 chain", basis="assumed")
bought("lift return strand (#25 chain)", bx(ret_c, (LSTR, CHAIN_W / S, 0.2), LIFT_ROT), "REV-41-1365 #25 chain", basis="assumed")
bought("chain 2 (intake to lift)", bx((6.521, 5.75, 2.905), (3.175, CHAIN_W / S, 0.25), (0, -153.838, 0)),
       "REV-41-1365 #25 chain", basis="assumed")

# ---- flights: six, each moves on the chain loop (their own group) -----------------------------------------
REST = {"carry 1": ((5.2294, 4.0, 5.003), "carry"), "carry 2": ((3.0451, 4.0, 8.354), "carry"),
        "carry 3": ((0.8609, 4.0, 11.705), "carry"), "return 1": ((1.5403, 4.0, 4.9857), "return"),
        "return 2": ((-0.644, 4.0, 8.3367), "return"), "wrap": ((6.0197, 4.0, 2.011), "wrap")}
S_REST = {}
for tag, (c, kind) in REST.items():
    s = s_bottom_arc(325.0) if tag == "wrap" else s_of_flight(c, kind)
    S_REST[tag] = s
    grp = f"flight {tag}"
    printed(f"lift flight {tag}", flight_solid(s, kind, foot=(kind != "wrap")), moves=grp)
    if kind != "wrap":                       # two M3 through the foot into the chain, nut behind the link
        for dx in (-0.2, 0.2):
            ctr, t, o, h, seg = flight_frame(s, kind)
            p, _, _, _ = loop_at(s)
            head = (p[0] + 0.2 * o[0] + dx * t[0], Y_LANE, p[1] + 0.2 * o[1] + dx * t[1])
            fasten(f"flight {tag} to chain (t {dx:+.1f})", head, (-o[0], 0, -o[1]), 0.4, "nut")

# ---- side plates: +Y outboard (clear of the door's swing, y 7.55); -Y outboard -----------------------------
printed("side plate +Y lower (with base flange)",
        bx((0.8, 7.7, (BASE_Z + 7.0) / 2), (7.6, 0.2, 7.0 - BASE_Z))
        - bx((0.0, 7.7, (BASE_Z + 3.0) / 2), (2.0, 0.4, 3.0 - BASE_Z))
        + bx((3.55, 7.8, (BASE_Z + FOOT_Z) / 2), (2.1, 0.4, FOOT_Z - BASE_Z)))
printed("side plate +Y upper", bx((0.8, 7.7, 10.5), (7.6, 0.2, 7.0)))
printed("side plate joint splice bar", bx((3.15, 7.9, 6.9), (1.7, 0.2, 0.8)))
for (x, z) in ((2.8, 6.8), (3.5, 7.2)):
    fasten(f"splice bar to side plate (x {x}, z {z})", (x, 8.0, z), (0, -1, 0), 0.4, "nut")
for (x, y) in ((3.0, 7.8), (4.2, 7.8)):
    fasten(f"+Y plate foot to base (x {x})", (x, y, FOOT_Z), (0, 0, -1), FOOT_Z, "wood")
printed("side plate -Y upper", bx((0.8, -6.1, 10.5), (7.6, 0.2, 7.0)))
printed("side plate -Y lower (with base flange)",
        bx((0.8, -6.1, (BASE_Z + 7.0) / 2), (7.6, 0.2, 7.0 - BASE_Z))
        - bx((0.0, -6.1, (BASE_Z + 3.0) / 2), (2.0, 0.4, 3.0 - BASE_Z))
        + bx((3.55, -6.2, (BASE_Z + FOOT_Z) / 2), (2.1, 0.4, FOOT_Z - BASE_Z)))
for (x, y) in ((3.0, -6.2), (4.2, -6.2)):
    fasten(f"-Y plate foot to base (x {x})", (x, y, FOOT_Z), (0, 0, -1), FOOT_Z, "wood")

# ---- servo: shelf (U under the ears, bolted to the -Y plate), servo, horn, crank, pin ----------------------------
SERVO_O = (6.9, -3.6, 6.104)
HORN_C = (6.9, -3.6, 6.987)
printed("servo shelf (under the ears, bolted to the -Y plate)",
        bx((4.6, -5.5, 6.21), (2.8, 1.0, 0.42)))
for x in (4.1, 4.45):
    fasten(f"servo shelf to -Y plate (x {x})", (x, -6.2, 6.21), (0, 1, 0), 0.2, "insert")
bought("S1 servo REV-41-3334 (body and ears)",
       bx(SERVO_O, (SERVO_U / S, SERVO_V / S, SERVO_H / S)) + bx((6.9, -3.6, 6.472), (EAR_L / S, SERVO_V / S, EAR_T / S)),
       "REV-41-3334 Smart Robot Servo V2 with ears")
bought("S1 horn REV-41-1820", bx(HORN_C, (HORN_L / S, HORN_W / S, HORN_T / S)), "REV-41-1820 25T double arm")
for x in (5.92, 7.88):
    fasten(f"servo ear to shelf (x {x})", (x, -3.6, 6.53), (0, 0, -1), 0.11, "insert")


def crank(name, pin_y, poses):
    pin = (5.1, pin_y)
    ang = 135 if pin_y > -3.6 else -135
    arm_len = math.dist(pin, (6.9, -3.6))
    mid = ((pin[0] + 6.9) / 2, (pin_y + -3.6) / 2)
    s = bx((mid[0], mid[1], 7.59), (arm_len, 0.3, 0.28), (0, 0, ang))
    s = s + cyl((6.9, -3.6, 7.125), (6.9, -3.6, 7.5), 12.7)
    s = s + cyl((6.27, -3.6, 7.125), (6.27, -3.6, 7.5), 6.0) + bx((6.519, -3.6, 7.3), (0.262, 0.15, 0.3))
    s = s - cyl((5.1, pin_y, 7.3), (5.1, pin_y, 7.8), 5.0)        # bore for the pin (the pin is its own part)
    printed(name, s, poses=poses)


crank("S1 crank arm (closed)", -1.8, [])
crank("S1 crank arm (open)", -5.4, [])
fasten("crank boss to horn (x 6.27)", (6.27, -3.6, 7.5), (0, 0, -1), 0.375, "tap")
for name, y, poses in (("closed", -1.8, []), ("open", -5.4, [])):
    add_part(f"S1 crank pin ({name})", "printed", cyl((5.1, y, 7.12), (5.1, y, 7.73), 5.0),
             material=PRINT_MATERIAL, walls=4, infill=30, poses=poses)

# ---- magazine column (layout inches; t along it from the outlet, n across it) ---------------------------------
def col(t, n, y):
    return (4.148 + t * -0.7071 + n * 0.7071, y, 7.352 + t * 0.7071 + n * 0.7071)


printed("magazine side wall R (1 of 2, notched for the S1 tab)", bx(col(3.65, 0.0, -1.675), (4.88, 0.2, 3.55), (0, -135, 0)))
printed("magazine side wall R (2 of 2)", bx(col(9.1, 0.0, -1.675), (5.98, 0.2, 3.55), (0, -135, 0)))
printed("magazine side wall L (port cut t 9.1-12.1)", bx(col(4.6, 0.0, 1.675), (9.0, 0.2, 3.55), (0, -135, 0)))
printed("magazine rear wall", bx(col(4.6, -1.67, 0.0), (9.0, 3.15, 0.2), (0, -135, 0)))
printed("magazine front wall (1 of 2)", bx(col(3.1, 1.68, 0.0), (5.98, 3.15, 0.2), (0, -135, 0)))
printed("magazine front wall (2 of 2, port-side relief)",
        bx(col(9.1, 1.68, 0.0), (5.98, 3.15, 0.2), (0, -135, 0)) - bx(col(10.7, 1.65, 1.15), (3.4, 1.5, 0.7), (0, -135, 0)))
printed("magazine top cap (port-side relief)",
        bx(col(12.2, 0.0, 0.0), (0.2, 3.15, 3.15), (0, -135, 0)) - bx(col(12.1, 0.0, 1.15), (0.6, 1.5, 3.6), (0, -135, 0)))
printed("magazine bracket (wall R to -Y plate)", bx((0.0, -3.8875, 11.6), (1.0, 4.225, 1.6)))
for z in (11.2, 12.0):
    fasten(f"magazine bracket to -Y plate (z {z})", (0.0, -6.2, z), (0, 1, 0), 0.2, "insert")
printed("S1 blade and side tab",
        bx((4.148, 0.0, 7.352), (0.2, 3.15, 3.55), (0, -135, 0))
        + bx((4.8, -1.85, 7.30), (1.2, 0.7, 0.28)) - bx((4.725, -1.8, 7.30), (0.95, 0.2, 2.0)),
        moves="gate", up=(135, 45, 0))

SWEEP = [f"sweep {k:02d}" for k in range(20)]
POSE_NAMES = ["start", "pickup", "handover_lift_entry", "lift", "lift_min", "lift_max", "handover_top",
              "top_over", "handover_ramp", "handover_port", "full", "full_min", "full_max", "ramp_min", "ramp_max",
              "open", "door_open"]

# ---- door: hinged on two knuckles at its bottom edge; pins; stop -------------------------------------------------
knuckles = [shift(shift(DOOR_C, D_VEC, s_), H_VEC, 0.75) for s_ in (-4.0, 4.0)]
door = bx(DOOR_C, (8.0, 0.2, 1.8), DOOR_ROT)
for k in knuckles:
    door = door + bx((k[0], 5.9, k[2]), (0.5, 0.3, 0.3), DOOR_ROT)
for k in knuckles:
    door = door - cyl(add((k[0], 5.9, k[2]), D_VEC, -PIN_CUT / 2), add((k[0], 5.9, k[2]), D_VEC, PIN_CUT / 2), PIN_D)
add_part("side door (closed)", "printed", door, material=PRINT_MATERIAL, walls=4, infill=30,
         poses=[n for n in POSE_NAMES if n != "door_open"] + SWEEP)
door_open = door.rotate(Axis((knuckles[0][0] * S, 5.9 * S, knuckles[0][2] * S), (D_VEC[0], 0.0, D_VEC[2])), 90)
add_part("side door (open 90 deg)", "printed", door_open, material=PRINT_MATERIAL, walls=4, infill=30, poses=["door_open"])
for i, k in enumerate(knuckles):
    bought(f"hinge pin {i + 1}", cyl(add((k[0], 5.9, k[2]), D_VEC, -PIN_CUT / 2), add((k[0], 5.9, k[2]), D_VEC, PIN_CUT / 2), PIN_D),
           "REV-41-1347 75 mm 5 mm hex, cut to 1.2 in", basis="sourced")
stop_c = shift(DOOR_C, H_VEC, 0.985)
printed("side door stop (open at 90 deg)", bx((stop_c[0], 6.85, stop_c[2]), (8.4, 1.5, 0.25), DOOR_ROT))
for dd in (-2.0, 2.0):
    sc = shift(stop_c, D_VEC, dd)
    fasten(f"door stop to +Y side plate (d {dd:+.0f})", (sc[0], 7.8, sc[2]), (0, -1, 0), 0.2, "insert")

# ---- lift floor rails and inner wall (the chain runs in the slot between them, 1.0 in wide) ----------------------
for side, yy in (("L", 2.85), ("R", 5.15)):
    c = (1.8652, yy, 8.2414)
    for s_ in (-2.725, 2.725):
        printed(f"lift floor rail {side} {'lower' if s_ < 0 else 'upper'}", bx(shift(c, D_VEC, s_), (5.44, 1.3, 0.2), LIFT_ROT))
printed("lift inner wall", bx((1.9763, 2.1, 8.2541), (8.0, 0.2, 1.8), LIFT_ROT))

# ---- the wrap flight pushing POLLEN off the grip, and carry flight 3 on the top wrap: pose transforms -------
def pose_loc(tag, s_target):
    kind = REST[tag][1]
    tgt = flight_plane(s_target, kind)
    rst = flight_plane(S_REST[tag], kind)
    return to_cad_loc(Location(tgt) * Location(rst).inverse())


S_PUSH = s_bottom_arc(ANG_BOTTOM)
S_TOP_OVER = s_top_arc(ANG_TOP_OVER)
POSE_MOVES = {
    "handover_lift_entry": {"flight wrap": pose_loc("wrap", S_PUSH)},
    "top_over": {"flight carry 3": pose_loc("carry 3", S_TOP_OVER)},
}
for k, name in enumerate(SWEEP):
    d = k * LOOP / len(SWEEP)
    POSE_MOVES[name] = {f"flight {tag}": pose_loc(tag, S_REST[tag] + d) for tag in REST}

# ---- balls (layout inches) --------------------------------------------------------------------------------------
COLUMN_NOM = [col(1.505 + 2.8 * k, -0.17, 0.0) for k in range(4)]
ball_part("ball 1 (column, nominal)", ball(COLUMN_NOM[0]), ["start", "full", "door_open"])
for i in (1, 2, 3):
    ball_part(f"ball {i + 1} (column, nominal)", ball(COLUMN_NOM[i]), ["start", "full", "open"])
ball_part("ball on wheel (launch pocket)", ball((6.0, 0.0, 7.17)), ["open"])
ball_part("POLLEN in grip (pickup)", ball((9.4711, 4.0, 1.83)), ["pickup"] + SWEEP)
ball_part("POLLEN on grip top (hand-over 2)", ball((7.6, 4.0, 3.4)), ["handover_lift_entry"])
ball_part("POLLEN on lift (nominal)", ball((2.6167, 4.0, 9.8354)), ["lift"])
ball_part("POLLEN at lift top (hand-over 3)", ball((TOP_BALL_XZ[0], 4.0, TOP_BALL_XZ[1])), ["handover_top"])
ball_part("POLLEN over the lift top (hand-over 3)", ball((OVER_BALL_XZ[0], 4.0, OVER_BALL_XZ[1])), ["top_over"])
RAMP_REST = (-3.3177, 1.8739, 15.033)
RAMP_N = (0.6325, -0.4472, 0.6325)
ball_part("POLLEN on transfer ramp", ball(RAMP_REST), ["handover_ramp"])
ball_part("POLLEN at feed port (free fall)", ball((-3.3546, 0.9, 14.8546)), ["handover_port"])
for tag, dia in (("min", BALL_MIN_D), ("max", BALL_MAX_D)):
    r = dia / 2 / S
    ball_part(f"POLLEN on transfer ramp ({tag})", ball(shift(RAMP_REST, RAMP_N, r - 1.4), dia), [f"ramp_{tag}"])
    ball_part(f"POLLEN on lift ({tag})", ball(shift(shift((2.6167, 4.0, 9.8354), D_VEC, r - 1.4), N_VEC, r - 1.4), dia), [f"lift_{tag}"])
    for k in range(4):
        ball_part(f"ball column {tag} {k + 1}", ball(col(0.1 + r + k * 2 * r + 0.005, -(1.575 - r) + 0.005, 0.0), dia), [f"full_{tag}"])

# ---- field parts that meet the mechanism ------------------------------------------------------------------------
G = (9.4711, 4.0)
field("FLOWER tube (scoring volume)", cyl((G[0], G[1], 3.55), (G[0], G[1], 21.5), 127.0) - cyl((G[0], G[1], 3.5), (G[0], G[1], 21.6), 101.6),
      poses=["pickup"] + SWEEP)
field("FLOWER lower ring (on tiles, hole 2.79 in)", cyl((G[0], G[1], 0.0), (G[0], G[1], 0.4), 127.0)
      - cyl((G[0], G[1], -0.1), (G[0], G[1], 0.5), 70.9), poses=["pickup"] + SWEEP)
field("launcher motor (direct drive)", cyl((6.0, -4.03, 4.0), (6.0, -0.49, 4.0), 43.7))
field("launcher grip wheel", cyl((6.0, -0.49, 4.0), (6.0, 0.49, 4.0), 90.0))
field("flywheel backplate", bx((4.0, 0.0, 4.2), (0.3, 3.0, 2.2)))
field("hood half L", bx((7.5, 0.85, 6.24), (1.6, 1.5, 0.2), (0, -68, 0)))
field("hood half R", bx((7.5, -0.85, 6.24), (1.6, 1.5, 0.2), (0, -68, 0)))
field("release sensor (hood, launcher stage)", bx((8.0, 2.4, 6.6), (1.634, 0.591, 0.661)))
field("deck plate (ends at x 3.0)", bx((-2.625, 0.0, 3.1), (11.25, 8.4, 0.2)))
field("side rail L (ends at x 3.0)", bx((-2.5, 4.55, 2.95), (11.0, 0.59, 0.59)))
field("side rail R (ends at x 3.0)", bx((-2.5, -4.55, 2.95), (11.0, 0.59, 0.59)))
field("drive motor L", cyl((0.0, 3.22, 1.77), (0.0, 7.8, 1.77), 43.7))
field("drive motor R", cyl((0.0, -7.8, 1.77), (0.0, -3.22, 1.77), 43.7))
field("drive grip wheel L", cyl((0.0, 7.81, 1.77), (0.0, 8.79, 1.77), 90.0))
field("drive grip wheel R", cyl((0.0, -8.79, 1.77), (0.0, -7.81, 1.77), 90.0))
field("top sign post", bx((-7.5, 3.5, 9.9), (0.6, 0.6, 13.4)))

# ---- cut the clearance holes through every printed and field part they pass through ----------------------------
for p in PARTS:
    if p["kind"] in ("printed", "field") and not p["name"].startswith("FLOWER"):
        for h in HOLES:
            p["solid"] = p["solid"] - h
        if p["name"].startswith("side plate +Y upper") or p["name"].startswith("side plate +Y lower"):
            for (c, dv, L, W) in PLATE_SLOTS:
                r = Rotation(0, math.degrees(math.atan2(-dv[2], dv[0])), 0)
                p["solid"] = p["solid"] - Location(P(*c)) * r * Box(L * S, 3.0 * S, W * S)

# ---- poses -------------------------------------------------------------------------------------------------------
POSES = {n: {} for n in POSE_NAMES + SWEEP}
for n, mv in POSE_MOVES.items():
    POSES[n] = dict(mv)
POSES["open"] = {"gate": Location((91.44, 0, 0))}

# parts that belong to the bench stand, or that are not in the chain sweep: poses without the sweep
for p in PARTS:
    if p["kind"] in ("printed", "bought", "ball", "field") and "poses" not in p and not p["name"].startswith("bench board"):
        p["poses"] = POSE_NAMES + SWEEP if p["kind"] in ("printed", "bought") else p.get("poses", POSE_NAMES)

# ---- convert every part to the CAD frame ----------------------------------------------------------------------------
for p in PARTS:
    p["solid"] = cad(p["solid"])

# ---- OK pairs: real contacts, press fits and screws through their own holes, each with its reason ------------------
OK = [
    ("intake Core Hex*", "intake motor flange*", "flange clamped to the motor face"),
    ("*screw intake motor*", "intake Core Hex*", "screw tapped into the motor face"),
    ("*screw intake motor*", "intake motor flange*", "screw through the flange"),
    ("intake bearing *", "intake bearing block*", "press-fit bearing"),
    ("intake bearing *", "intake shaft", "bearing bore on the shaft"),
    ("lift*sprocket*", "lift*strand*", "chain wraps the sprocket"),
    ("lift*sprocket*", "chain 2*", "chain wraps the sprocket"),
    ("lift*sprocket*", "lift flight*", "flight rides the sprocket wrap"),
    ("chain 2*", "intake sprocket*", "chain wraps the sprocket"),
    ("*screw flight*", "lift carry strand*", "screw runs into the chain link"),
    ("*screw flight*", "lift return strand*", "screw runs into the chain link"),
    ("*screw flight*", "lift flight*", "screw in the flight's own foot"),
    ("M3 nut for*flight*", "lift carry strand*", "nut behind the chain link"),
    ("M3 nut for*flight*", "lift return strand*", "nut behind the chain link"),
    ("nose colour sensor*", "nose sensor bracket", "sensor clipped into its bracket"),
    ("*screw sensor bracket*", "nose sensor bracket", "screw through the bracket into its insert"),
    ("*screw sensor bracket*", "intake bearing block, outboard*", "screw runs into the insert"),
    ("insert M3*sensor bracket*", "nose sensor bracket", "insert in the bracket"),
    ("insert M3*sensor bracket*", "intake bearing block, outboard*", "insert in the block"),
    ("S1 horn*", "S1 servo*", "horn on the servo spline"),
    ("S1 crank arm*", "S1 horn*", "crank hub on the horn"),
    ("*screw crank boss*", "S1 horn*", "screw tapped into the horn's 3.2 mm hole"),
    ("*screw crank boss*", "S1 crank arm*", "screw through the crank boss"),
    ("S1 crank pin*", "S1 crank arm*", "pin pressed into the arm bore"),
    ("S1 crank pin*", "S1 blade*", "pin rides in the tab's slot, 0.04 mm clearance"),
    ("*screw servo ear*", "S1 servo*", "screw through the ear"),
    ("insert M3*servo ear*", "servo shelf*", "insert in the shelf"),
    ("*screw servo ear*", "servo shelf*", "screw into the shelf insert"),
    ("hinge pin *", "side door (closed)", "pin pressed into the knuckle bore"),
    ("hinge pin *", "side door (open 90 deg)", "pin pressed into the knuckle bore, same axis"),
    ("insert M3*door stop*", "side door stop*", "insert in the stop"),
    ("*screw door stop*", "side plate +Y*", "screw through the plate into the stop's insert"),
    ("*screw door stop*", "side door stop*", "screw runs into the insert"),
    ("insert M3*magazine bracket*", "magazine bracket*", "insert in the bracket"),
    ("*screw magazine bracket*", "side plate -Y*", "screw through the -Y plate into the bracket"),
    ("*screw magazine bracket*", "magazine bracket*", "screw runs into the insert"),
    ("*screw servo shelf*", "side plate -Y*", "screw through the -Y plate into the shelf"),
    ("*screw servo shelf*", "servo shelf*", "screw runs into the insert"),
    ("insert M3*servo shelf*", "servo shelf*", "insert in the shelf"),
    ("*screw standoff*", "side plate +Y*", "screw through the plate into the standoff insert"),
    ("*screw standoff*", "lift bearing block, outboard*", "screw through the standoff into its insert"),
    ("insert M3*standoff*", "lift bearing block, outboard*", "insert in the standoff"),
    ("*screw top block*", "side plate +Y*", "screw through the slot in the plate"),
    ("*screw top block*", "top outboard block*", "screw runs into the insert"),
    ("insert M3*top block*", "top outboard block*", "insert in the block"),
    ("*screw bridge*", "bridge*", "screw through the bridge into the block insert"),
    ("insert M3*bridge*", "top inboard block*", "insert in the block"),
    ("insert M3*bridge*", "top outboard block*", "insert in the block"),
    ("*screw splice*", "side plate +Y*", "screw through the splice bar and plate"),
    ("*screw splice*", "side plate joint*", "screw through the splice bar"),
    ("M3 nut for*splice*", "side plate +Y*", "nut against the plate"),
    ("M3 nut for*standoff*", "side plate +Y*", "nut against the plate"),
    ("*screw*", "bench board*", "screw into the board"),
    ("*screw*", "base plate*", "screw through the base"),
    ("*screw*", "bench post*", "screw through the bench post"),
    ("*screw*", "intake bearing block, inboard (with foot)", "screw through the foot"),
    ("*screw*", "intake bearing block, outboard (with slotted foot)", "screw through the slotted foot"),
    ("*screw*", "intake motor flange*", "screw through the flange foot"),
    ("*screw*", "lift bearing block, inboard (tall, with foot)", "screw through the foot"),
    ("*screw*", "side plate*", "screw through the plate"),
    ("*screw*", "intake bearing block*", "screw through the block"),
    ("collar*", "*", "collar on the shaft"),
    ("M3 x 6 grub*", "collar*", "grub screw into the collar"),
    ("M3 x 6 grub*", "*shaft*", "grub screw into the shaft"),
    ("*bearing*", "*block*", "press-fit bearing (0.1 mm interference)"),
    ("*bearing*", "*shaft*", "bearing bore on the shaft"),
    ("lift top bearing *", "lift top shaft", "bearing bore on the shaft"),
    ("lift top bearing *", "top outboard block*", "press-fit bearing"),
    ("lift bearing *", "lift*block*", "press-fit bearing"),
    ("lift bearing *", "lift top shaft", "bearing bore on the shaft"),
    ("insert M3*", "*", "insert pressed in its hole"),
    ("M3 screw*", "M3 nut*", "screw through its nut"),
]
