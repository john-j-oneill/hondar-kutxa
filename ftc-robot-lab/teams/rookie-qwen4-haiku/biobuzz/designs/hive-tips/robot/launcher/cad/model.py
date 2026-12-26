"""hive-tips robot: the launcher. A POLLEN sits on the 90 mm grip wheel, is carried up a 20 mm-radius hood, and leaves
at 68 degrees towards the CELL. Robot frame, mm: X right, Y forward, Z up, Z = 0 on the tiles.

Joints and space: robot/interfaces.md sections 1 and 2. The base's inserts and bar screws are drawn in the drive module,
which also gives the floor and the front bar. The intake is read once; only its parts near the launcher are copied in,
at rest (closed gate) and with the gate open for the launch poses.
"""
import json
import math
from pathlib import Path

from build123d import Box, Location, Plane, Solid, Sphere, Vector, Wire, extrude, make_face

import robot
from robot import neighbours

# ---- dimensions (mm) and where each comes from ----------------------------------------------------------------
BALL_D = {"nominal": 2.8 * 25.4, "min": 2.65 * 25.4, "max": 2.95 * 25.4}
# nominal: sourced, games/biobuzz/field.md (about 2.8 in). min and max: assumed, the concept's range (dimensions.csv gives 2.9 in)
WHEEL_D, WHEEL_W = 90.0, 25.0            # sourced: REV-41-1267 (dimensions.csv)
HUB_D = 8.5                              # sourced: REV-41-1267 hub boss, 8.5 dia
WHEEL_X = (-10.5, 14.5)                  # interfaces.md section 2
WHEEL_Y, WHEEL_Z = 152.4, 101.6          # interfaces.md section 2: axis
WHEEL_TOP = WHEEL_Z + WHEEL_D / 2        # computed: 146.6
HUB_X = (3.5, 8.5)                       # assumed: hub boss between the web and the motor boss
WEB_R, TYRE_IN_R = 36.0, 35.0            # assumed: web and tyre ring
SHAFT_D = 5.0                            # sourced: 5 mm hex output (REV-41-1600) and 5 mm bore (REV-41-1267); drawn round
SHAFT_X0 = -18.5                         # assumed: the shaft runs past the wheel's flush face so a collar can stop the wheel
COLLAR_D, COLLAR_L = 13.0, 8.0           # sourced: REV-41-1327 shaft collar (dimensions.csv)
MOTOR_X = (14.5, 104.5)                  # sourced: REV-41-1600, 0 cartridges, 90 mm face to back (dimensions.csv)
BOSS_D, BOSS_X = 22.0, (8.5, 14.5)       # sourced: REV-41-1600 output boss 22 dia x 6 (dimensions.csv)
MOTOR_SQ = 38.0                          # sourced: 38 mm across flats, drawn as a 38 mm square (interfaces.md)
MOTOR_Y = (WHEEL_Y - MOTOR_SQ / 2, WHEEL_Y + MOTOR_SQ / 2)
BASE_X, BASE_Y, BASE_Z = (15.5, 105.0), (94.0, 174.0), (78.6, 82.6)   # interfaces.md J2
MOTOR_Z = (BASE_Z[1], BASE_Z[1] + MOTOR_SQ)                          # on the base top
BAR_SCREWS = [(25.0, 98.5), (60.0, 98.5), (85.0, 98.5)]              # sourced: interfaces.md J2 (drive draws them)
MOTOR_SCREWS = [(40.0, 148.0), (90.0, 148.0)]                        # assumed: from under the base into the motor's bottom
GRUB_X = 6.0                             # assumed: set screw in the wheel hub boss
M3_D, M3_HOLE, M3_HEAD_D, M3_HEAD_H = 3.0, 3.6, 5.5, 2.0             # sourced: M3 shank, clearance hole (3.0 + 0.3), head
INS_D, INS_L = 4.0, 4.0                  # sourced: heat-set insert, 4.0 mm hole and 4.0 mm long (dimensions.csv)
FLOOR_TOP = 16.15                        # sourced: interfaces.md section 2, drive floor top

