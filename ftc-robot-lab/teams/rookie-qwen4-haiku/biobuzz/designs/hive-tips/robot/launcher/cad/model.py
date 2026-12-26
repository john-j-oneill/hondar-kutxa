"""hive-tips robot: the launcher. A POLLEN waiting in the pocket on the 90 mm grip wheel is thrown forward and up into the CELL.

Robot frame, mm: X right, Y forward, Z up, Z = 0 on the tiles. Joints and space: robot/interfaces.md, sections 1 and 2.
Stand-ins for the drive module (floor, two posts, front bar) are marked stand_in and are left out of the whole robot.
"""
import json
from pathlib import Path

from build123d import Box, Location, Plane, Solid, Sphere, Vector

import robot
from robot import neighbours

# ---- dimensions (mm) and where each comes from ---------------------------------------------------------------
BALL_D = 2.8 * 25.4        # sourced: games/biobuzz/field.md, POLLEN about 2.8 in (dimensions.csv lists 2.9 in from a search)
BALL_MIN_D = 2.65 * 25.4   # assumed: smallest game piece, the range the concept and the intake use
BALL_MAX_D = 2.95 * 25.4   # assumed: largest game piece
WHEEL_D = 90.0             # sourced: REV-41-1267 90 mm grip wheel (dimensions.csv)
WHEEL_W = 25.0             # sourced: REV-41-1267 width 25 mm (dimensions.csv)
HUB_D = 8.5                # sourced: REV-41-1267 hub boss 8.5 dia (dimensions.csv)
WHEEL_X = (-10.5, 14.5)    # interfaces.md section 2: flywheel face to face
WHEEL_Y = 152.4            # interfaces.md section 2: axis
WHEEL_Z = 101.6            # interfaces.md section 2: axis
WHEEL_TOP = WHEEL_Z + WHEEL_D / 2   # computed: 146.6, the line the ball rests on
HUB_X = (3.5, 8.5)         # assumed: hub boss between the web and the motor boss
WEB_R = 36.0               # assumed: web of the wheel, from the axis to inside the tyre
TYRE_IN_R = 35.0           # assumed: inside radius of the tyre ring (the wheel is open on its motor side)
SHAFT_D = 5.0              # assumed: REV-41-1600 5 mm hex output, drawn round at 5.0
MOTOR_X = (14.5, 104.5)    # sourced: REV-41-1600 with 0 cartridges, 90 mm face to back (dimensions.csv)
BOSS_D, BOSS_X = 22.0, (8.5, 14.5)   # sourced: REV-41-1600 output boss 22 dia x 6 (dimensions.csv)
MOTOR_SQ = 38.0            # sourced: REV-41-1600 38 mm across flats, drawn as a 38 mm square (interfaces.md)
MOTOR_Y = (WHEEL_Y - MOTOR_SQ / 2, WHEEL_Y + MOTOR_SQ / 2)   # 133.4 to 171.4
BASE_X, BASE_Y, BASE_Z = (15.5, 105.0), (94.0, 174.0), (78.6, 82.6)   # interfaces.md J2: base plate, on the bar
MOTOR_Z = (BASE_Z[1], BASE_Z[1] + MOTOR_SQ)                          # 82.6 to 120.6, on the base top
BAR_SCREWS = [(25.0, 98.5), (60.0, 98.5), (85.0, 98.5)]              # sourced: interfaces.md J2, the drive's front bar holes and inserts
MOTOR_SCREWS = [(40.0, 148.0), (90.0, 148.0)]   # assumed: two screws from under the base into the motor's bottom
GRUB_X = 6.0               # assumed: set screw in the wheel hub boss, on the side facing up
INS_D = 4.0                # computed: printed hole for the heat-set insert, insert drawn at the hole size (press fit)
INS_L = 4.0                # sourced: insert depth (dimensions.csv M3-heat-set-insert, 4.0 mm)
M3_D = 3.0                 # sourced: M3 shank
M3_HOLE = 3.6              # computed: clearance hole for M3, 3.0 plus 0.3 each side
M3_HEAD_D = 5.5            # sourced: M3 truss/socket head
M3_HEAD_H = 2.0            # sourced: M3 head height
PRINT_MATERIAL = "PETG"
FLIGHT = [(0.0, 20.0, 14.0), (0.0, 45.0, 36.0), (0.0, 75.0, 66.0)]   # assumed: the nominal ball leaving forward and up

