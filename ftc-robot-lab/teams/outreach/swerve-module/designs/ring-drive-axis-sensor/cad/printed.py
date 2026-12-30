"""The 17 printed parts and the frame ledge (a field part), each where it sits on the robot at the home pose
(wheel pointing along +x, module's own axes)."""
import math

from build123d import Plane, Polyline, Pos, Rot, Solid, extrude, make_face

import gears
from layout import *

AXIS_Y = lambda pts: T.revolve_z(pts)      # profile (r, z) turned about z


def about_y(pts):
    """Profile (radius, y from the steering axis) turned about the wheel's axle."""
    return Pos(AX, AX, Z0) * Rot(-90, 0, 0) * T.revolve_z(pts)


def move_axis(s):
    return Pos(AX, AX, 0) * s


# ------------------------------------------------------------------ GT2 pulleys (the tested groove, any tooth count)
def gt2(teeth, radius=None, sx=1.0, sd=1.0, phase=0.0):
    ro = radius or teeth * T.PITCH / (2 * math.pi) - T.PLD
    pts = []
    for i in range(teeth):
        a = math.radians(phase + i * 360 / teeth)
        half = math.asin(0.747183 * sx / ro)
        for x, d in T.GROOVE:
            pts.append(T._rot(math.sqrt(ro ** 2 - (x * sx) ** 2) - d * sd, x * sx, a))
        end, nxt = a + half, a + 2 * math.pi / teeth - half
        for k in range(1, 4):
            b = end + (nxt - end) * k / 4
            pts.append((ro * math.cos(b), ro * math.sin(b)))
    return pts


def toothed(teeth, xy, z0, z1):
    return prism([(xy[0] + x, xy[1] + y) for x, y in gt2(teeth)], z0, z1)


R40 = 40 * T.PITCH / (2 * math.pi) - T.PLD
R36 = 36 * T.PITCH / (2 * math.pi) - T.PLD


# ================================================================ pod
GROOVE_W = 3.6                          # the pinch screw's groove (test piece 3.1: it had 0.05 a side)
GZ0, GZ1 = T.CZ - GROOVE_W / 2, T.CZ + GROOVE_W / 2


def neck():
    """The tested neck (test piece 1's profile and core bore), turned a quarter so that its print flat faces -x,
    the fork's bed side. The only change is the groove's width."""
    z = T
    prof = [(0, 62), (8.5, 62), (8.5, 65), (z.FOOT_R, 66.5), (z.FOOT_R, 67.6), (z.LOW_R, 68.35), (z.LOW_R, z.SEAT_Z0),
            (z.NECK_R, z.SEAT_Z1), (z.NECK_R, NECK_TOP), (z.TIP_R, NECK_TOP), (z.TIP_R, GZ0),
            (z.GROOVE_R, GZ0), (z.GROOVE_R, GZ1), (z.TIP_R, GZ1), (z.TIP_R, z.TIP_Z - 0.5),
            (z.TIP_R - 0.5, z.TIP_Z), (0, z.TIP_Z)]
    n = z.revolve_z(prof)
    n -= block((-30, z.FLAT_Y), (-20, 20), (z.SEAT_Z1, NECK_TOP))        # the print flat
    return move_axis(n)


def prism_x_z(pts, y0, y1):
    """A profile (x from the steering axis, z) run along y."""
    return extrude(make_face(Polyline(*[(AX + x, y0, z) for x, z in pts], close=True)), amount=y1 - y0, dir=(0, 1, 0))


