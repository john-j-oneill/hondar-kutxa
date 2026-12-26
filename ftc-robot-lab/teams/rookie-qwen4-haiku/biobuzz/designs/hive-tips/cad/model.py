"""hive-tips: the intake and lift, from a POLLEN ball leaving the FLOWER opening to the magazine's S1 gate,
with the frame that holds it on a bench board and the fasteners that join it.

Built in the layout frame (x forward, y left, z up; inches written as S * value) and turned into CAD
(X right, Y forward, Z up, mm) by one rotation of +90 deg about Z at the end (`cad()`).
Launcher, drive, deck and electronics come in as field parts where they meet it.
"""
import math

from build123d import Axis, Box, Location, Plane, Rotation, Solid, Sphere, Vector

S = 25.4  # mm per inch

# ---- dimensions (mm) and where each comes from -----------------------------------------------------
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
PIN_D = HEX5            # sourced: REV-41-1347 5 mm hex hinge pin
PIN_CUT = 1.2           # cut from the 75 mm REV-41-1347 pin
COLLAR_D = 13.0         # sourced: REV-41-1327 shaft collar OD
COLLAR_L = 8.0          # sourced: REV-41-1327 length
CHAIN_W = 6.35          # assumed: #25 chain width, NOT in the files; to measure on the kit chain
M3_D = 3.0              # sourced: M3 screw shank (FIT0224 kit)
M3_HOLE = 3.6           # computed: clearance hole for M3 (3.0 mm shank plus margin)
M3_HEAD_D = 5.5         # sourced: M3 truss head (FIT0224 kit)
M3_HEAD_H = 2.0         # sourced: M3 truss head height
M3_NUT_D = 6.4          # computed: M3 nut across corners
M3_NUT_H = 2.4          # sourced: M3 nut thickness
INS_D = 4.6             # sourced: M3 heat-set insert OD (typical); length 5.7 mm
INS_L = 5.7
SERVO_U, SERVO_V, SERVO_H = 40.05, 20.15, 37.9   # sourced: REV-41-3334 body (case)
EAR_L = 54.0            # sourced: REV-41-3334 ears, tip to tip
EAR_T = 2.8             # sourced: REV-41-3334 ear thickness
HORN_L, HORN_W, HORN_T = 40.0, 13.0, 7.0          # sourced: REV-41-1820 double arm, 25T spline
PRINT_MATERIAL = "PETG"

# ---- helpers ------------------------------------------------------------------------------------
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


LIFT_ROT = (0, -123.09743776395024, 0)   # lift plane: local x along the chain, local z along h (= -normal)
D_VEC = (-0.5456, 0.0, 0.8379)           # chain direction up the lift, (x, z)
N_VEC = (0.8379, 0.0, 0.5457)            # normal to the chain plane, toward the carrying side
H_VEC = (-0.8380, 0.0, -0.5457)          # door height direction, (x, z)
DOOR_C = (1.9763, 5.9, 8.2541)           # side door centre
DOOR_ROT = LIFT_ROT
B = (4.75, 4.0, 2.9)                     # lift bottom sprocket centre
T = (-2.2565, 4.0, 13.649)               # lift top sprocket centre
PLATE_Y = 7.7                            # +Y side plate: y 7.6 to 7.8
TOP_BALL_R = 2.73                        # POLLEN centre radius on the top wrap, in

PARTS = []
HOLES = []   # clearance holes in layout frame, cut from printed parts and the board they pass through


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


def seat(c, axis="y"):
    """Bearing seat cut in a printed block: exactly the bearing OD, so the bearing presses in (touching)."""
    return cyl_c(c, BRG_OD, 1.0, axis)


def collar(c, axis="y"):
    """REV-41-1327 shaft collar, bored to the 5 mm shaft (touching)."""
    return cyl_c(c, COLLAR_D, COLLAR_L / S, axis) - cyl_c(c, HEX5, 1.0, axis)


def wheel(c, d_mm, w_in, axis="y"):
    """Wheel or sprocket with its 5 mm hex bore (touching the shaft)."""
    return cyl_c(c, d_mm, w_in, axis) - cyl_c(c, HEX5, 1.0, axis)


def cad(s):
    """Layout frame -> CAD frame: X right, Y forward."""
    return Location((0, 0, 0), (0, 0, 90)) * s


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


