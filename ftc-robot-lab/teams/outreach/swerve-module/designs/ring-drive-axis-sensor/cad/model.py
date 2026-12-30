"""The ring-drive-axis-sensor swerve module, from the frame ledge it drops into to the wheel on the floor.

    python3 scripts/cad.py teams/outreach/swerve-module/designs/ring-drive-axis-sensor [--fast]

layout.py: every size and fit. printed.py: the printed parts. gears.py: involute teeth and the face gear.
This file: bought parts, fasteners, cables, poses. check_assembly.py and check_gears.py are run by hand.
Slow solids are cached outside the repo (CAD_CACHE)."""
import hashlib, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build123d import Location, Pos, Rot, Solid, Plane, Cylinder

import gears
import printed as P
from layout import *

_SRC = b"".join((HERE / f).read_bytes() for f in ("layout.py", "printed.py")) + (HERE.parents[2] / "cad/test-pieces/model.py").read_bytes()


def made(name, build):
    return gears.cached(name.replace(" ", "-"), hashlib.md5(_SRC).hexdigest(), build)


# ---------------------------------------------------------------- printed: name, builder, up, walls, infill, moves, material
PRINTED = [
    ("pod fork", P.fork, (0, -90, 0), 6, 100, "pod"),           # -x face on the bed
    ("fixed deck", P.deck, (180, 0, 0), 4, 100, None),
    ("sensor bridge", P.bridge, (180, 0, 0), 4, 60, None),
    ("wheel hub with crown", P.wheel_hub, (90, 0, 0), 4, 40, "wheel"),
    ("left wheel sleeve", lambda: P.sleeve(True), (90, 0, 0), 4, 100, "pod"),
    ("right wheel sleeve", lambda: P.sleeve(False), (-90, 0, 0), 4, 100, "pod"),
    ("crown pinion", P.crown_pinion, (0, 0, 0), 4, 100, "side"),
    ("pod pinion", P.pod_pinion, (180, 0, 0), 4, 100, "side"),
    ("ring gear", P.ring, (0, 0, 0), 4, 100, "ring"),           # 23T face on the bed; pause at 16.0
    ("spacer 1.2", lambda: P.spacer(1.2), (0, 0, 0), 4, 100, None),
    ("spacer 10", lambda: P.spacer(10.0), (0, 0, 0), 4, 100, None),
    ("jack spacer", P.jack_spacer, (0, 0, 0), 4, 100, None),
    ("neck clutch pulley 30T", P.clutch_pulley, (0, 0, 0), 4, 100, "clutch"),
    ("servo pulley 36T", P.servo_pulley, (0, 0, 0), 4, 100, "spul"),
    ("jack gear 19T", P.jack_gear, (0, 0, 0), 4, 100, "jack"),
    ("jack pulley 40T", P.jack_pulley, (180, 0, 0), 4, 100, "jack"),
    ("motor pulley 40T", P.motor_pulley, (180, 0, 0), 4, 100, "mpul"),
    ("TPU tyre", P.tyre, (90, 0, 0), 4, 20, "wheel"),
]
PARTS = []


def add(name, kind, solid, moves=None, **kw):
    PARTS.append(dict(name=name, kind=kind, solid=solid, **({"moves": moves} if moves else {}), **kw))


def bought(name, solid, part, moves=None, basis="sourced", **kw):
    add(name, "bought", solid.solids()[0] if len(solid.solids()) == 1 else one(solid, name), moves, part=part, basis=basis, **kw)


for _n, _b, _up, _w, _i, _g in PRINTED:
    add(_n, "printed", made(_n, _b), _g, material="TPU" if "TPU" in _n else "PETG", up=_up, walls=_w, infill=_i)


# ---------------------------------------------------------------- fasteners
def screw(seat, length, d=(0, 0, -1), head_d=5.5, head_h=3.0, dia=3.0):
    """Head's underside at `seat`, shank `length` along d."""
    back = tuple(-v for v in d)
    return (Solid.make_cylinder(head_d / 2, head_h, Plane(origin=seat, z_dir=back)) +
            Solid.make_cylinder(dia / 2, length + 0.01, Plane(origin=tuple(s - 0.01 * v for s, v in zip(seat, d)), z_dir=d)))