def fork():
    """Printed on its -x side (x = AX - FK_X): the layers are normal to x. Both arms stand on the bed."""
    bore_d = 22 + SEAT_ADD
    rs = bore_d / 2
    ow = rs + 1.2                                   # wall round the side shaft's bearings
    d = DECK_Z
    box = lambda x, y, z: block((AX + x[0], AX + x[1]), (AX + y[0], AX + y[1]), z)
    face, left = FK_FACE_R, FK_FACE_L
    X = -FK_X
    parts = [
        box((X, 17.5), (-25, 12), d),
        box((11, 17.3), (12, 31.0), d), box((X, -11), (12, 26.8), d), box((-17.3, -11), (12, 31.0), d),
        box((-ow, ow), (11, E), d), cyl(ow, d[0], d[1], C),
        # the deck widened beside the neck, and a deep rib each side from arm to arm, clear of the wheel
        box((X, 27), (-18, 18), d), box((17.3, 22), (-25, 25), d),
        prism_x_z([(X, 52), (-21.5, 52), (-17, 56.5), (-17, 61.1), (X, 61.1)], AX - 18, AX + 20),
        prism_x_z([(16, 61.1), (27, 61.1), (27, 51), (26, 51)], AX - 18, AX + 20),
        box((13.9, 26), (-25, left), (52, d[0] + 0.1)), box((19.4, 26), (face, 25), (52, d[0] + 0.1)),
        # bearing B's pocket: sides and a closed back, so the outer race is held all round
        box((-ow, ow), (face, E), (52, d[0] + 0.1)), cyl(ow, 52, d[0] + 0.1, C),
        box((X, -12), (face, 27), (31, d[0] + 0.1)), box((12, 19.5), (face, 27), (31, d[0] + 0.1)),
        box((X, 14), (-25, left), (22, d[0] + 0.1)),
        box((X, 19.5), (face, 27), (21.5, 39)),                 # the web over the axle
        cyl(3.0, 38.9, 42.7, C),
        neck(),
    ]
    for x in ((X, -12), (12, 17.3)):
        parts.append(prism_x([(AX + face + 0.1, 61.1), (AX + face - 2.0, 61.1), (AX + face + 0.1, 59.0)], AX + x[0], AX + x[1]))
    s = union(parts)
    # side shaft bearings: A from above into the deck, B from below-then-up under the lip
    s -= seat_bore(bore_d, 60, 71, C, roof=(1, 0))
    s -= seat_bore(bore_d, 51.9, 59, C, roof=(1, 0))
    s -= cyl(9.5, 58.9, 60.1, C)                    # the lip between them
    s -= cyl(rs, 40, 52.01, C) - cyl(3.0, 30, 43, C)   # nothing of the pocket below B
    # the ring round bearing B stops short of the wheel
    s -= block((AX - ow - 1, AX + ow + 1), (AX + 8, AX + 13.1), (45, 60.5))
    # neck: core glued in from below, magnet in the tip
    s -= hexz(HEX_PRESS, 60.0, T.CORE_Z1, A, turn=30, relief=HEX_RELIEF)
    s -= cyl(MAG_POCKET / 2, T.MAG_Z0, T.TIP_Z + 1, A)
    # axle: blind socket in the left arm with a push-out hole behind it, through bore in the right web
    s -= hexy(HEX_FIT, AX + AXLE_Y[0] - 0.15, AX + left + 0.1, AX, Z0, relief=HEX_RELIEF)
    s -= cyly(1.6, AX - 26, AX + AXLE_Y[0], AX, Z0)
    s -= hexy(HEX_FIT, AX + face - 0.1, AX + 30, AX, Z0, relief=HEX_RELIEF)
    # the screw across the bore past the axle's end: insert from below, its tip in a blind hole above the bore
    s -= cyl(INSERT_D / 2, 20, 27.6, (AX, AX + AXLE_PIN_Y))
    s -= cone(INSERT_D / 2 + 0.3, INSERT_D / 2, 21.5, 21.8, (AX, AX + AXLE_PIN_Y))
    s -= cyl(M3_CLEAR / 2, 27.5, 34.8, (AX, AX + AXLE_PIN_Y))
    s -= tube(19.5, T.FOOT_R, d[1] - 0.25, d[1] + 0.01, A)    # under the ring's floor, for its drop and tilt on the lip
    s = one(s, "fork")
    return bed_chamfer(s, 0, AX - FK_X, 0.4, "pod fork")


def clutch_pulley():
    # relieved over the upper 6003's seals: only the inner ring carries it
    return one(move_axis(T.clutch_pulley() - tube(13.6, 11.3, NECK_TOP - 1, NECK_TOP + 0.4)), "clutch pulley")


def spacer(length):
    return move_axis(T.spacer(length))


# ================================================================ wheel
CROWN = gears.Crown(CP_T, CROWN_T, MOD, X_CP, BL_CROWN, (13.0, 20.6), CROWN_RHO, YC + MOD, 12.3)


def crown():
    key = (CP_T, CROWN_T, MOD, X_CP, BL_CROWN, CROWN_RHO, YC, E, AX, Z0, CROWN.n_rho)
    return gears.cached("crown", key, lambda: CROWN.solid(E, (AX, AX, Z0)))