# the hood, from the concept's numbers (cad.md has the derivation)
HOOD_CX, HOOD_CZ = WHEEL_Y, WHEEL_TOP + 55.6   # computed: the hood's centre, 55.6 above the wheel top
HOOD_RHO, HOOD_T = 55.6, 4.0             # assumed: floor radius from the centre (the ball's contact face) and printed thickness
HOOD_PHI = (15.0, 68.0)                  # degrees round from the pocket: the floor starts where it clears the wheel (0.76 mm); 68 deg exit
HOOD_HALF_X = 39.0                       # assumed: side guides 1.5 mm outside the largest ball (37.45 mm radius)
GUIDE_RHO = (15.0, HOOD_RHO + HOOD_T)    # guides run from near the centre out to the floor's outer face
EXIT_DEG = 68.0                          # sourced: concept.md and flight.json, the hood angle
BLADE_Y_MAX, BLADE_Z_MIN = 165.1, 153.1  # sourced: intake model, gate blade closed: Y 71.7 to 165.1, from Z 153.1 up
POST_L = {"X": (-38.0, -30.0), "Y": (176.0, 184.0), "SCREW": (-34.0, 180.0)}   # assumed: on the drive floor
POST_R = {"X": (30.0, 38.0), "Y": (160.0, 168.0), "SCREW": (34.0, 165.0)}      # assumed: on the motor top
SENS_LAYOUT_IN = (8.0, 2.1, 6.6)         # sourced: concept.md, hood sensor (layout x, window y, z in inches)
PRINT_MATERIAL = "PETG"

# ---- helpers ------------------------------------------------------------------------------------------------
AX = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}


def box(x, y, z):
    return Location(((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2)) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0])


def cyl(p, axis, r, L):
    """Cylinder from point p, L long along +axis."""
    return Solid.make_cylinder(r, L, Plane(origin=Vector(*p), z_dir=Vector(*AX[axis])))


def prism_yz(points, x0, x1):
    """A polygon given in (Y, Z), extruded along X from x0 to x1."""
    return extrude(make_face(Wire.make_polygon([Vector(x0, y, z) for y, z in points])), x1 - x0)


def hood_pt(rho, phi):
    a = math.radians(phi)
    return (HOOD_CX + rho * math.sin(a), HOOD_CZ - rho * math.cos(a))


def sector(r0, r1, p0, p1, x0, x1, n=40):
    outer = [hood_pt(r1, p0 + (p1 - p0) * i / n) for i in range(n + 1)]
    inner = [hood_pt(r0, p1 - (p1 - p0) * i / n) for i in range(n + 1)]
    return prism_yz(outer + inner, x0, x1)


def z_outer(y):
    """Underside of the hood floor (outer face) at this Y."""
    return HOOD_CZ - math.sqrt((HOOD_RHO + HOOD_T) ** 2 - (y - HOOD_CX) ** 2)


def z_inner(y):
    """Ball-side face of the hood floor at this Y."""
    return HOOD_CZ - math.sqrt(HOOD_RHO ** 2 - (y - HOOD_CX) ** 2)


def floor_top_over(y0, y1):
    """Lowest hood underside over a footprint, where the floor exists (phi 10 to 68)."""
    y_lo = HOOD_CX + (HOOD_RHO + HOOD_T) * math.sin(math.radians(HOOD_PHI[0]))
    ys = [y0 + (y1 - y0) * i / 40 for i in range(41)]
    ys = [max(y, y_lo) for y in ys]
    return min(z_outer(y) for y in ys)


PARTS = []


def add_part(name, kind, solid, **kw):
    PARTS.append({"name": name, "kind": kind, "solid": solid, **kw})


def printed(name, solid, **kw):
    add_part(name, "printed", solid, material=PRINT_MATERIAL, walls=4, infill=30, **kw)


def bought(name, solid, part, basis="sourced", **kw):
    add_part(name, "bought", solid, part=part, basis=basis, **kw)


def field(name, solid, **kw):
    add_part(name, "field", solid, **kw)


def ball_part(name, solid, poses, **kw):
    add_part(name, "ball", solid, poses=poses, **kw)


def screw_down(x, y, head_z, length, name_part, name, poses):
    """M3 screw with its head sitting on a face at head_z (head above it), shank going down `length`."""
    head = cyl((x, y, head_z), "z", M3_HEAD_D / 2, M3_HEAD_H)
    shank = cyl((x, y, head_z - length), "z", M3_D / 2, length)
    bought(name, head + shank, part=name_part, basis="assumed", poses=poses)


