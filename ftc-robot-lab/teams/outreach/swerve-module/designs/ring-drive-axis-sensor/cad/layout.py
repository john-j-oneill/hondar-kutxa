"""Every dimension of the module, and the small solid helpers. Millimetres. x, y from the robot's outer corner,
z from the floor. "design" = designs/ring-drive-axis-sensor, "measured" = games/swerve-module/measured.md,
"sourced" = inventory/dimensions.csv, "test" = cad/test-pieces (imported, not copied), "assumed" = nothing."""
import importlib.util, math, sys
from pathlib import Path

from build123d import (Align, Axis, Box, Cylinder, Location, Plane, Polyline, Pos, Rot, Solid, Vector, extrude, fillet,
                       make_face, revolve)

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("testpieces", HERE.parents[2] / "cad" / "test-pieces" / "model.py")
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)                    # the printed-and-tested features come from here

# ================================================================ fits: one constant per kind
HEX_FIT = 5.08                 # measured: a hex shaft slid into a printed bore (pinions, pulleys, axle), across flats
HEX_PRESS = T.HEX_PRESS        # test/design: 5.05, the neck's core
HEX_RELIEF = T.HEX_RELIEF      # measured: 0.8 corner reliefs
SEAT_ADD = 0.15                # measured: on a bearing's outside diameter
INSERT_D, INSERT_DEEP = T.INSERT_D, T.INSERT_DEEP     # measured: 4.2, 7.0 where blind
INSERT_L, INSERT_OD = T.INSERT_L, T.INSERT_OD         # sourced: M3 x 5.7, 4.6
M3_CLEAR = T.M3_CLEAR          # assumed 3.4
M3_CBORE = 6.2                 # assumed: counterbore for a 5.5 head
STUB_D = 7.9                   # assumed: printed journal in a 608's 8 bore (no coupon yet)
SLEEVE_BORE = 5.9              # assumed: round bore over the hex's 5.77 corners
PIN_D = 3.4                    # design: locating pin in the board's 3.6 hole (measured hole)
MAG_POCKET = T.MAG_POCKET      # test: 6.15
TYRE_STRETCH = 0.4             # assumed: TPU tyre's bore under the hub's diameter
FREE = 0.15                    # assumed: running or sliding gap between printed faces and what passes them
HORN_HOLE = 1.8                # assumed: the horn's own holes for its 2.03 self-tappers (bought part)

# ================================================================ gears
MOD = 1.25
RING_T, POD_T, CP_T, CROWN_T, UP_T, JACK_T = 23, 16, 13, 27, 34, 19     # design
X_POD, X_RING = 0.064, -0.064  # profile shift, sum zero: 16 teeth then need no undercut, centres unchanged
X_CP = 0.24                    # 13 teeth need this much
BL_RING_POD = 0.25             # backlash at the pitch circle, one number per mesh (assumed; no coupon yet)
BL_JACK_RING = 0.25
BL_CROWN = 0.30                # more: the wheel floats 0.1 between the fork arms, which moves the crown
CROWN_RHO = (14.6, 20.6)       # the crown's teeth, from and to this radius (design's ring 13.9..19.9)

# ================================================================ main positions
AX = 38.0                      # design: steering axis from both outer edges
A = (AX, AX)
Z0 = 30.0                      # wheel axle height (60 wheel)
R_RING, R_POD, R_CP, R_CROWN, R_UP, R_JACK = [MOD * t / 2 for t in (RING_T, POD_T, CP_T, CROWN_T, UP_T, JACK_T)]
E = R_RING + R_POD             # side shaft from the steering axis
C = (AX, AX + E)
MOTOR = (77.96, 78.54)         # design
J_R = R_UP + R_JACK


def belt_centre(length, a, b):
    ra, rb = a / math.pi, b / math.pi
    lo, hi = abs(ra - rb) + 0.01, length
    for _ in range(60):
        c = (lo + hi) / 2
        g = math.asin((rb - ra) / c)
        lo, hi = (c, hi) if 2 * c * math.cos(g) + math.pi * (ra + rb) + 2 * g * (rb - ra) < length else (lo, c)
    return lo