HUB_R = 26.0
KEYS, KEY_W, KEY_H = 8, 3.0, 1.0


def _keys(r_in, grow=0.0):
    out = []
    for k in range(KEYS):
        a = 360 * k / KEYS + 22.5
        out.append(Pos(AX, AX, Z0) * Rot(0, a, 0) * block((-KEY_W / 2 - grow, KEY_W / 2 + grow),
                                                           (-WHEEL_W / 2, WHEEL_W / 2 - 2 + grow),
                                                           (r_in - 0.5, r_in + KEY_H + grow)))
    return out


def wheel_hub():
    seat = (22 + SEAT_ADD) / 2
    body = about_y([(9.5, HUB_Y0), (HUB_R, HUB_Y0), (HUB_R, 12.5), (12.7, 12.5), (12.7, HUB_Y1), (9.5, HUB_Y1)])
    s = union([body, crown()] + _keys(HUB_R))
    s -= cyly(seat, AX + HUB_Y0 - 1, AX + HUB_Y0 + 6.62, AX, Z0)
    # 45 degrees under the bed side's seat, no flat ceiling: the bearing's 0.3 corner chamfer (assumed) lands on it
    s -= Solid.make_cone(seat, 9.5, seat - 9.5, Plane(origin=(AX, AX + HUB_Y0 + 6.62, Z0), z_dir=(0, 1, 0)))
    s -= cyly(seat, AX + HUB_Y1 - 7, AX + HUB_Y1 + 1, AX, Z0)
    s -= cyly(9.5, AX + HUB_Y0 + 8.0, AX + HUB_Y1 - 6.5, AX, Z0)
    for y, up in ((HUB_Y0, 1), (HUB_Y1, -1)):                     # lead-in on both seats
        s -= Solid.make_cone(seat + 0.4, seat, 0.4, Plane(origin=(AX, AX + y, Z0), z_dir=(0, up, 0)))
    s = one(s, "wheel hub")
    return bed_chamfer(s, 1, AX + HUB_Y0, 0.4, "wheel hub")


def tyre():
    ri = HUB_R - TYRE_STRETCH / 2
    s = about_y([(ri, -12.5), (29.2, -12.5), (30, -11.7), (30, 11.7), (29.2, 12.5), (ri, 12.5)])
    for k in _keys(ri, 0.1):
        s -= k
    for i in range(24):                                           # tread: shallow grooves across
        s -= Pos(AX, AX, Z0) * Rot(0, 15 * i + 7.5, 0) * block((-1.0, 1.0), (-13, 13), (29.2, 31))
    return one(s, "tyre")


def sleeve(left, t=SLEEVE_T):
    """Flange (thickness t, against the fork arm) and journal through the bearing. The same part both sides;
    other t's (0.9, 1.3) move the wheel along the axle to set the crown's mesh."""
    y, d = (HUB_Y0, 1) if left else (HUB_Y1, -1)
    at = lambda u: y + d * u                                      # u: in from the bearing's outer face
    prof = [(0, at(-t)), (5.5, at(-t)), (5.5, at(0)), (STUB_D / 2, at(0)), (STUB_D / 2, at(6.6)),
            (STUB_D / 2 - 0.4, at(7.0)), (0, at(7.0))]
    s = about_y(prof if left else prof[::-1]) - cyly(SLEEVE_BORE / 2, AX - 25, AX + 25, AX, Z0)
    return one(s, "sleeve")


# ================================================================ side shaft gears
POD_PHASE = 270 + 180 / POD_T          # a space toward the ring's axis
RING23_PHASE = 90.0
CP_PHASE = 270.0                       # a tooth into the crown
CP_DEEP = X_CP * MOD
RING34_PHASE = JACK_DIR
JACK_PHASE = JACK_DIR + 180 + 180 / JACK_T


def gear(z, x, thin, z0, z1, phase, xy, foot="bottom", deep=0.0):
    s = gears.spur(z, MOD, x, thin, z0, z1, phase, foot, deep)
    return Pos(xy[0], xy[1], 0) * s


def crown_pinion():
    # the shift mustn't raise the root: the crown's tips need their 0.3 under it
    s = union([gear(CP_T, X_CP, 0.0, 43.0, 50.6, CP_PHASE, C, deep=CP_DEEP), cyl(5.5, 50.5, 51.8, C)])
    s -= hexz(HEX_FIT, 44.0, 53, C, relief=HEX_RELIEF)
    s -= cone(3.4, 2.9, 51.3, 51.8, C)
    return one(s, "crown pinion")