def insert(mouth, d):
    """Mouth end at `mouth`, goes in along d."""
    p = Plane(origin=mouth, z_dir=d)
    return (Solid.make_cylinder(INSERT_OD / 2, INSERT_L, p) - Solid.make_cylinder(1.5, INSERT_L, p))


M3 = "M3x%d-SHCS"
INS = "M3x5.7-insert"
# (name, seat, length, way the shank points, group)
SCREWS = {}


def add_screw(name, seat, length, d, moves=None):
    SCREWS[name] = (seat, length, d)
    bought(f"screw M3 x {length} {name}", screw(seat, length, d), M3 % length, moves)


INSERT_MOUTH, INSERT_DIR = {}, {}


def add_insert(name, mouth, d, moves=None):
    INSERT_MOUTH[name], INSERT_DIR[name] = mouth, d
    bought(f"insert {name}", insert(mouth, d), INS, moves)


# the screw across the axle's bore, past the axle's end: from below into the web
AXLE_XY = (AX, AX + AXLE_PIN_Y)
add_insert("axle", (*AXLE_XY, 21.5), (0, 0, 1), "pod")
add_screw("axle", (*AXLE_XY, 21.5), 12, (0, 0, 1), "pod")
# clutch pinch screw (the tested geometry)
bought("insert clamp", P.move_axis(T.pinch_insert()), INS, "clutch")
bought("screw M3 x 16 clamp", P.move_axis(T.pinch_screw()), M3 % 16, "clutch")
SCREWS["clamp"] = ((AX + T.SEAT_X, AX + T.CY, T.CZ), 16, (-1, 0, 0))
INSERT_MOUTH["clamp"], INSERT_DIR["clamp"] = (AX - math.sqrt(T.HUB_R ** 2 - T.CY ** 2), AX + T.CY, T.CZ), (1, 0, 0)
SET_L, SET_SEAT = 8, 2.5 + 8        # M3 x 8 stands on the flat: its head is 1.0 proud of the pocket floor, never on it
for _n, _xy, _z, _g in (("jack pulley", JACK, P.JP_SCREW_Z, "jack"), ("motor pulley", MOTOR, P.MP_SCREW_Z, "mpul")):
    add_insert(_n, (_xy[0] - P.R_SEAT, _xy[1], _z), (1, 0, 0), _g)
    add_screw(_n, (_xy[0] - SET_SEAT, _xy[1], _z), SET_L, (1, 0, 0), _g)
for _s, _dx in (("a", -22), ("b", 22)):
    add_insert(f"bridge {_s}", (AX + _dx, AX, NECK_TOP), (0, 0, -1))
    add_screw(f"bridge {_s}", (AX + _dx, AX, BAR_Z[1] - 4.5), 30, (0, 0, -1))
for _i, (_x, _y) in enumerate(FLANGE_SCREWS):
    add_insert(f"frame {_i}", (_x, _y, LEDGE_Z[1]), (0, 0, -1))
    add_screw(f"frame {_i}", (_x, _y, FLANGE_SEAT), 12, (0, 0, -1))
for _i, (_x, _y) in enumerate(SERVO_HOLES):
    add_screw(f"servo {_i}", (_x, _y, TAB + 2.8 + 0.5), 16, (0, 0, -1), "servo")
    bought(f"washer servo {_i}", tube(3.5, 1.6, TAB + 2.8, TAB + 3.3, (_x, _y)), "M3-washer", "servo", basis="assumed")
    bought(f"nylock servo {_i}", hexz(5.5, TAB - 12.5, TAB - 8.5, (_x, _y)) - cyl(1.5, 0, 200, (_x, _y)), "M3-nylock", "servo")