PHASES = ["landing", "against hood", "lip", "leaving"]
SIZES = list(BALL_D)
LAUNCH = [f"{s} {ph}" for s in SIZES for ph in PHASES]
REST = ["idle"]
ALL = REST + LAUNCH

# ---- the base plate: holes for the drive's inserts and the motor screws ----------------------------------------------
base = box(BASE_X, BASE_Y, BASE_Z)
for (x, y) in BAR_SCREWS:
    base = base - cyl((x, y, BASE_Z[0] - 1), "z", INS_D / 2, BASE_Z[1] - BASE_Z[0] + 2)
for (x, y) in MOTOR_SCREWS:
    base = base - cyl((x, y, BASE_Z[0] - 1), "z", M3_HOLE / 2, BASE_Z[1] - BASE_Z[0] + 2)
printed("launcher base plate", base, poses=ALL)

# ---- motor, output shaft, and its two screws into the motor's bottom --------------------------------------------------
motor = box(MOTOR_X, MOTOR_Y, MOTOR_Z) \
    + cyl((BOSS_X[0], WHEEL_Y, WHEEL_Z), "x", BOSS_D / 2, BOSS_X[1] - BOSS_X[0]) \
    + cyl((SHAFT_X0, WHEEL_Y, WHEEL_Z), "x", SHAFT_D / 2, BOSS_X[1] - SHAFT_X0)
bought("launcher motor REV-41-1600 (output shaft in the wheel)", motor, part="REV-41-1600 UltraPlanetary, 0 cartridges", poses=ALL)
for (x, y) in MOTOR_SCREWS:
    # head under the base, shank up through the base and 4 mm into the motor's bottom (assumed tapped)
    bought(f"screw M3 x 8 motor to base at X {x:.0f}",
           cyl((x, y, BASE_Z[0] - M3_HEAD_H), "z", M3_HEAD_D / 2, M3_HEAD_H) + cyl((x, y, BASE_Z[0]), "z", M3_D / 2, 8.0),
           part="FIT0224 M3 x 8 truss (assumed fit)", basis="assumed", poses=ALL)

# ---- the flywheel, its collar on the -X side, and two set screws -------------------------------------------------------
tyre = cyl((WHEEL_X[0], WHEEL_Y, WHEEL_Z), "x", WHEEL_D / 2, WHEEL_W) \
    - cyl((WHEEL_X[0] - 1, WHEEL_Y, WHEEL_Z), "x", TYRE_IN_R, WHEEL_W + 2)
web = cyl((WHEEL_X[0], WHEEL_Y, WHEEL_Z), "x", WEB_R, HUB_X[0] - WHEEL_X[0])
hub = cyl((HUB_X[0], WHEEL_Y, WHEEL_Z), "x", HUB_D / 2, HUB_X[1] - HUB_X[0])
wheel = tyre + web + hub - cyl((WHEEL_X[0] - 1, WHEEL_Y, WHEEL_Z), "x", SHAFT_D / 2, WHEEL_X[1] - WHEEL_X[0] + 2)
bought("launcher grip wheel", wheel, part="REV-41-1267 90 mm grip wheel, 5 mm bore", poses=ALL)
COLLAR_X = (WHEEL_X[0] - COLLAR_L, WHEEL_X[0])            # the collar stands on the wheel's flush face
collar = cyl((COLLAR_X[0], WHEEL_Y, WHEEL_Z), "x", COLLAR_D / 2, COLLAR_L) \
    - cyl((COLLAR_X[0] - 1, WHEEL_Y, WHEEL_Z), "x", SHAFT_D / 2, COLLAR_L + 2)
bought("launcher collar REV-41-1327 (wheel stop)", collar, part="REV-41-1327-PK10 shaft collar", poses=ALL)
bought("M3 x 6 grub screw collar", cyl((COLLAR_X[0] + COLLAR_L / 2, WHEEL_Y, WHEEL_Z + COLLAR_D / 2), "z", M3_D / 2, 6.0),
       part="M3 x 6 set screw (not yet priced)", basis="assumed", poses=ALL)