DRV_T, SRV_T, NECK_T = 40, 36, 30
CD_DRIVE = belt_centre(200, DRV_T, DRV_T)
CD_STEER = belt_centre(160, NECK_T, SRV_T)
_d = math.dist(A, MOTOR)
_phi = math.atan2(MOTOR[1] - AX, MOTOR[0] - AX) + math.acos((J_R ** 2 + _d * _d - CD_DRIVE ** 2) / (2 * J_R * _d))
JACK = (AX + J_R * math.cos(_phi), AX + J_R * math.sin(_phi))
SERVO = (AX + math.sqrt(CD_STEER ** 2 - 0.25), AX + 0.5)
U_MOTOR = ((JACK[0] - MOTOR[0]) / CD_DRIVE, (JACK[1] - MOTOR[1]) / CD_DRIVE)   # from the motor to the jackshaft
DRIVE_TRAVEL = (59.2, 60.8)    # design 58.8..60.8: the short end put the fork within 0.26 of the motor
STEER_TRAVEL = (46.2, 48.0)    # design 45.5..48: the short end put the servo case within 0.05 of the pod pinion
JACK_DIR = math.degrees(math.atan2(JACK[1] - AX, JACK[0] - AX))
MOTOR_ROT = 15.0               # a flat squarely toward the pod, as the design
MOTOR_SCREW_DEG = (105.0, 285.0)   # two of the six face holes (in line with flats), across the belt

# ================================================================ heights and the pod
DECK_Z = (61.0, 67.0)          # the fork's deck
HUB_Y0, HUB_Y1 = -12.5, 17.0          # outer faces of the wheel's two bearings; the hub is flat at HUB_Y0
SLEEVE_T = 1.1                         # the flange of the wheel's sleeves, one design both sides
FK_FACE_R, FK_FACE_L = HUB_Y1 + SLEEVE_T + 0.1, HUB_Y0 - SLEEVE_T - 0.1     # inner faces of the fork arms
FK_X = 23.0                            # the fork's side on the bed: x = AX - FK_X
FLOAT = 0.1                            # the wheel's side float each way
Z_RING, Z_LOW = T.Z_RING, T.Z_LOW      # 73.25, 84.45
Z_UP, NECK_TOP = T.Z_UP, T.NECK_TOP    # 104.45, 114.45
FACE = 125.4                   # motor's mounting face
TOP = FACE + 4                 # 129.4: motor plate, flanges, clip post: the deck's print face
BELT_Z = 141.4                 # drive belt's middle: 1 above the design, see cad.md
TEETH40 = (138.0, 144.8)       # 40T pulleys' teeth
TAB = 100.9                    # underside of the servo's ears (design)
HORN = TAB + 19.1              # measured: top of the horn
HORN_T, HORN_D, HORN_PCD = 2.4, 20.7, 14.5   # measured
SERVO_BODY_Y = (SERVO[1] - 30.5, SERVO[1] + 10.2)
SERVO_MID = sum(SERVO_BODY_Y) / 2
SERVO_HOLES = [(SERVO[0] - 5, SERVO_MID - 24.75), (SERVO[0] + 5, SERVO_MID + 24.75)]    # 49.5 x 10, a diagonal
AXLE_Y = (-19.5, 21.7)         # 41.2 long (design 40.7: deeper left socket)
AXLE_PIN_Y = 23.4              # the screw across the bore past the axle's end: it cannot walk out
WHEEL_W = 25.0
YC = E - R_CP                  # crown's pitch plane, from the axis along the axle
Z_MAG = (129.5, 132.0)
BZ = Z_MAG[1] + 2.0            # underside of the AS5600 chip
PCB = (BZ + 1.75, BZ + 1.75 + 1.6)
BAR_Z = (PCB[1], PCB[1] + 8.0)
BOARD = (23.0, 23.5)           # measured
HOLES = 8.0                    # measured: half of the 16 square

# ================================================================ frame (a field part; not designed yet)
LEDGE_Z = (T.LEDGE_Z0, T.FZ[0])       # test: 106..118
FLANGE_SCREWS = [(67.45, 6.0), (95.3, 59.35), (5.0, 95.4), (49.0, 95.4)]     # moved from the design, see cad.md
FLANGE_SEAT = T.FZ[1]          # 126: under the screw heads
# rectangles (x0, x1, y0, y1) of each flange's lug, 3 deep; every one keeps 1.2 of ledge round the insert
LUGS = [[(65.0, 74.0, 9.45, 10.6), (71.7, 74.0, 0.3, 9.45)],
        [(98.8, 99.9, 56.0, 62.0), (96.1, 99.9, 50.0, 55.9)],
        [(0.0, 10.0, 98.85, 99.9), (8.45, 10.0, 92.2, 98.85), (0.0, 1.55, 92.2, 98.85)],
        [(44.0, 54.0, 98.85, 99.9), (52.45, 54.0, 92.2, 98.85), (44.0, 45.55, 92.2, 98.85)]]
LUG_H = T.LUG_H


# ================================================================ helpers
def block(x, y, z):
    return T.block(x, y, z)


def cyl(r, z0, z1, xy=(0, 0)):
    return Pos(xy[0], xy[1], (z0 + z1) / 2) * Cylinder(r, z1 - z0)


def cylx(r, x0, x1, y, z):
    return T.cyl_x(r, x0, x1, y, z)


def cyly(r, y0, y1, x, z):
    return T.cyl_y(r, y0, y1, x, z)