PP_TOP = 71.0                           # design 72: 1.25 under the ring's 34T floor, for its drop and tilt


def pod_pinion():
    s = union([gear(POD_T, X_POD, BL_RING_POD / 2, 67.5, PP_TOP, POD_PHASE, C, "top"), cyl(5.5, 67.0, 67.6, C),
               cyl(STUB_D / 2, 52.5, 67.1, C), cone(STUB_D / 2 - 0.5, STUB_D / 2, 52.0, 52.5, C)])
    s -= hexz(HEX_FIT, 50, 71.5, C, relief=HEX_RELIEF)
    return one(s, "pod pinion")


# ================================================================ ring
RING_LIP = (83.45, 83.9)               # 0.2 over the 6003 that is dropped in at the pause, 0.55 under the deck


def ring():
    """Printed teeth down. The 34T teeth start on a 45 degree chamfer, so support touches only the floor's flat."""
    low = gear(RING_T, X_RING, BL_RING_POD / 2, 67.5, 72.35, RING23_PHASE, A, "bottom")
    r0 = MOD * (UP_T / 2 - 1.25)               # the 34T root
    up = gear(UP_T, 0.0, BL_JACK_RING / 2, 72.25, RING_LIP[1], RING34_PHASE, A, None)
    up &= move_axis(T.revolve_z([(0, 72.25), (r0, 72.25), (r0 + 3.0, 75.25), (r0 + 3.0, RING_LIP[1] - 0.4),
                                  (r0 + 2.6, RING_LIP[1]), (0, RING_LIP[1])]))
    s = union([low, one(up, "ring teeth")])
    s -= cyl(11.0, 60, 72.85, A)
    s -= cyl(31.0 / 2, 72.84, Z_RING + 0.01, A)
    s -= cyl((35 + SEAT_ADD) / 2, Z_RING, RING_LIP[0], A)
    s -= cyl(32.5 / 2, RING_LIP[0] - 0.1, 90, A)
    s -= cone(11.4, 11.0, 67.5, 67.9, A)
    return one(s, "ring")


# ================================================================ jackshaft and motor pulley
R_HUB, R_SEAT = 10.5, 9.5              # pulley boss, and the floor its set screw's head would seat on


def radial_screw(s, xy, z):
    """Insert hole for a set screw from -x into a hex bore, its mouth on a flat at R_SEAT."""
    s -= block((xy[0] - 16, xy[0] - R_SEAT), (xy[1] - 3.2, xy[1] + 3.2), (z - 3.2, z + 3.2))
    s -= cylx(INSERT_D / 2, xy[0] - R_SEAT - 0.5, xy[0] - 2.0, xy[1], z)
    s -= Solid.make_cone(INSERT_D / 2 + 0.3, INSERT_D / 2, 0.3, Plane(origin=(xy[0] - R_SEAT, xy[1], z), x_dir=(0, 1, 0), z_dir=(1, 0, 0)))
    return s


BARB = 4.35                            # over the lower 608's 8 bore; the shaft inside stops the fingers closing


def jack_gear():
    """Held down by three barbed fingers over the lower bearing's inner ring, up by the shaft's end. No screw."""
    s = union([gear(JACK_T, 0.0, BL_JACK_RING / 2, 74.25, 82.25, JACK_PHASE, JACK), cyl(9.0, 82.2, 88.6, JACK),
               cyl(5.5, 88.5, 89.0, JACK), cyl(STUB_D / 2, 88.9, 96.2, JACK),
               cyl(BARB, 96.1, 96.51, JACK), cone(BARB, 3.55, 96.5, 97.3, JACK)])
    s -= hexz(HEX_FIT, 75.75, 99, JACK, turn=30, relief=HEX_RELIEF)       # blind below: the shaft's end stop
    for k in range(3):
        a = 30 + 120 * k
        s -= Pos(JACK[0], JACK[1], 0) * Rot(0, 0, a) * block((0, 6), (-0.5, 0.5), (89.3, 99))
    return one(s, "jack gear")


def jack_spacer():
    """Between the two jack bearings' outer rings: the upper one stands on it, the lower one on the deck's lip."""
    return one(tube(10.95, 9.5, 96.0, 118.0, JACK), "jack spacer")