def screw(name, p0, p1, nut=False, insert=False):
    """M3 screw, head beyond p0, shank to p1. nut: a nut beyond p1. insert: a heat-set insert (named 'insert ...')
    in the plastic at p1, the last 5.7 mm of the screw's path; the screw runs into it.
    Clearance holes run the same line through the printed parts."""
    u = unit(add(p0, p1, -1.0))          # from p1 out past p0: head side
    v = unit(add(p1, p0, -1.0))          # from p0 toward p1
    shank_end = add(p1, v, 0.05)
    head = cyl(p0, add(p0, u, M3_HEAD_H / S), M3_HEAD_D)
    bought(name, cyl(p0, shank_end, M3_D) + head, "M3 screw (FIT0224 kit)", basis="sourced")
    HOLES.append(cyl(add(p0, u, -0.02), shank_end, M3_HOLE))
    if nut:
        n1 = add(shank_end, v, M3_NUT_H / S)
        bought(f"M3 nut for {name}", cyl(shank_end, n1, M3_NUT_D), "M3 nut (FIT0224 kit)", basis="sourced")
    if insert:
        i0 = add(p1, v, -INS_L / S)
        ins = cyl(i0, p1, INS_D) - cyl(i0, add(p1, v, 0.05), M3_D)
        bought(f"insert M3 for {name}", ins, "M3 heat-set insert", basis="assumed")


def slot_y(c, dirv, length_in, width_in=0.14, height_in=3.0):
    """Slot through printed parts, long along dirv (x-z), through them in y (the screw's direction)."""
    r = Rotation(0, math.degrees(math.atan2(-dirv[2], dirv[0])), 0)
    HOLES.append(Location(P(*c)) * r * Box(length_in * S, height_in * S, width_in * S))


def slot_z(c, length_in_x, width_in=0.14, height_in=3.0):
    """Slot through printed parts, long along x, through them in z (vertical screws)."""
    HOLES.append(Location(P(*c)) * Box(length_in_x * S, width_in * S, height_in * S))


def radial_flight(theta_deg, centre=None):
    """Wrap flight, radial on a sprocket (default B): centre at radius 1.55 in, 1.9 in long (reach 0.6 to 2.5 in)."""
    o = centre or B
    r = 1.55
    c = (o[0] + r * math.cos(math.radians(theta_deg)), 4.0, o[2] + r * math.sin(math.radians(theta_deg)))
    return bx(c, (1.9, 0.9, 0.15), (0, -theta_deg, 0)), c


def seg_dist(p, cen, a, r0=0.6, r1=2.5):
    best = 9.0
    for i in range(201):
        r = r0 + (r1 - r0) * i / 200
        q = (cen[0] + r * math.cos(math.radians(a)), cen[1] + r * math.sin(math.radians(a)))
        best = min(best, math.dist((p[0], p[-1]), q))
    return best


def solve_angle(ball_xz, cen, lo, hi, want=1.478):
    """Flight angle in [lo, hi] whose segment is `want` in from the POLLEN centre (ball resting on the flight)."""
    best = None
    for k in range(int(lo * 20), int(hi * 20) + 1):
        a = k / 20.0
        d = abs(seg_dist(ball_xz, cen, a) - want)
        if best is None or d < best[1]:
            best = (a, d)
    return best[0]


# ---- the POLLEN positions in the hand-overs (x, z in layout inches; y = 4.0) -----------------------------
ROLL_BALL_XZ = (7.6, 3.4)                                  # on the grip wheel top
ANG_BOTTOM = solve_angle(ROLL_BALL_XZ, (B[0], B[2]), -40, -5)   # bottom wrap flight pushing it
TOP_BALL_XZ = (T[0] + TOP_BALL_R * math.cos(math.radians(-9.8)), T[2] + TOP_BALL_R * math.sin(math.radians(-9.8)))
ANG_TOP_HAND = solve_angle(TOP_BALL_XZ, (T[0], T[2]), -60, -20)   # top wrap flight behind the POLLEN
OVER_BALL_ANG = 95.0          # POLLEN on the top wrap, 2.1 in from the sprocket centre
OVER_BALL_R = 2.1             # sprocket OD radius 0.66 in plus the POLLEN radius 1.4 in, touching
OVER_BALL_XZ = (T[0] + OVER_BALL_R * math.cos(math.radians(OVER_BALL_ANG)),
                T[2] + OVER_BALL_R * math.sin(math.radians(OVER_BALL_ANG)))
ANG_TOP_OVER = solve_angle(OVER_BALL_XZ, (T[0], T[2]), 35, 90)  # carry flight 3 on the wrap, behind the POLLEN

POSE_NAMES = ["start", "pickup", "handover_lift_entry", "lift", "lift_min", "lift_max", "handover_top",
              "top_over", "handover_ramp", "handover_port", "full", "full_min", "full_max", "ramp_min", "ramp_max",
              "open", "door_open"]

# ---- bench board (stand-in for the bench) and the base that bolts to it -----------------------------------
field("bench board (stand-in, 3/4 in plywood)", bx((3.25, 0.5, -0.375), (18.5, 19.0, 0.75)))
printed("base plate A (bolts to board)", bx((6.5, -2.9, 0.125), (5.8, 6.6, 0.25)))
printed("base plate B (bolts to board)", bx((6.5, 4.1, 0.125), (5.8, 7.4, 0.25))
        - cyl((9.4711, 4.0, -0.5), (9.4711, 4.0, 1.0), 2.55 * 2 * S))   # relief: the FLOWER lower ring sits here