def tube(r, ri, z0, z1, xy=(0, 0)):
    return cyl(r, z0, z1, xy) - cyl(ri, z0 - 1, z1 + 1, xy)


def cone(r0, r1, z0, z1, xy=(0, 0)):
    return Solid.make_cone(r0, r1, z1 - z0, Plane(origin=(xy[0], xy[1], z0)))


def prism(pts, z0, z1):
    return extrude(make_face(Polyline(*[(x, y, z0) for x, y in pts], close=True)), amount=z1 - z0, dir=(0, 0, 1))


def prism_x(pts_yz, x0, x1):
    return extrude(make_face(Polyline(*[(x0, y, z) for y, z in pts_yz], close=True)), amount=x1 - x0, dir=(1, 0, 0))


def hexz(af, z0, z1, xy=(0, 0), turn=0.0, relief=0.0):
    r = af / math.sqrt(3)
    pts = [(xy[0] + r * math.cos(math.radians(60 * i + turn)), xy[1] + r * math.sin(math.radians(60 * i + turn))) for i in range(6)]
    s = prism(pts, z0, z1)
    for p in pts if relief else []:
        s += cyl(relief / 2, z0, z1, p)
    return s


def hexy(af, y0, y1, x, z, relief=0.0):
    """Along Y, flats top and bottom."""
    r = af / math.sqrt(3)
    pts = [(x + r * math.cos(math.radians(60 * i)), z + r * math.sin(math.radians(60 * i))) for i in range(6)]
    s = extrude(make_face(Polyline(*[(a, y0, b) for a, b in pts], close=True)), amount=y1 - y0, dir=(0, 1, 0))
    for a, b in pts if relief else []:
        s += cyly(relief / 2, y0, y1, a, b)
    return s


def rbar(p, q, w, z):
    """A box from point p to point q."""
    a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
    return Pos((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (z[0] + z[1]) / 2) * Rot(0, 0, a) * Box(math.dist(p, q), w, z[1] - z[0])


def toward(a, b, r):
    t = r / math.dist(a, b)
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def union(solids):
    s = solids[0]
    if len(solids) > 1:
        s = s.fuse(*solids[1:])
    return s.clean()


def one(s, name):
    solids = sorted(s.solids(), key=lambda x: -x.volume)
    assert solids and (len(solids) == 1 or solids[1].volume < 0.01), f"{name}: {len(solids)} solids {[round(x.volume, 2) for x in solids[:6]]} {[tuple(round(v,1) for v in (x.center().X, x.center().Y, x.center().Z)) for x in solids[:6]]}"
    return solids[0]


def bed_chamfer(s, axis, value, c=0.4, name=""):
    """45 degree elephant-foot chamfer round the edges lying in the plane axis = value. All at once if it will go,
    else one face's outline at a time; faces that refuse are left and listed in BED_MISSED."""
    get = lambda v: getattr(v, "XYZ"[axis])
    on = lambda e: all(abs(get(v.center()) - value) < 1e-4 for v in e.vertices()) and abs(get(e.center()) - value) < 1e-4

    def attempt(shape, edges):
        try:
            out = shape.chamfer(c, None, edges)
            if out.is_valid and len(out.solids()) == 1:
                return out.solids()[0]
        except Exception:
            pass

    edges = [e for e in s.edges() if on(e)]
    if not edges:
        return s
    if (got := attempt(s, edges)) is not None:
        return got
    missed, done = 0, set()
    while True:
        faces = [f for f in s.faces() if abs(get(f.center()) - value) < 1e-4 and all(on(e) for e in f.edges())]
        todo = [(f, w) for f in faces for w in f.wires()
                if tuple(round(v, 2) for v in (w.center().X, w.center().Y, w.center().Z)) not in done]
        if not todo:
            break
        f, w = todo[0]
        done.add(tuple(round(v, 2) for v in (w.center().X, w.center().Y, w.center().Z)))
        if (got := attempt(s, w.edges())) is not None:
            s = got
        else:
            missed += 1
    if missed:
        BED_MISSED.append(f"{name}: {missed} outlines")
    return s


BED_MISSED = []


def seat_bore(d, z0, z1, xy, roof=(0, 1)):
    """A bore with a vertical (z) axis that prints lying down: 45 degree flanks and a flat roof toward `roof`."""
    r = d / 2
    a = math.atan2(roof[1], roof[0])
    pt = lambda u, v: (xy[0] + u * math.cos(a) - v * math.sin(a), xy[1] + u * math.sin(a) + v * math.cos(a))
    top = r + 0.1
    half = r * math.sqrt(2) - top                 # where the 45 degree lines meet the roof
    k = r / math.sqrt(2)
    return cyl(r, z0, z1, xy) + prism([pt(k, -k), pt(top, -half), pt(top, half), pt(k, k)], z0, z1)