JP_SCREW_Z, MP_SCREW_Z = 132.8, 135.4


def cap40(xy):
    return union([cyl(13.5, TEETH40[1] - 0.01, TEETH40[1] + 0.6, xy), cone(13.5, 13.1, TEETH40[1] + 0.6, TEETH40[1] + 1.0, xy)])


def jack_pulley():
    flange = union([cone(R_HUB, 13.5, 135.5, 137.0, JACK), cone(13.5, 12.4, 137.0, TEETH40[0] + 0.1, JACK)])
    s = union([cyl(STUB_D / 2, 118.5, 125.2, JACK), cone(STUB_D / 2 - 0.5, STUB_D / 2, 118.0, 118.5, JACK),
               cyl(5.5, 125.05, 125.6, JACK), cyl(R_HUB, 125.5, TEETH40[0] + 0.01, JACK), flange,
               toothed(40, JACK, TEETH40[0], TEETH40[1]), cap40(JACK)])
    s -= hexz(HEX_FIT, 110, TEETH40[1], JACK, turn=30, relief=HEX_RELIEF)
    s = radial_screw(s, JACK, JP_SCREW_Z)
    return one(s, "jack pulley")


def motor_pulley():
    s = union([cyl(R_HUB, 131.9, TEETH40[0] + 0.01, MOTOR), toothed(40, MOTOR, TEETH40[0], TEETH40[1]), cap40(MOTOR)])
    s -= hexz(HEX_FIT, 130, TEETH40[1], MOTOR, turn=30, relief=HEX_RELIEF)
    s = radial_screw(s, MOTOR, MP_SCREW_Z)
    return one(s, "motor pulley")


# ================================================================ servo pulley
def servo_pulley():
    # the first 0.4 (on the bed) is a little smaller, against elephant foot
    loft = gears.BRepOffsetAPI_ThruSections(True, True)
    for dz, pts in ((0.0, gt2(36, R36 - 0.15, sx=1.12, sd=1.0)), (0.4, gt2(36))):
        loft.AddWire(gears.poly_wire([(SERVO[0] + x, SERVO[1] + y, HORN + dz) for x, y in pts]))
    loft.Build()
    s = union([Solid(loft.Shape()), toothed(36, SERVO, HORN + 0.4, HORN + 9.0)])
    s -= cyl(3.5, HORN - 1, HORN + 10, SERVO)                      # horn centre screw and its driver
    for i in range(4):
        a = math.radians(45 + 90 * i)
        xy = (SERVO[0] + HORN_PCD / 2 * math.cos(a), SERVO[1] + HORN_PCD / 2 * math.sin(a))
        s -= cyl(1.2, HORN - 1, HORN + 10, xy)                     # 2.4 clearance for the horn's self-tappers
    return one(s, "servo pulley")


# ================================================================ sensor bridge
PEG_D, PEG_DY = 3.0, 5.8               # locating pegs under the posts, beside the screws
FINGER_X = (BOARD[0] / 2 + 0.15, BOARD[0] / 2 + 1.35)     # snap fingers at the board's two x edges
BOARD_PINS = ((-HOLES, -HOLES), (HOLES, HOLES))