bought("M3 x 6 grub screw wheel hub", cyl((GRUB_X, WHEEL_Y, WHEEL_Z + HUB_D / 2 - 1.0), "z", M3_D / 2, 6.0),
       part="M3 x 6 set screw (not yet priced)", basis="assumed", poses=ALL)

# ---- the hood: one printed part, the floor under the ball and a guide on each side ----------------------------------------
BLADE_CLIP = box((-300, 300), (-300, BLADE_Y_MAX), (BLADE_Z_MIN, 400))   # the closed gate sweeps this space
floor = sector(HOOD_RHO, HOOD_RHO + HOOD_T, HOOD_PHI[0], HOOD_PHI[1], -HOOD_HALF_X, HOOD_HALF_X)
guide_l = sector(GUIDE_RHO[0], GUIDE_RHO[1], HOOD_PHI[0], HOOD_PHI[1], -HOOD_HALF_X - 2.0, -HOOD_HALF_X)
guide_r = sector(GUIDE_RHO[0], GUIDE_RHO[1], HOOD_PHI[0], HOOD_PHI[1], HOOD_HALF_X, HOOD_HALF_X + 2.0)
hood = (floor + guide_l + guide_r) - BLADE_CLIP
for (x, y) in (POST_L["SCREW"], POST_R["SCREW"]):
    hood = hood - cyl((x, y, 120.0), "z", M3_HOLE / 2, 60.0)
printed("launcher hood (floor and guides)", hood, poses=ALL, up=(-90, 0, 0))  # best of the orientations tried; 573 mm2 underside, see cad.md

# right post, on the motor top, up to the hood's underside
RX0, RX1 = POST_R["X"]
RY0, RY1 = POST_R["Y"]
right_top = floor_top_over(RY0, RY1)
xs, ys = POST_R["SCREW"]
post_r = box((RX0, RX1), (RY0, RY1), (MOTOR_Z[1], right_top)) - cyl((xs, ys, right_top - INS_L - 0.5), "z", INS_D / 2, INS_L + 1.0)
printed("launcher post right (on the motor top)", post_r, poses=ALL)
bought("insert M3 hood to right post", cyl((xs, ys, right_top - INS_L), "z", INS_D / 2, INS_L), part="94459A140 M3 brass heat-set insert", poses=ALL)
screw_down(xs, ys, z_inner(ys), 8.0, "FIT0224 M3 x 8 truss (assumed fit)", "screw M3 x 8 hood to right post", ALL)

# left post, on the drive floor, up to the hood's underside
LX0, LX1 = POST_L["X"]
LY0, LY1 = POST_L["Y"]
left_top = floor_top_over(LY0, LY1)
xs, ys = POST_L["SCREW"]
post_l = box((LX0, LX1), (LY0, LY1), (FLOOR_TOP, left_top)) - cyl((xs, ys, left_top - INS_L - 0.5), "z", INS_D / 2, INS_L + 1.0)
printed("launcher post left (on the drive floor)", post_l, poses=ALL)
bought("insert M3 hood to left post", cyl((xs, ys, left_top - INS_L), "z", INS_D / 2, INS_L), part="94459A140 M3 brass heat-set insert", poses=ALL)
screw_down(xs, ys, z_inner(ys), 10.0, "G5339582 M3 x 16 socket head (cut to 10, assumed)", "screw M3 x 10 hood to left post", ALL)

# ---- the hood colour sensor on its plate and post (concept coordinates, layout to CAD: X = -y, Y = x, Z = z) ----------
SX, SY, SZ = (v * 25.4 for v in SENS_LAYOUT_IN)
SENS_Y, SENS_Z = SX, SZ
WINDOW_X = -SY
BACK_X = -70.1                           # assumed: flange back, 16.8 mm in front of the window
PLATE_X = (-78.0, BACK_X)
PLATE_Y = (182.0, 225.0)
PLATE_Z = (158.0, 178.0)
flange = box((BACK_X, BACK_X + 3.0), (SENS_Y - 20.75, SENS_Y + 20.75), (SENS_Z - 7.5, SENS_Z + 7.5))
body = box((BACK_X, WINDOW_X), (SENS_Y - 9.75, SENS_Y + 9.75), (SENS_Z - 6.25, SENS_Z + 6.25))
bought("hood colour sensor REV-31-1557", flange + body, part="REV-31-1557 Color Sensor V3", poses=ALL)
plate = box(PLATE_X, PLATE_Y, PLATE_Z)
SCREW_YS = (SENS_Y - 16.0, SENS_Y + 16.0)
for y in SCREW_YS:
    plate = plate - cyl((BACK_X - INS_L, y, SENS_Z), "x", INS_D / 2, INS_L + 0.5)