for _i, _deg in enumerate(MOTOR_SCREW_DEG):
    _a = math.radians(_deg)
    add_screw(f"motor {_i}", (MOTOR[0] + 16 * math.cos(_a), MOTOR[1] + 16 * math.sin(_a), TOP), 8, (0, 0, -1), "motor")

# ---------------------------------------------------------------- motor (vendor drawing and model, dimensions.csv)
MOTOR_BOTTOM = FACE - (74.1 + 32.25 - 6)          # measured: top of the output to the can's front, plus the can
SET_DEG = 240.0                                    # the boss's set screw, onto a flat of the shaft
_m = hexz(38.0, MOTOR_BOTTOM, FACE, MOTOR, turn=MOTOR_ROT)
_m += cyl(38.8 / 2, MOTOR_BOTTOM, MOTOR_BOTTOM + 8, MOTOR)       # end cap; its length is assumed
_m += cyl(11.0, FACE, FACE + 6, MOTOR)
_m -= cyl(4.5, FACE + 4, FACE + 7, MOTOR)
_m -= cyl(2.95, FACE - 4.2, FACE + 4.01, MOTOR)     # the output's hex socket, drawn round: it turns, the rest doesn't
for k in range(6):
    for _r, _deg, _deep in ((16, 45 + 60 * k, 7), (8, 15 + 60 * k, 10)):
        _m -= cyl(1.5, FACE - _deep, FACE + 0.01, (MOTOR[0] + _r * math.cos(math.radians(_deg)), MOTOR[1] + _r * math.sin(math.radians(_deg))))
_sd = (math.cos(math.radians(SET_DEG)), math.sin(math.radians(SET_DEG)), 0)
_m -= tube(9.0, 2.4, FACE + 0.2, FACE + 3.2, MOTOR)  # where the set screw turns with the output
_m -= Solid.make_cylinder(1.6, 4.0, Plane(origin=(MOTOR[0] + 8.5 * _sd[0], MOTOR[1] + 8.5 * _sd[1], FACE + 1.7), z_dir=_sd))  # key hole
bought("HD Hex with 4:1 cartridge", _m, "REV-41-1600", "motor")
bought("motor set screw", Solid.make_cylinder(1.5, 6.0, Plane(origin=(MOTOR[0] + 2.5 * _sd[0], MOTOR[1] + 2.5 * _sd[1], FACE + 1.7), z_dir=_sd)),
       "REV-41-1600 (comes with it)", "motor", basis="assumed")

# ---------------------------------------------------------------- servo (MG995: horn measured, case from the coach's CAD)
_sx, _sy = SERVO
_case_top = TAB + 10.3
_s = block((_sx - 9.85, _sx + 9.85), SERVO_BODY_Y, (_case_top - 43, _case_top))
_ears = block((_sx - 9.85, _sx + 9.85), (SERVO_MID - 27, SERVO_MID + 27), (TAB, TAB + 2.8))
for x in (_sx - 5, _sx + 5):
    for y in (SERVO_MID - 24.75, SERVO_MID + 24.75):
        _ears -= cyl(2.25, TAB - 1, TAB + 4, (x, y))
_s += _ears
bought("MG995 servo", _s, "MG995-360", "servo", basis="assumed")
_h = cyl(3.0, _case_top + 0.01, HORN - HORN_T + 0.01, SERVO) + tube(4.5, 3.0, HORN - HORN_T - 4.6, HORN - HORN_T + 0.01, SERVO)
_h += cyl(HORN_D / 2, HORN - HORN_T, HORN, SERVO)
_h -= cyl(1.5, HORN - 8, HORN + 1, SERVO)
HORN_SCREWS = [(_sx + HORN_PCD / 2 * math.cos(math.radians(45 + 90 * i)), _sy + HORN_PCD / 2 * math.sin(math.radians(45 + 90 * i))) for i in range(4)]
for x, y in HORN_SCREWS:
    _h -= cyl(HORN_HOLE / 2, HORN - 3, HORN + 1, (x, y))
bought("servo horn and spline", _h, "MG995-360 horn", "spul")
for _i, (x, y) in enumerate(HORN_SCREWS):
    bought(f"horn screw {_i}", screw((x, y, HORN + 9), 11.5, head_d=5.0, head_h=2.0, dia=2.03), "MG995 horn screw", "spul", basis="assumed")