for (x, y) in ((4.0, -4.0), (9.0, -4.0), (4.0, 4.0), (5.0, 6.8)):
    screw(f"M3 x 25 screw base to board ({x:.0f},{y:.0f})", (x, y, 1.0), (x, y, -0.6))

# ---- intake: motor, cradle, shaft, grip wheel, sprocket and collars -----------------------------------------
bought("intake Core Hex motor (REV-41-1300)", bx((7.6, -3.57, 1.5), (1.44, 3.94, 1.36)), "REV-41-1300 Core Hex")
printed("intake motor cradle (on base)", bx((7.6, -3.57, 0.535), (1.44, 3.94, 0.57)))
for y in (-4.6, -2.6):
    screw(f"M3 x 25 screw cradle to motor (y {y})", (7.0, y, -0.8), (7.0, y, 1.6))
bought("intake shaft", cyl((7.6, -1.6, 1.5), (7.6, 6.2, 1.5), HEX5), "REV-41-1362 cut 7.8 in")
bought("intake grip wheel", wheel((7.6, 4.0, 1.5), GRIP_D, GRIP_W / S), "REV-41-2150 1 in grip wheel")
bought("intake sprocket 15T", wheel((7.6, 5.75, 1.5), SPR_OD, SPR_W / S), "REV-41-1339 15T")
for nm, y in (("grip inboard", 3.5475), ("grip outboard", 4.4525), ("sprocket inboard", 5.2975), ("sprocket outboard", 6.2025)):
    bought(f"collar intake {nm}", collar((7.6, y, 1.5)), "REV-41-1327 collar")
printed("intake bearing block (inboard, on motor face)",
        bx((7.6, -0.2, 1.175), (1.2, 2.8, 1.85)) - seat((7.6, 0.9, 1.5)))