printed("launcher sensor plate", plate, poses=ALL)
INTAKE_BLOCK_TOP = 50.8                  # sourced: intake bearing block, inboard (intake model bbox); the post stands on it
post_s = box((-78.0, BACK_X), (183.0, 196.0), (INTAKE_BLOCK_TOP, PLATE_Z[0]))
printed("launcher sensor post (on the drive floor)", post_s, poses=ALL)
for y in SCREW_YS:
    bought(f"insert M3 sensor plate at Y {y:.0f}", cyl((BACK_X - INS_L, y, SENS_Z), "x", INS_D / 2, INS_L),
           part="94459A140 M3 brass heat-set insert", poses=ALL)
    # head on the flange's front face, shank back through the flange into the plate's insert
    bought(f"screw M3 x 8 sensor to plate at Y {y:.0f}",
           cyl((BACK_X + 3.0, y, SENS_Z), "x", M3_HEAD_D / 2, M3_HEAD_H) + cyl((BACK_X - INS_L - 1.0, y, SENS_Z), "x", M3_D / 2, 8.0),
           part="FIT0224 M3 x 8 truss (assumed fit)", basis="assumed", poses=ALL)

# ---- the ball: one size at a time, carried along the hood ----------------------------------------------------------------
def pocket(r):
    return (0.0, WHEEL_Y, WHEEL_TOP + r)


def path_point(r, phi):
    """Ball centre at hood angle phi. The centre runs at radius HOOD_RHO - r from the hood centre, so it rests on the
    floor, at pocket height on the wheel top at phi = 0."""
    rb = HOOD_RHO - r
    a = math.radians(phi)
    return (0.0, HOOD_CX + rb * math.sin(a), HOOD_CZ - rb * math.cos(a))


BALL_POSES = {}
for size, dia in BALL_D.items():
    r = dia / 2
    p0 = pocket(r)
    ball_part(f"POLLEN ({size}) on the wheel, on the hood", Location(p0) * Sphere(r), [f"{size} {ph}" for ph in PHASES],
              moves=f"ball {size}")
    lip = path_point(r, EXIT_DEG)
    t = (0.0, math.cos(math.radians(EXIT_DEG)), math.sin(math.radians(EXIT_DEG)))
    leave = tuple(c + 30.0 * k for c, k in zip(lip, t))
    for ph, p in (("landing", p0), ("against hood", path_point(r, 34.0)), ("lip", lip), ("leaving", leave)):
        BALL_POSES[f"{size} {ph}"] = {f"ball {size}": Location(tuple(a - b for a, b in zip(p, p0)))}

# ---- the intake: its real parts near the launcher only, rest and gate open ----------------------------------------------
ROBOT = Path(__file__).resolve().parents[2]
SPEC = json.loads((ROBOT / "robot.json").read_text())
INTAKE = robot.read(ROBOT, "intake", SPEC["modules"]["intake"])
NEAR = box((-100, 120), (80, 240), (40, 265))


def near(s):
    b = s.bounding_box()
    return not (b.max.X < NEAR[0] or False)


def in_near(s):
    b = s.bounding_box()
    return b.max.X >= -100 and b.min.X <= 120 and b.max.Y >= 80 and b.min.Y <= 240 and b.max.Z >= 40 and b.min.Z <= 265