def bridge():
    """Located on the deck by a peg under each post (round hole and slot); the board by two pins, held by two
    snap fingers. No screw in the board."""
    posts = [block((AX + dx - 4, AX + dx + 4), (AX - 4, AX + 8), (NECK_TOP, BAR_Z[0] + 0.1)) for dx in (-22, 22)]
    pegs = [union([cyl(PEG_D / 2, NECK_TOP - 1.6, NECK_TOP + 0.1, (AX + dx, AX + PEG_DY)),
                   cone(PEG_D / 2 - 0.4, PEG_D / 2, NECK_TOP - 2.0, NECK_TOP - 1.6, (AX + dx, AX + PEG_DY))]) for dx in (-22, 22)]
    bar = block((AX - 26, AX + 26), (AX - 11, AX + 11), BAR_Z)
    pins = [union([cyl(PIN_D / 2, PCB[0] + 0.3, BAR_Z[0] + 0.1, (AX + dx, AX + dy)),
                   cone(PIN_D / 2 - 0.4, PIN_D / 2, PCB[0] - 0.1, PCB[0] + 0.3, (AX + dx, AX + dy))]) for dx, dy in BOARD_PINS]
    g = []                                  # 45 degree gussets post to bar, outside the pulley
    for sx in (-1, 1):
        x = AX + sx * 18
        g.append(extrude(make_face(Polyline((x + sx * 0.1, AX - 4, BAR_Z[0] + 0.1), (x - sx * 3, AX - 4, BAR_Z[0] + 0.1),
                                            (x + sx * 0.1, AX - 4, BAR_Z[0] - 3), close=True)), amount=8, dir=(0, 1, 0)))
    s = union(posts + pegs + [bar] + pins + g)
    for sx in (-1, 1):                      # room round each finger
        u = lambda a, b: (AX + min(sx * a, sx * b), AX + max(sx * a, sx * b))
        s -= block(u(FINGER_X[0] - 0.9, FINGER_X[1] + 1.0), (AX - 4, AX + 4), (BAR_Z[0] - 1, BAR_Z[1] - 1.5))
        xi = FINGER_X[0]
        hook = prism_xz([(xi - 0.5, PCB[0] - 0.1), (xi - 0.5, PCB[0] - 0.4), (xi, PCB[0] - 1.0), (FINGER_X[1], PCB[0] - 1.0),
                         (FINGER_X[1], BAR_Z[1] - 1.4), (xi, BAR_Z[1] - 1.4), (xi, PCB[0] - 0.1)], sx)
        s = union([s, hook])
    for dx in (-22, 22):
        s -= cyl(M3_CLEAR / 2, 100, 150, (AX + dx, AX))
        s -= cyl(M3_CBORE / 2, BAR_Z[1] - 4.5, 150, (AX + dx, AX))
    s = one(s, "bridge")
    return bed_chamfer(s, 2, BAR_Z[1], 0.4, "sensor bridge")


def prism_xz(pts, sx):
    """A profile (distance from the axis along x, z) on side sx, 6 wide in y."""
    q = [(AX + sx * u, z) for u, z in pts]
    out = []
    for p in q:
        if not out or math.dist(p, out[-1]) > 1e-6:
            out.append(p)
    return extrude(make_face(Polyline(*[(x, AX - 3, z) for x, z in out], close=True)), amount=6, dir=(0, 1, 0))


# ================================================================ fixed deck
def motor_slot(deg):
    """A slot for a motor screw: along the belt, over the motor's travel."""
    a = math.radians(deg)
    p = (MOTOR[0] + 16 * math.cos(a), MOTOR[1] + 16 * math.sin(a))
    ends = [(p[0] + U_MOTOR[0] * d, p[1] + U_MOTOR[1] * d) for d in (-0.85, 1.25)]
    return union([cyl(M3_CLEAR / 2, 100, 140, ends[0]), cyl(M3_CLEAR / 2, 100, 140, ends[1]), rbar(ends[0], ends[1], M3_CLEAR, (100, 140))])


def gusset_x(x, dirx, y, z, c=1.5):
    """45 degree fill in the corner under a flange (underside at z) beside a column face at x; dirx: away from the column."""
    return extrude(make_face(Polyline((x - dirx * 0.1, y[0], z + 0.1), (x + dirx * c, y[0], z + 0.1),
                                      (x - dirx * 0.1, y[0], z - c), close=True)), amount=y[1] - y[0], dir=(0, 1, 0))


def prism_xz_at(pts, y0, y1):
    return extrude(make_face(Polyline(*[(x, y0, z) for x, z in pts], close=True)), amount=y1 - y0, dir=(0, 1, 0))