bought("horn centre screw", screw((_sx, _sy, HORN), 6, head_d=5.5, head_h=3.0), "MG995 centre screw", "spul", basis="assumed")

# ---------------------------------------------------------------- bearings, shafts, sensor, magnet
def b608_z(z0, xy):
    s = tube(11, 4, z0, z0 + 7, xy)
    s -= cone(4.3, 4.0, z0, z0 + 0.3, xy) + cone(4.0, 4.3, z0 + 6.7, z0 + 7, xy)
    return s


def b608_y(y0):
    return Pos(AX, AX + y0, Z0) * Rot(-90, 0, 0) * b608_z(0, (0, 0))


bought("608 bearing side A", b608_z(60.0, C), "608-2RS", "pod")
bought("608 bearing side B", b608_z(52.0, C), "608-2RS", "pod")
bought("608 bearing wheel left", b608_y(HUB_Y0) & union([    # its 0.3 corner chamfer (assumed) sits on the hub's cone
    cyly(11.0, AX + HUB_Y0 - 1, AX + HUB_Y0 + 6.71, AX, Z0),
    Solid.make_cone(11.0, 10.7, 0.3, Plane(origin=(AX, AX + HUB_Y0 + 6.7, Z0), z_dir=(0, 1, 0)))]), "608-2RS", "wheel")
bought("608 bearing wheel right", b608_y(HUB_Y1 - 7), "608-2RS", "wheel")
bought("608 bearing jack lower", b608_z(89.0, JACK), "608-2RS")
bought("608 bearing jack upper", b608_z(118.0, JACK), "608-2RS")
for _n, _z, _g in (("ring", Z_RING, "ring"), ("neck lower", Z_LOW, None), ("neck upper", Z_UP, None)):
    _b = P.move_axis(T.brg6003(_z))
    if _n == "neck upper":                        # its outer ring's 0.3 corner chamfer (assumed): it sits on the cone
        _b &= union([cone(17.2, 17.5, _z - 0.01, _z + 0.3, A), cyl(17.5, _z + 0.29, _z + 20, A)])
    bought(f"6003 bearing {_n}", _b, "6003-2RS", _g)

SHAFTS = {"jack": 68.5, "side": 27.0, "core": 45.0, "axle": round(AXLE_Y[1] - AXLE_Y[0], 1), "motor": 19.0}

bought("shaft neck core 45", P.move_axis(Rot(0, 0, 30) * T.core()), "REV-41-1347", "pod")
bought("shaft side 27", hexz(5.0, 44.0, 44.0 + SHAFTS["side"], C), "REV-41-1347", "side")
bought("shaft wheel axle 41.2", hexy(5.0, AX + AXLE_Y[0], AX + AXLE_Y[1], AX, Z0), "REV-41-1347", "pod")
bought("shaft jack 68.5", hexz(5.0, 75.75, 75.75 + SHAFTS["jack"], JACK, turn=30), "REV-41-1347", "jack")
bought("shaft motor 19", hexz(5.0, FACE, FACE + SHAFTS["motor"], MOTOR, turn=30), "REV-41-1347", "mpul")
bought("magnet 6 x 2.5", P.move_axis(T.magnet()), "magnet-6x2.5", "pod")
_pcb = block((AX - BOARD[0] / 2, AX + BOARD[0] / 2), (AX - BOARD[1] / 2, AX + BOARD[1] / 2), PCB)
for x in (-HOLES, HOLES):
    for y in (-HOLES, HOLES):
        _pcb -= cyl(1.8, 100, 150, (AX + x, AX + y))
_pcb += block((AX - 2.5, AX + 2.5), (AX - 2.5, AX + 2.5), (BZ, PCB[0] + 0.01))
bought("AS5600 board", _pcb, "AS5600-board-23x23", basis="assumed")