for p in INTAKE.PARTS:
    if p["kind"] in ("ball", "field") or robot.dropped(p, SPEC["modules"]["intake"]):
        continue
    poses = p.get("poses", INTAKE.POSES)
    in_rest, in_open, moves = "start" in poses, "open" in poses, p.get("moves")
    if in_rest:
        loc = INTAKE.POSES["start"].get(moves)
        s = loc * p["solid"] if loc else p["solid"]
        if in_near(s):
            if in_open and not moves:
                kind_poses = ALL                      # the same in both: one copy, always there
            else:
                kind_poses = REST                     # closed-only, or moves with the gate
            field(f"intake: {p['name']}", s, stand_in=True, poses=kind_poses)
    if in_open and (moves or not in_rest):
        loc = INTAKE.POSES["open"].get(moves)
        s = loc * p["solid"] if loc else p["solid"]
        if in_near(s):
            field(f"intake: {p['name']} (gate open)", s, stand_in=True, poses=LAUNCH)

# drive and electronics, as they stand: real parts, only those near the launcher
for p in neighbours(__file__, "drive", "electronics"):
    if p["kind"] != "field" and in_near(p["solid"]):
        PARTS.append(p)
    elif p["kind"] == "field" and in_near(p["solid"]):
        PARTS.append(p)

# ---- OK pairs: real contacts, press fits and screws through their own holes, each with its reason ----------------------
OK = [
    ("*screw M3 x 16 base*", "drive: front bar*", "screw through the bar's 3.6 mm hole (drive draws it)"),
    ("launcher base plate", "drive: front bar*", "base sits on the bar top (contact)"),
    ("launcher motor*", "launcher base plate", "motor stands on the base top (contact)"),
    ("*screw M3 x 8 motor*", "launcher motor*", "screw tapped into the motor's bottom (assumed M3 holes, measure)"),
    ("*screw M3 x 8 motor*", "launcher base plate", "screw through its clearance hole"),
    ("launcher grip wheel", "launcher motor*", "wheel bore on the 5 mm output shaft (contact)"),
    ("launcher collar*", "launcher motor*", "collar bored to the shaft (contact)"),
    ("launcher collar*", "launcher grip wheel", "collar touches the wheel's flush face (contact)"),
    ("M3 x 6 grub*", "launcher collar*", "grub screw through the collar wall"),
    ("M3 x 6 grub*", "launcher motor*", "grub screw into the output shaft"),
    ("M3 x 6 grub*", "launcher grip wheel", "grub screw through the hub boss"),
    ("launcher hood*", "launcher post*", "hood stands on its posts (contact)"),
    ("*screw M3 x 8 hood*", "launcher hood*", "screw head on the hood's ball-side face, shank through its hole"),
    ("*screw M3 x 10 hood*", "launcher hood*", "screw head on the hood's ball-side face, shank through its hole"),
    ("*screw M3 x 8 hood*", "insert M3 hood to right post", "screw runs into the insert"),
    ("*screw M3 x 8 hood*", "launcher post right*", "screw passes the post's insert seat (0.6 mm3 sliver at the top)"),
    ("*screw M3 x 10 hood*", "insert M3 hood to left post", "screw runs into the insert"),
    ("insert M3 hood to right post", "launcher post right*", "insert in the post's 4.0 mm hole"),
    ("insert M3 hood to left post", "launcher post left*", "insert in the post's 4.0 mm hole"),
    ("launcher post right*", "launcher motor*", "post stands on the motor top (contact)"),
    ("launcher post left*", "drive: floor*", "post stands on the drive floor (contact)"),
    ("hood colour sensor*", "launcher sensor plate", "flange on the plate (contact)"),
    ("*screw M3 x 8 sensor*", "hood colour sensor*", "screw through the flange"),
    ("*screw M3 x 8 sensor*", "launcher sensor plate", "screw runs into the insert"),
    ("insert M3 sensor plate*", "launcher sensor plate", "insert in the plate's hole"),
    ("launcher sensor plate", "launcher sensor post*", "plate stands on its post (contact)"),
    ("launcher sensor post*", "intake: intake bearing block, inboard*", "post stands on the intake block top (contact)"),
    ("*screw M3 x 8 sensor*", "insert M3 sensor plate*", "screw runs into the insert"),
    ("POLLEN*", "launcher grip wheel", "ball rests on the wheel top (contact)"),
    ("POLLEN*", "launcher hood*", "ball rests on the hood floor (contact)"),
]

POSES = {"idle": {}}
POSES.update({name: BALL_POSES[name] for name in LAUNCH})