bought("intake bearing (inboard)", bearing((7.6, 0.9, 1.5)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
for dx in (-0.315, 0.315):
    screw(f"M3 x 8 screw intake block to motor face (x {dx:+.3f})", (7.6 + dx, 1.2, 1.5), (7.6 + dx, -3.0, 1.5))
printed("intake bearing block (outboard, slotted to base)",
        bx((7.6, 6.68, 1.225), (1.2, 0.64, 1.95)) - seat((7.6, 6.68, 1.5)))
bought("intake bearing (outboard)", bearing((7.6, 6.68, 1.5)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
for x in (7.25, 7.95):
    slot_z((x, 6.8, -0.25), 0.7, height_in=1.1)   # chain 2 tension: slot in base and board, the screw slides in it
    screw(f"M3 x 25 screw intake outboard block to base (x {x})", (x, 6.8, 2.3), (x, 6.8, -0.6))

# ---- lift: sprockets, shafts, blocks, bearings and collars ------------------------------------------------
bought("lift bottom sprocket 15T", wheel(B, SPR_OD, SPR_W / S), "REV-41-1339 15T")
bought("lift chain 2 sprocket 15T", wheel((4.75, 5.75, 2.9), SPR_OD, SPR_W / S), "REV-41-1339 15T")
bought("lift top sprocket 15T", wheel(T, SPR_OD, SPR_W / S), "REV-41-1339 15T")
bought("lift bottom shaft", cyl((4.75, 0.95, 2.9), (4.75, 6.36, 2.9), HEX5), "REV-41-1362 cut 5.4 in")
bought("lift top shaft", cyl((T[0], 3.39, T[2]), (T[0], 7.3, T[2]), HEX5), "REV-41-1362 cut 3.9 in")
for nm, y in (("bottom inboard", 3.5475), ("bottom chain 2 inboard", 5.2975), ("bottom chain 2 outboard", 6.2025)):
    bought(f"collar lift {nm}", collar((4.75, y, 2.9)), "REV-41-1327 collar")
for nm, y in (("top inboard", 3.5475), ("top outboard", 4.4525)):
    bought(f"collar lift {nm}", collar((T[0], y, T[2])), "REV-41-1327 collar")
printed("lift bearing block (inboard, tall, to base)",
        bx((4.75, 1.45, 2.625), (1.2, 1.1, 4.75)) - seat((4.75, 1.2, 2.9)))
bought("lift bearing bottom inboard", bearing((4.75, 1.2, 2.9)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
for x in (4.4, 5.1):
    screw(f"M3 x 25 screw lift block to base (x {x})", (x, 1.6, 5.1), (x, 1.6, -0.6))
printed("lift bearing block (outboard) and standoff to side plate",
        bx((4.75, 6.68, 2.9), (1.2, 0.64, 0.9)) - seat((4.75, 6.68, 2.9)) + bx((4.375, 7.3, 2.9), (0.45, 0.6, 0.9)))
bought("lift bearing bottom outboard", bearing((4.75, 6.68, 2.9)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
for z in (2.6, 3.2):
    screw(f"M3 x 12 screw standoff to side plate (z {z})", (4.3, 6.2, z), (4.3, 7.9, z), nut=True)
# top shaft: both bearings outboard in one block, slotted to the side plate so the chain can be tensioned
# top shaft: two bearings 2.0 in apart (y 4.9 and 6.9), one block to the side plate; the sprocket (y 4.0) overhangs
# only 0.35 in past the inner bearing
printed("lift top bearing block (two seats, 2.0 in apart, slotted to side plate)",
        bx((T[0], 6.125, T[2]), (1.2, 2.95, 1.2)) - seat((T[0], 4.9, T[2])) - seat((T[0], 6.9, T[2])))
for yy in (4.9, 6.9):
    bought(f"lift top bearing {yy}", bearing((T[0], yy, T[2])), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
for dx in (-0.5, 0.5):
    c = (T[0] + dx, 6.1, T[2])
    slot_y(c, D_VEC, 0.5)
    screw(f"M3 x 12 screw top block to side plate (x {c[0]:.2f})", (c[0], 8.0, c[2]), (c[0], 4.65, c[2]), nut=True)

# ---- lift: chain strands, chain 2 and the flights ---------------------------------------------------------
bought("lift carry strand (#25 chain)", bx((1.6793, 4.0, 8.5266), (11.8809, CHAIN_W / S, 0.2), LIFT_ROT),
       "REV-41-1365 #25 chain", basis="assumed")
bought("lift return strand (#25 chain)", bx((0.7578, 4.0, 7.9259), (11.8809, CHAIN_W / S, 0.2), LIFT_ROT),
       "REV-41-1365 #25 chain", basis="assumed")
bought("chain 2 (intake to lift)", bx((6.521, 5.75, 2.905), (3.175, CHAIN_W / S, 0.25), (0, -153.838, 0)),
       "REV-41-1365 #25 chain", basis="assumed")
FLIGHTS = [("carry 1", (5.2294, 4.0, 5.003), (0.15, 0.9, 1.9)), ("carry 2", (3.0451, 4.0, 8.354), (0.15, 0.9, 1.9)),
           ("carry 3", (0.8609, 4.0, 11.705), (0.15, 0.9, 1.9)), ("return 1", (1.5403, 4.0, 4.9857), (0.15, 0.9, 1.5)),
           ("return 2", (-0.644, 4.0, 8.3367), (0.15, 0.9, 1.5))]
FLIGHTS = [(t, (c[0] + 0.1 * N_VEC[0], c[1], c[2] + 0.1 * N_VEC[2]) if t.startswith("return") else c, sz)
           for t, c, sz in FLIGHTS]
for tag, c, sz in FLIGHTS:
    kw = {"poses": [p for p in POSE_NAMES if p != "top_over"]} if tag == "carry 3" else {}
    printed(f"lift flight {tag}", bx(c, sz, LIFT_ROT), **kw)
    for dy in (-0.15, 0.15):    # two M3 screws along the chain normal, through the flight into the chain
        p_hi = (c[0] + N_VEC[0] * (1.2 if tag.startswith("return") else 1.0), c[1] + dy, c[2] + N_VEC[2] * (1.2 if tag.startswith("return") else 1.0))
        p_lo = (c[0] - N_VEC[0] * 1.4, c[1] + dy, c[2] - N_VEC[2] * 1.4)
        screw(f"M3 x 10 screw flight {tag} (y {dy:+.1f})", p_hi, p_lo, nut=True)
# bottom wrap flight: at rest it sits at -35 deg on the sprocket; for hand-over 2 it is at the solved angle
s_rest, _ = radial_flight(-35.0)
printed("lift flight wrap (rest)", s_rest, poses=[p for p in POSE_NAMES if p != "handover_lift_entry"])
s_push, _ = radial_flight(ANG_BOTTOM)
printed("lift flight wrap (pushing POLLEN off the grip)", s_push, poses=["handover_lift_entry"])
# hand-over 3: carry flight 3 is the flight that goes over the top sprocket with the POLLEN ahead of it.
# In the 'top_over' pose it is on the wrap (radial on sprocket T), pushing the POLLEN that rides the wrap.
s_c3_wrap, _ = radial_flight(ANG_TOP_OVER, T)
printed("lift flight carry 3 (on the top wrap, pushing POLLEN over)", s_c3_wrap, poses=["top_over"])

# ---- +Y side plate: outboard frame member, clear of the door's swing (y 7.55) -------------------------------
printed("side plate +Y lower (with base flange)",
        bx((0.8, PLATE_Y, 3.625), (7.6, 0.2, 6.75)) - bx((0.0, PLATE_Y, 1.6), (2.0, 0.4, 2.7))
        + bx((3.55, 7.8, 0.375), (2.1, 0.4, 0.25)))
printed("side plate +Y upper", bx((0.8, PLATE_Y, 10.5), (7.6, 0.2, 7.0)))
printed("side plate joint splice bar", bx((3.15, 7.9, 7.0), (1.7, 0.2, 0.8)))
for x in (2.8, 3.5):
    screw(f"M3 x 12 screw side plate joint splice (x {x})", (x, 8.1, 7.0), (x, 7.4, 7.0), nut=True)
for x in (3.0, 4.2):   # outboard of the plate, through the flange into the board
    screw(f"M3 x 25 screw side plate flange to board (x {x})", (x, 7.95, 0.58), (x, 7.95, -0.6))

# ---- door: hinged on two knuckles at its bottom edge, pins along the chain direction --------------------------
knuckles = [shift(shift(DOOR_C, D_VEC, s_), H_VEC, 0.75) for s_ in (-4.0, 4.0)]
door = bx(DOOR_C, (8.0, 0.2, 1.8), DOOR_ROT)
for k in knuckles:
    door = door + bx((k[0], 5.9, k[2]), (0.5, 0.3, 0.3), DOOR_ROT)
for k in knuckles:
    door = door - cyl(add((k[0], 5.9, k[2]), D_VEC, -PIN_CUT / 2), add((k[0], 5.9, k[2]), D_VEC, PIN_CUT / 2), PIN_D)
printed("side door (closed)", door, poses=[p for p in POSE_NAMES if p != "door_open"])
door_open = door.rotate(Axis((knuckles[0][0] * S, 5.9 * S, knuckles[0][2] * S), (D_VEC[0], 0.0, D_VEC[2])), 90)
printed("side door (open 90 deg)", door_open, poses=["door_open"])
for i, k in enumerate(knuckles):
    bought(f"hinge pin {i + 1}", cyl(add((k[0], 5.9, k[2]), D_VEC, -PIN_CUT / 2),
                                     add((k[0], 5.9, k[2]), D_VEC, PIN_CUT / 2), PIN_D),
           "REV-41-1347 75 mm 5 mm hex, cut to 1.2 in", basis="sourced")
# stop: the open door's hinge face (h 0.75) meets this block at 90 deg; it sits just beyond the door's far face
stop_c = shift(DOOR_C, H_VEC, 0.985)
stop = bx((stop_c[0], 6.85, stop_c[2]), (8.4, 1.5, 0.25), DOOR_ROT)
printed("side door stop (open at 90 deg)", stop, poses=["door_open"])
for dd in (-2.0, 2.0):   # two screws through the side plate into an insert in the stop
    sc = shift(stop_c, D_VEC, dd)
    screw(f"M3 x 10 screw door stop to side plate (d {dd:+.0f})", (sc[0], 8.0, sc[2]), (sc[0], 7.25, sc[2]), insert=True)

# -Y side plate: carries the magazine on a bracket to wall R; clear of the drive motor (notched)
printed("side plate -Y lower (magazine bracket, with base flange)",
        bx((0.8, -6.1, 3.625), (7.6, 0.2, 6.75)) - bx((0.0, -6.1, 1.6), (2.0, 0.4, 2.7))
        + bx((3.55, -6.2, 0.375), (2.1, 0.4, 0.25)))
printed("magazine bracket (wall R to side plate -Y)", bx((0.0, -3.8875, 11.6), (1.0, 4.225, 1.6)))
for z in (11.2, 12.0):   # two screws from outboard through the -Y plate into an insert in the bracket
    screw(f"M3 x 12 screw magazine bracket to side plate -Y (z {z})", (0.0, -6.5, z), (0.0, -4.8, z), insert=True)
for x in (3.0, 4.2):
    screw(f"M3 x 25 screw side plate -Y flange to board (x {x})", (x, -6.6, 0.58), (x, -6.6, -0.6))

# ramp bracket: from the ramp's high corner to the top shaft's inboard collar (touching both)
printed("ramp bracket (ramp to top shaft collar)", bx((-2.775, 3.52, 13.6), (0.5, 0.2, 0.3)))

# rail R reaches the top block through a short bridge
printed("lift floor rail bridge to top block", bx((-1.38, 5.9, 13.0), (0.56, 0.2, 0.8)))
for side, yy in (("L", 2.95), ("R", 5.05)):
    c = (1.8652, yy, 8.2414)
    for s_ in (-2.725, 2.725):
        printed(f"lift floor rail {side} {'lower' if s_ < 0 else 'upper'}", bx(shift(c, D_VEC, s_), (5.44, 1.5, 0.2), LIFT_ROT))
printed("lift inner wall", bx((1.9763, 2.1, 8.2541), (8.0, 0.2, 1.8), LIFT_ROT))

# ---- transfer ramp and magazine column --------------------------------------------------------------------
printed("transfer ramp", bx((-4.2841, 2.5947, 14.0666), (2.4, 2.1, 0.2), (153.43, -135, 0)), up=(45, -26.57, 0))


def col(t, n, y):
    """Magazine point: t along the column from the outlet, n across it, y across the width (layout inches)."""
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
for (t, n) in ((2.5, -1.67), (6.5, -1.67), (3.1, 1.68), (9.1, 1.68)):
    px, _, pz = col(t, n, 0.0)
    screw(f"M3 x 12 screw magazine wall joint (t {t}, n {n})", (px, -2.2, pz), (px, 1.8, pz), nut=True)

# blade plate + side tab with a slot for the crank pin
blade = bx((4.148, 0.0, 7.352), (0.2, 3.15, 3.55), (0, -135, 0))
tab = bx((3.8, -1.85, 7.30), (1.2, 0.7, 0.28))
printed("S1 blade and side tab", blade + tab - bx((3.725, -1.8, 7.30), (0.95, 0.2, 2.0)), moves="gate", up=(135, 45, 0))

# servo, horn and crank: the pin rides the tab's slot; crank 2.55 in from the horn centre
SERVO_O = (5.9, -3.6, 6.104)
HORN_C = (5.9, -3.6, 6.987)
bought("S1 servo REV-41-3334 (body and ears)",
       bx(SERVO_O, (SERVO_U / S, SERVO_V / S, SERVO_H / S)) + bx((5.9, -3.6, 6.472), (EAR_L / S, SERVO_V / S, EAR_T / S)),
       "REV-41-3334 Smart Robot Servo V2 with ears")
bought("S1 horn REV-41-1820", bx(HORN_C, (HORN_L / S, HORN_W / S, HORN_T / S)), "REV-41-1820 25T double arm")
printed("servo post (ear mount, on base)", bx((4.8, -3.6, 3.325), (0.6, 0.8, 6.15)))
screw("M3 x 25 screw servo ear to post", (4.92, -3.6, 6.7), (4.92, -3.6, 5.85), insert=True)


def crank(name, pin_y, poses):
    pin = (4.1, pin_y)
    ang = 135 if pin_y > -3.6 else -135
    arm_len = math.dist(pin, (5.9, -3.6))
    mid = ((pin[0] + 5.9) / 2, (pin_y + -3.6) / 2)
    s = bx((mid[0], mid[1], 7.59), (arm_len, 0.3, 0.28), (0, 0, ang))
    s = s + cyl((5.9, -3.6, 7.125), (5.9, -3.6, 7.5), 12.7)
    s = s + cyl((5.27, -3.6, 7.125), (5.27, -3.6, 7.5), 6.0)
    s = s + bx((5.585, -3.6, 7.3), (0.7, 0.15, 0.3))   # bridge: hub to the horn-screw boss
    s = s + cyl((pin[0], pin[1], 7.12), (pin[0], pin[1], 7.48), 5.0)
    printed(name, s, poses=poses, up=(45, 45, 0))


crank("S1 crank arm (closed)", -1.8, [p for p in POSE_NAMES if p not in ("open",)])
crank("S1 crank arm (open)", -5.4, ["open"])
screw("M3 x 10 screw crank to horn", (5.27, -3.6, 7.6), (5.27, -3.6, 6.9))

# nose colour sensor (counts POLLEN in) on its bracket, bolted to the outboard intake block
bought("nose colour sensor REV-31-1557", bx((8.0, 6.25, 2.6), (1.634, 0.661, 0.591)), "REV-31-1557 Color Sensor V3")
printed("nose sensor bracket", bx((8.0, 6.21, 2.3), (1.9, 0.30, 1.0)))
for x in (7.5, 8.5):   # two screws from the outboard side, through the block, into an insert in the bracket
    screw(f"M3 x 8 screw sensor bracket to block (x {x})", (x, 7.1, 2.0), (x, 6.2, 2.0), insert=True)



# ---- balls (layout inches) --------------------------------------------------------------------------------
COLUMN_NOM = [col(1.505 + 2.8 * k, -0.17, 0.0) for k in range(4)]
for i, c in enumerate(COLUMN_NOM, 1):
    ball_part(f"ball {i} (column, nominal)", ball(c), ["start", "full", "open"] if i > 1 else ["start", "full", "door_open"])
ball_part("ball on wheel (launch pocket)", ball((6.0, 0.0, 7.17)), ["open"])
ball_part("POLLEN in grip (pickup)", ball((9.4711, 4.0, 1.83)), ["pickup"])
ball_part("POLLEN on grip top (hand-over 2)", ball((7.6, 4.0, 3.4)), ["handover_lift_entry"])
ball_part("POLLEN on lift (nominal)", ball((2.6167, 4.0, 9.8354)), ["lift"])
ball_part("POLLEN at lift top (hand-over 3)", ball((TOP_BALL_XZ[0], 4.0, TOP_BALL_XZ[1])), ["handover_top"])
ball_part("POLLEN over the lift top (hand-over 3)", ball((OVER_BALL_XZ[0], 4.0, OVER_BALL_XZ[1]), BALL_D), ["top_over"])
RAMP_REST = (-3.3177, 1.9739, 15.033)
RAMP_N = (0.6325, -0.4472, 0.6325)
ball_part("POLLEN on transfer ramp", ball(RAMP_REST), ["handover_ramp"])
ball_part("POLLEN at feed port (free fall)", ball((-3.3546, 0.9, 14.8546)), ["handover_port"])
for tag, dia in (("min", BALL_MIN_D), ("max", BALL_MAX_D)):
    r = dia / 2 / S
    ball_part(f"POLLEN on transfer ramp ({tag})", ball(shift(RAMP_REST, RAMP_N, r - 1.4), dia), [f"ramp_{tag}"])
    ball_part(f"POLLEN on lift ({tag})", ball(shift(shift((2.6167, 4.0, 9.8354), D_VEC, r - 1.4), N_VEC, r - 1.4), dia),
              [f"lift_{tag}"])
    for k in range(4):
        ball_part(f"ball column {tag} {k + 1}", ball(col(0.1 + r + k * 2 * r + 0.005, -(1.575 - r) + 0.005, 0.0), dia),
                  [f"full_{tag}"])

# ---- field parts that meet the mechanism ------------------------------------------------------------------
G = (9.4711, 4.0)
field("FLOWER tube (scoring volume, pickup pose)",
      cyl((G[0], G[1], 3.55), (G[0], G[1], 21.5), 127.0) - cyl((G[0], G[1], 3.5), (G[0], G[1], 21.6), 101.6),
      poses=["pickup"])
field("FLOWER lower ring (on tiles, hole 2.79 in)",
      cyl((G[0], G[1], 0.0), (G[0], G[1], 0.4), 127.0) - cyl((G[0], G[1], -0.1), (G[0], G[1], 0.5), 70.9),
      poses=["pickup"])
field("launcher motor (direct drive)", cyl((6.0, -4.03, 4.0), (6.0, -0.49, 4.0), 43.7))
field("launcher grip wheel", cyl((6.0, -0.49, 4.0), (6.0, 0.49, 4.0), 90.0))
field("flywheel backplate", bx((4.0, 0.0, 4.2), (0.3, 3.0, 2.2)))
field("hood half L", bx((7.5, 0.85, 6.24), (1.6, 1.5, 0.2), (0, -68, 0)))
field("hood half R", bx((7.5, -0.85, 6.24), (1.6, 1.5, 0.2), (0, -68, 0)))
field("release sensor (hood, launcher stage)", bx((8.0, 2.4, 6.6), (1.634, 0.591, 0.661)))
field("deck plate", bx((-2.375, 0.0, 3.1), (11.75, 8.4, 0.2)))
field("side rail L", bx((-2.0, 4.55, 2.95), (12.0, 0.59, 0.59)))
field("side rail R", bx((-2.0, -4.55, 2.95), (12.0, 0.59, 0.59)))
field("drive motor L", cyl((0.0, 3.22, 1.77), (0.0, 7.8, 1.77), 43.7))
field("drive motor R", cyl((0.0, -7.8, 1.77), (0.0, -3.22, 1.77), 43.7))
field("drive grip wheel L", cyl((0.0, 7.81, 1.77), (0.0, 8.79, 1.77), 90.0))
field("drive grip wheel R", cyl((0.0, -8.79, 1.77), (0.0, -7.81, 1.77), 90.0))
field("top sign post", bx((-7.5, 3.5, 9.9), (0.6, 0.6, 13.4)))

# ---- cut every printed part and the board by the clearance holes that pass through it ----------------------
# (a hole cut where nothing is drilled changes nothing; the holes are where the screws and pins sit)
for p in PARTS:
    if p["kind"] in ("printed", "field") and not p["name"].startswith("FLOWER"):
        for h in HOLES:
            p["solid"] = p["solid"] - h

# ---- poses (CAD frame: the blade's travel is +91.44 mm in X, the layout's -3.6 in in y) ------------------
POSES = {n: {} for n in POSE_NAMES}
POSES["open"] = {"gate": Location((91.44, 0, 0))}

# ---- print orientations: chosen by searching for zero unsupported underside (see cad.md) -------------------
UP = {
    "intake bearing block (inboard, on motor face)": (45, 90, 90),
    "intake bearing block (outboard, slotted to base)": (0, -45, 0),
    "lift bearing block (inboard, tall, to base)": (0, 0, 0),
    "lift bearing block (outboard) and standoff to side plate": (45, -90, 90),

    "side plate +Y lower (with base flange)": (0, 90, 0),
    "side plate -Y lower (magazine bracket, with base flange)": (0, -90, 0),
    "magazine bracket (wall R to side plate -Y)": (0, 90, 180),
    "magazine rear wall": (45, 45, 90),
    "magazine front wall (1 of 2)": (45, 45, 90),
    "nose sensor bracket": (-90, 45, 90),
    "lift top bearing block (two seats, 2.0 in apart, slotted to side plate)": (0, 90, 180),
}
for p in PARTS:
    if p["name"] in UP:
        p["up"] = UP[p["name"]]

# ---- convert every part to the CAD frame -----------------------------------------------------------------
for p in PARTS:
    p["solid"] = cad(p["solid"])

# ---- OK pairs: real contacts and press fits, each with its reason ------------------------------------------
OK = [
    ("intake Core Hex*", "intake shaft", "shaft leaves the motor output"),
    ("intake Core Hex*", "intake bearing block (inboard*", "block bolted to the motor face"),
    ("intake Core Hex*", "*screw intake block to motor face*", "screws tapped into the motor's output face"),
    ("intake Core Hex*", "*screw cradle to motor*", "screws tapped into the motor body"),
    ("intake Core Hex*", "intake motor cradle*", "cradle under the motor, touching"),
    ("intake bearing block (inboard*", "*screw intake block to motor face*", "screw passes the block into the motor"),
    ("intake sprocket 15T", "intake shaft", "sprocket bored on the shaft"),
    ("lift*sprocket*", "lift*strand*", "chain wraps the sprocket"),
    ("lift*sprocket*", "chain 2*", "chain wraps the sprocket"),
    ("lift*sprocket*", "lift flight*", "flight rides the sprocket wrap"),
    ("lift flight wrap*", "intake grip wheel", "wrap flight clears the grip"),
    ("*screw flight*", "lift carry strand*", "screw runs into the chain link"),
    ("*screw flight*", "lift return strand*", "screw runs into the chain link"),
    ("*screw flight*", "lift flight*", "screw in the flight's own hole"),
    ("nose colour sensor*", "nose sensor bracket", "sensor clipped into its bracket"),
    ("nose sensor bracket", "*screw sensor bracket*", "screw runs into the bracket's insert"),
    ("insert M3*sensor bracket*", "intake bearing block (outboard*", "insert crosses the block face"),
    ("S1 horn*", "S1 servo*", "horn on the servo spline"),
    ("S1 crank arm*", "S1 horn*", "crank hub on the horn"),
    ("*screw crank*", "S1 horn*", "screw tapped into the horn's 3.2 mm hole"),
    ("*screw crank*", "S1 crank arm*", "screw through the crank boss"),
    ("S1 crank arm*", "S1 blade*", "pin rides in the tab's slot"),
    ("S1 servo*", "*screw servo ear*", "ear screw passes the ear"),
    ("S1 servo*", "servo post*", "ear sits on the post"),
    ("insert M3*servo ear*", "servo post*", "insert in the post"),
    ("hinge pin *", "side door (closed)", "pin bored into the knuckle"),
    ("hinge pin *", "side door (open 90 deg)", "pin bored into the knuckle, same axis"),
    ("insert M3*door stop*", "side door stop*", "insert in the stop"),
    ("*screw door stop*", "side door stop*", "screw runs into the insert in the stop"),
    ("*screw door stop*", "side plate +Y*", "screw through the plate into the stop"),
    ("insert M3*magazine bracket*", "magazine bracket*", "insert in the bracket"),
    ("*screw magazine bracket*", "magazine bracket*", "screw runs into the bracket's insert"),
    ("insert M3*servo ear*", "*screw servo ear*", "insert holds the ear screw"),
    ("*screw*", "side plate*", "screw through the plate joint"),
    ("*screw*", "lift*block*", "screw through the bearing block"),
    ("*screw*", "magazine*", "screw through the magazine wall joint"),
    ("*screw*", "bench board*", "screw into the board"),
    ("*screw*", "base plate*", "screw through the base"),
    ("*screw*", "intake motor cradle*", "screw through the cradle"),
    ("M3 nut for*", "*", "nut outside its part"),
    ("collar*", "lift*sprocket*", "collar against the sprocket"),
    ("collar*", "intake*sprocket*", "collar against the sprocket"),
    ("collar*", "intake grip wheel", "collar against the grip wheel"),
    ("collar*", "intake bearing*", "collar against the bearing block"),
    ("collar*", "lift*bearing*", "collar against the bearing block"),
    ("collar*", "lift top shaft", "collar on the shaft"),
    ("collar*", "lift bottom shaft", "collar on the shaft"),
    ("collar*", "intake shaft", "collar on the shaft"),
    ("lift*bearing*", "lift*block*", "press-fit bearing"),
    ("intake bearing*", "intake bearing block*", "press-fit bearing"),
    ("*bearing*", "*shaft*", "bearing bore on the shaft"),
]