# ---------------------------------------------------------------- belts (the teeth in the grooves aren't drawn)
def hull(pts):
    pts = sorted(set(pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def belt(c1, r1, c2, r2, z):
    ring = lambda c, r: [(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))) for a in range(0, 360, 3)]
    out = prism(hull(ring(c1, r1 + T.BELT_BACK) + ring(c2, r2 + T.BELT_BACK)), z - 3, z + 3)
    return out - prism(hull(ring(c1, r1 + 0.03) + ring(c2, r2 + 0.03)), z - 4, z + 4)


R30 = T.ROD
SLIDE = {"short": ((U_MOTOR[0] * (CD_DRIVE - DRIVE_TRAVEL[0]), U_MOTOR[1] * (CD_DRIVE - DRIVE_TRAVEL[0])), (STEER_TRAVEL[0] - CD_STEER, 0)),
         "long": ((U_MOTOR[0] * (CD_DRIVE - DRIVE_TRAVEL[1]), U_MOTOR[1] * (CD_DRIVE - DRIVE_TRAVEL[1])), (STEER_TRAVEL[1] - CD_STEER, 0))}

# ---------------------------------------------------------------- cables and plugs
ME = MOTOR_BOTTOM - 15                             # under the motor's plugs
for _n, _dy in (("power", 13.5), ("encoder", -13.5)):
    add(f"plug motor {_n}", "bought", block((MOTOR[0] - 4.5, MOTOR[0] + 4.5), (MOTOR[1] + _dy - 4.5, MOTOR[1] + _dy + 4.5), (ME, MOTOR_BOTTOM)),
        "motor", part="REV-cables", basis="assumed")


def run(*boxes):
    return one(union([block(*b) for b in boxes]), "cable")


# motor leads: from the plugs under the can to its +x face, up it, through the plate's notch (zip ties: round the can, and
# through the tab). Servo lead: out of the case's end and up beside column 1's second half.
bought("cable motor power", run(((81.0, 99.9), (89.8, 94.3), (ME, ME + 2.5)), ((97.5, 99.9), (69.0, 94.3), (ME, ME + 2.5)),
                                  ((97.5, 99.9), (69.0, 73.5), (ME, TOP))), "REV-cables", basis="assumed")
bought("cable encoder", run(((81.0, 99.9), (62.8, 67.3), (ME + 3, ME + 5.5)), ((97.5, 99.9), (62.8, 68.5), (ME + 3, ME + 5.5)),
                              ((97.5, 99.9), (64.0, 68.5), (ME + 3, TOP))), "REV-cables", basis="assumed")
_sl = SERVO_BODY_Y[1]
bought("cable servo lead", run(((90.0, 94.0), (_sl, _sl + 3.5), (72, 76)), ((90.0, 99.9), (_sl, _sl + 3.5), (72, 76)),
                                 ((97.75, 99.9), (30.0, _sl + 3.5), (72, 76)), ((97.75, 99.9), (30.0, 34.0), (72, TOP))),
       "MG995-360 lead", basis="assumed")
bought("plug sensor", block((AX - 4, AX + 4), (AX - BOARD[1] / 2 - 15, AX - BOARD[1] / 2), (134.9, 137.9)), "REV-cables", basis="assumed")
bought("cable sensor", run(((AX + 3.9, AX + 10), (11.3, 15.0), (134.9, 137.9)), ((AX + 7, AX + 10), (11.3, 15.0), (125.3, 137.9)),
                             ((AX + 7, 99.9), (11.2, 15.1), (125.3, 129.3))), "REV-cables", basis="assumed")

# ---------------------------------------------------------------- frame (field: not designed; the smallest ledge)
for _i in range(4):
    add(f"frame ledge {_i}", "field", made(f"ledge {_i}", lambda i=_i: P.ledge(i)))


# ---------------------------------------------------------------- poses
def turn(at, axis, deg):
    rot = {"x": (deg, 0, 0), "y": (0, deg, 0), "z": (0, 0, deg)}[axis]
    return Location(at) * Location((0, 0, 0), rot) * Location(tuple(-v for v in at))