# ---- helpers ------------------------------------------------------------------------------------------------
AX = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}


def box(x, y, z):
    return Location(((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2)) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0])


def cyl(p, axis, r, L):
    """Cylinder from point p, L long along +axis."""
    return Solid.make_cylinder(r, L, Plane(origin=Vector(*p), z_dir=Vector(*AX[axis])))


def m3_screw(x, y, head_bottom, shank_top):
    """One M3 screw: a head from head_bottom up 2 mm, and a plain shank up to shank_top."""
    return cyl((x, y, head_bottom), "z", M3_HEAD_D / 2, M3_HEAD_H) + \
        cyl((x, y, head_bottom + M3_HEAD_H), "z", M3_D / 2, shank_top - head_bottom - M3_HEAD_H)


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


LAUNCH = ["ball at wheel", "ball min at wheel", "ball max at wheel", "flight 1", "flight 2", "flight 3"]
REST = ["idle"]
ALL = REST + LAUNCH

# ---- the base plate (its inserts and the bar screws are drawn in the drive module) and the motor --------------
base = box(BASE_X, BASE_Y, BASE_Z)
for (x, y) in BAR_SCREWS:
    base = base - cyl((x, y, BASE_Z[0] - 1), "z", INS_D / 2, BASE_Z[1] - BASE_Z[0] + 2)
for (x, y) in MOTOR_SCREWS:
    base = base - cyl((x, y, BASE_Z[0] - 1), "z", M3_HOLE / 2, BASE_Z[1] - BASE_Z[0] + 2)
printed("launcher base plate", base, poses=ALL)
motor = box((MOTOR_X[0], MOTOR_X[1]), MOTOR_Y, MOTOR_Z) \
    + cyl((BOSS_X[0], WHEEL_Y, WHEEL_Z), "x", BOSS_D / 2, BOSS_X[1] - BOSS_X[0]) \
    + cyl((WHEEL_X[0], WHEEL_Y, WHEEL_Z), "x", SHAFT_D / 2, BOSS_X[0] - WHEEL_X[0])
bought("launcher motor REV-41-1600 (output shaft in the wheel)", motor, part="REV-41-1600 UltraPlanetary, 0 cartridges",
       poses=ALL)
for (x, y) in MOTOR_SCREWS:
    bought(f"screw M3 x 8 motor to base at X {x:.0f}", m3_screw(x, y, BASE_Z[0] - M3_HEAD_H, MOTOR_Z[0] + 4.0),
           part="FIT0224 M3 x 8 truss (assumed fit)", basis="assumed", poses=ALL)

# ---- the flywheel: tyre ring, web, hub boss, bore on the shaft --------------------------------------------------
tyre = cyl((WHEEL_X[0], WHEEL_Y, WHEEL_Z), "x", WHEEL_D / 2, WHEEL_W) \
    - cyl((WHEEL_X[0] - 1, WHEEL_Y, WHEEL_Z), "x", TYRE_IN_R, WHEEL_W + 2)
web = cyl((WHEEL_X[0], WHEEL_Y, WHEEL_Z), "x", WEB_R, HUB_X[0] - WHEEL_X[0])
hub = cyl((HUB_X[0], WHEEL_Y, WHEEL_Z), "x", HUB_D / 2, HUB_X[1] - HUB_X[0])
wheel = tyre + web + hub - cyl((WHEEL_X[0] - 1, WHEEL_Y, WHEEL_Z), "x", SHAFT_D / 2, WHEEL_X[1] - WHEEL_X[0] + 2)
bought("launcher grip wheel", wheel, part="REV-41-1267 90 mm grip wheel, 5 mm bore", poses=ALL)
bought("M3 x 6 grub screw wheel hub", cyl((GRUB_X, WHEEL_Y, WHEEL_Z + SHAFT_D / 2 - 1.5), "z", M3_D / 2, 6.0),
       part="M3 x 6 set screw (not yet priced)", basis="assumed", poses=ALL)