def deck():
    zl, nt = Z_LOW, NECK_TOP
    b = block
    seat35, seat22 = (35 + SEAT_ADD) / 2, (22 + SEAT_ADD) / 2
    mx, my = MOTOR
    sx = SERVO[0]
    fz = (118.0, TOP)
    p = [
        # neck bearing housing and the walls on the two outer faces
        cyl(20.5, zl, nt, A), b((0, 3), (0, 58), (zl, nt)), b((0, 62), (0, 3), (zl, nt)),
        b((50, 64), (0, 9), (zl, 126)),                                              # column of flange 0
        b((3, 12), (3, 12), (zl, nt)), rbar((8, 8), toward(A, (8, 8), 19), 9, (zl, nt)),
        rbar((2, 56), toward(A, (2, 56), 19), 6, (zl, 110)),
        # jackshaft housing
        cyl(13.5, 88, TOP, JACK), rbar(toward(A, JACK, 19), toward(JACK, A, 13), 10, (96, nt)),
        # back tie, inward of the frame ledges
        b((3, 54), (88, 91.85), (96, 112)), rbar(toward(JACK, (6, 89), 13), (6, 89), 6, (99, 112)),
        # motor side
        b((46, 54.5), (57, 66), (101, TOP)), rbar(toward(A, (50, 58), 19), (50, 58), 8, (101, nt)),
        b((46, 54), (66, 80.2), (101, 112)),
        b((46, 62), (53, 57), (92.6, 100.6)), b((62, 91.7), (53, 56.85), (92.6, 100.6)), b((52, 66), (55.65, 60), (100.6, 112)),     # the web under column 1
        prism_xz_at([(65.9, 100.5), (68.5, 100.5), (65.9, 103.1)], 55.65, 56.85),
        b((65.9, 74.1), (55.65, 56.85), (100.5, 118.1)),                               # the web's stub joined to column 1
        prism([(11.9, 2.9), (14.1, 2.9), (11.9, 5.1)], zl, nt),                     # 2 mm chamfer, wall to corner post
        tube(19, 13.25, FACE, TOP, MOTOR), b((50, 62), (62, 76), (FACE, TOP)), b((70, 89.2), (57, 66), (FACE, TOP)),
        # servo ledges; a beam past the servo's end ties them (the design tied along y = 0, under flange 0's ledge)
        b((70.9, 99.9), (0, 7), (TAB - 8.5, TAB)),
        b((70.9, 91.85), (49.2, 56.85), (TAB - 8.5, TAB)), b((91.8, 99.9), (49.2, 55.9), (TAB - 8.5, TAB)),
        b((70.9, 73.4), (6.9, 49.3), (TAB - 8.5, TAB)),
        # sensor bridge pads
        b((AX - 26.5, AX - 17.5), (AX - 4, AX + 8.5), (nt - 8.6, nt)), b((AX + 17.5, AX + 26.5), (AX - 4, AX + 8.5), (nt - 8.6, nt)),
        # flanges
        b((64, 74), (0, 10.6), fz),
        prism([(96.1, 49.5), (99.9, 49.5), (99.9, 62), (93, 62.2), (89, 61.1), (74, 57.2), (74, 55.65), (96.1, 55.65)], *fz),
        b((0, 10), (80, 99.9), fz), b((44, 54), (80, 99.9), fz),
        # columns
        prism([(74, 55.65), (91.7, 55.65), (91.7, 61.8), (84, 59.9), (74, 57.2)], 92.6, 118.1),
        b((96.1, 99.9), (41.8, 55.9), (TAB - 0.1, 118.1)),
        b((0, 10), (80, 91.85), (99, 118.1)), b((44, 54), (80, 91.85), (99, 118.1)),
        prism([(41, 80.1), (46.1, 80.1), (46.1, 75)], 101, 112),                     # rib 3 into column 3
        # gussets under the flanges beside their columns
        gusset_x(91.7, 1, (55.7, 56.0), 118, 0.3),
        # sensor lead's post
        b((96.3, 99.9), (5, 10.9), (TAB - 8.5, TOP)),
        # motor leads: a tab on the plate, notched for them, with a zip tie's hole
        b((86, 99.9), (60, 80), (FACE, TOP)),
    ]
    p += [b((x0, x1), (y0, y1), (118 - LUG_H, 118.1)) for lug in LUGS for x0, x1, y0, y1 in lug]
    # sensor lead: an open hook on the post
    p += [b((96.3, 99.9), (10.8, 16.4), (123.9, 125.2)), b((96.3, 99.9), (15.2, 16.4), (125.1, TOP))]
    s = union(p)
    s -= b((95.8, 101), (63.5, 74), (FACE - 1, TOP + 1))           # the motor leads pass up here
    s -= b((92.4, 94.4), (65, 70), (FACE - 1, TOP + 1))            # zip tie

    # the servo at the long end of its slide carries the horn 1.04 toward flange 1's second column
    s -= cyl(HORN_D / 2 + 0.55, HORN - 3.0, HORN + 0.6, (SERVO[0] + 1.04, SERVO[1]))

    # bearing seats
    s -= cyl(seat35, zl - 1, zl + 10, A)
    s -= cyl(31.0 / 2, zl + 9.9, Z_UP + 0.1, A)
    # no flat floor under the upper seat (it drew support into the seat): one cone, 63 degrees from level, up into the
    # seat; the bearing's outer corner (0.3 chamfer) lands on it at its right height, Z_UP
    s -= cone(31.0 / 2, seat35, Z_UP - 3.7, Z_UP + 0.3, A)
    s -= cyl(seat35, Z_UP + 0.3, TOP + 1, A)
    # jack bearings: both go in from above, the lower one down to a 45 degree lip, then the spacer, then the upper one
    s -= cyl(seat22, 89, 125, JACK)
    s -= cone(10.0, seat22, 87.95, 89.0, JACK)
    s -= cyl(10.0, 80, 88, JACK)
    s -= cyl(12.5, 125, 150, JACK)
    for xy, r, z, up in ((A, seat35, zl, 1), (A, seat35, nt, -1)):
        s -= Solid.make_cone(r + 0.4, r, 0.4, Plane(origin=(xy[0], xy[1], z), z_dir=(0, 0, up)))
    # pulley and set screw clearances at the jack
    # motor plate: boss hole with room to slide, two slots
    s -= cyl(13.25, FACE - 1, TOP + 1, MOTOR)
    for deg in MOTOR_SCREW_DEG:
        s -= motor_slot(deg)
    # servo slots
    for x, y in SERVO_HOLES:
        x0, x1 = x - 1.5, x + 1.1
        s -= union([cyl(M3_CLEAR / 2, 80, 105, (x0, y)), cyl(M3_CLEAR / 2, 80, 105, (x1, y)), block((x0, x1), (y - M3_CLEAR / 2, y + M3_CLEAR / 2), (80, 105))])
    for d in (-1.5, 1.1):                                      # washer and head of the servo screw beside column 1
        s -= cyl(3.8, TAB + 2.8, TOP + 1, (SERVO_HOLES[1][0] + d, SERVO_HOLES[1][1]))
    # bridge pegs: a round hole and a slot along x
    s -= cyl((PEG_D + 0.1) / 2, nt - 2.6, nt + 1, (AX - 22, AX + PEG_DY))
    s -= union([cyl((PEG_D + 0.1) / 2, nt - 2.6, nt + 1, (AX + 22 + u, AX + PEG_DY)) for u in (-0.5, 0.5)] +
               [block((AX + 21.5, AX + 22.5), (AX + PEG_DY - (PEG_D + 0.1) / 2, AX + PEG_DY + (PEG_D + 0.1) / 2), (nt - 2.6, nt + 1))])
    # bridge inserts
    for dx in (-22, 22):
        s -= cyl(INSERT_D / 2, nt - INSERT_DEEP, nt + 1, (AX + dx, AX))
        s -= cone(INSERT_D / 2, INSERT_D / 2 + 0.3, nt - 0.3, nt, (AX + dx, AX))
    # flange screws
    for x, y in FLANGE_SCREWS:
        s -= cyl(M3_CLEAR / 2, 100, 150, (x, y))
        s -= cyl(M3_CBORE / 2, FLANGE_SEAT, 150, (x, y))
    s = one(s, "deck")
    return bed_chamfer(s, 2, TOP, 0.4, "fixed deck")


# ================================================================ frame ledge: field parts (the chassis is not designed)
def ledge(i):
    z0, z1 = LEDGE_Z
    x, y = FLANGE_SCREWS[i]
    if i == 0:
        s = block((64.15, 70.75), (0, 10.75), (z0, z1))
    elif i == 1:
        s = cyl(3.3, z0, z1, (x, y)) + block((x, 104), (y - 3.3, y + 3.3), (z0, z1))
    else:
        x0 = 0 if i == 2 else 44
        s = block((x0, x0 + 10), (T.LEDGE_FACE, 104), (z0, z1))
    s -= cyl(INSERT_D / 2, z1 - INSERT_DEEP, z1 + 1, (x, y))
    s -= cone(INSERT_D / 2, INSERT_D / 2 + 0.3, z1 - 0.3, z1, (x, y))
    for x0, x1, y0, y1 in LUGS[i]:
        g = FREE
        lo = y0 - g
        if i > 1 and lo < T.LEDGE_FACE + 0.5:             # open the notch through the inner face: no skin left there
            lo = T.LEDGE_FACE - 1
        s -= block((x0 - g, x1 + g), (lo, y1 + g), (z1 - LUG_H - 0.2, z1 + 1))
    return one(s, f"ledge {i}")