def pose(theta=0.0, drive=0.0, slip=0.0, slide=None):
    """theta: pod's angle. drive: motor's angle. slip: clutch pulley turned on the neck. All in degrees.
    The ring turns with the jackshaft's gear; the pod's pinions and wheel turn as the ring and pod demand."""
    ring = -drive * JACK_T / UP_T
    pin = -(RING_T / POD_T) * (ring - theta)                  # side shaft, against the pod
    wheel = pin * CP_T / CROWN_T                              # about +y of the pod
    pod = turn((AX, AX, 0), "z", theta)
    mo, so = SLIDE[slide] if slide else ((0, 0), (0, 0))
    mm, sm = Location((*mo, 0)), Location((*so, 0))
    neck = theta + slip
    return {"pod": pod, "wheel": pod * turn((AX, AX, Z0), "y", wheel), "side": pod * turn((*C, 0), "z", pin),
            "ring": turn((*A, 0), "z", ring), "jack": turn((*JACK, 0), "z", drive),
            "motor": mm, "mpul": mm * turn((*MOTOR, 0), "z", drive),
            "clutch": turn((*A, 0), "z", neck), "servo": sm, "spul": sm * turn((*SERVO, 0), "z", neck * NECK_T / SRV_T)}


POSES = {"home": pose()}
for _k in (1,):
    POSES[f"drive {_k} third of a jack tooth"] = pose(drive=_k * 360 / JACK_T / 3)
for _a in range(45, 360, 45):
    POSES[f"pod {_a:03d}"] = pose(theta=_a)
POSES["clutch slipped 30"] = pose(slip=30)
POSES["clutch slipped 180"] = pose(slip=180)
POSES["belts short"] = pose(slide="short")
POSES["belts long"] = pose(slide="long")
_nominal = [n for n in POSES if not n.startswith("belts")]
for _tag, _poses in ((None, _nominal), ("short", ["belts short"]), ("long", ["belts long"])):
    mo, so = SLIDE[_tag] if _tag else ((0, 0), (0, 0))
    bought(f"GT2 200 belt{' ' + _tag if _tag else ''}", belt((MOTOR[0] + mo[0], MOTOR[1] + mo[1]), P.R40, JACK, P.R40, BELT_Z),
           "GT2-200-6", basis="computed", poses=_poses)
    bought(f"GT2 160 belt{' ' + _tag if _tag else ''}", belt(A, R30, (SERVO[0] + so[0], SERVO[1] + so[1]), P.R36, 124.5),
           "GT2-160-6", basis="computed", poses=_poses)

# ---------------------------------------------------------------- allowed overlaps, each for its reason
_HOSTS = {"axle": "pod fork", "clamp": "neck clutch pulley 30T", "jack pulley": "jack pulley 40T", "motor pulley": "motor pulley 40T",
          "bridge a": "fixed deck", "bridge b": "fixed deck",
          **{f"frame {i}": f"frame ledge {i}" for i in range(4)}}
OK = [(f"insert {n}", h, "heat-set insert melted into its 4.2 hole") for n, h in _HOSTS.items()]
OK += [("servo pulley 36T", "horn screw *", "clear in the pulley, the line is for the thread"),
       ("servo horn and spline", "horn screw *", "self-tapper cuts its thread in the horn's 1.8 hole"),
       ("TPU tyre", "wheel hub with crown", "TPU stretched 0.4 on the hub"),
       ("cable *", "plug *", "the cable leaves its plug"), ("cable servo lead", "MG995 servo", "the lead comes out of the case")]


if __name__ == "__main__":                        # after scripts/cad.py: the two spare sleeves that move the wheel 0.2
    from build123d import export_stl
    for t in (0.9, 1.3):
        s = Rot(-90, 0, 0) * P.sleeve(False, t)
        b = s.bounding_box()
        export_stl(Pos(0, 0, -b.min.Z) * s, str(HERE / "print" / f"spare-sleeve-{t}.stl"), tolerance=0.02)
        print(f"print/spare-sleeve-{t}.stl")