# ---- the ball: resting on the wheel, smallest, largest, and on its way out --------------------------------------
BALL_X = (WHEEL_X[0] + WHEEL_X[1]) / 2   # the ball sits on the middle of the wheel


def ball_at(dia):
    r = dia / 2
    return Location((BALL_X, WHEEL_Y, WHEEL_TOP + r)) * Sphere(r)


ball_part("POLLEN on wheel (nominal)", ball_at(BALL_D), ["ball at wheel"])
ball_part("POLLEN on wheel (smallest)", ball_at(BALL_MIN_D), ["ball min at wheel"])
ball_part("POLLEN on wheel (largest)", ball_at(BALL_MAX_D), ["ball max at wheel"])
ball_part("POLLEN in flight", ball_at(BALL_D), [f"flight {i + 1}" for i in range(len(FLIGHT))], moves="ball flight")

# ---- the intake, as it stands at rest and with the gate open -------------------------------------------------------
ROBOT = Path(__file__).resolve().parents[2]
SPEC = json.loads((ROBOT / "robot.json").read_text())
INTAKE = robot.read(ROBOT, "intake", SPEC["modules"]["intake"])
SRC = {p["name"]: p for p in INTAKE.PARTS}
rest_copies = neighbours(__file__, "intake", "drive", "electronics")
for p in rest_copies:
    src = SRC.get(p["name"].split(": ", 1)[1]) if p["name"].startswith("intake: ") else None
    if src is None:
        continue
    shown_open = "open" in src.get("poses", INTAKE.POSES)
    if not shown_open or src.get("moves"):
        p["poses"] = REST   # rest only: it is closed-only, or it moves when the gate opens
PARTS += rest_copies
for p in INTAKE.PARTS:
    if p["kind"] in ("ball", "field") or robot.dropped(p, SPEC["modules"]["intake"]):
        continue
    if "open" not in p.get("poses", INTAKE.POSES):
        continue
    if "start" in p.get("poses", INTAKE.POSES) and not p.get("moves") and not p.get("poses") == ["open"]:
        continue   # same in both poses: already among the rest copies
    loc = INTAKE.POSES["open"].get(p.get("moves"))
    s = loc * p["solid"] if loc else p["solid"]
    field(f"intake: {p['name']} (gate open)", s, stand_in=True, poses=LAUNCH)

# ---- OK pairs: real contacts, press fits and screws through their own holes, each with its reason -----------------
OK = [
    ("*screw M3 x 8 motor*", "launcher motor*", "screw tapped into the motor's bottom (assumed M3 holes, measure)"),
    ("*screw M3 x 8 motor*", "launcher base plate", "screw through its clearance hole"),
    ("launcher motor*", "launcher base plate", "motor stands on the base top (contact)"),
    ("launcher grip wheel", "launcher motor*", "wheel bore on the 5 mm output shaft (contact)"),
    ("M3 x 6 grub*", "launcher grip wheel", "grub screw through the hub boss"),
    ("M3 x 6 grub*", "launcher motor*", "grub screw into the output shaft"),
    ("POLLEN on wheel*", "launcher grip wheel", "ball rests on the wheel top (contact)"),
    ("POLLEN in flight", "launcher grip wheel", "ball starts on the wheel top (contact)"),
]

POSES = {"idle": {}, "ball at wheel": {}, "ball min at wheel": {}, "ball max at wheel": {}}
for i, off in enumerate(FLIGHT):
    POSES[f"flight {i + 1}"] = {"ball flight": Location(off)}
