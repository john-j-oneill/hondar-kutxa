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
def neck():
    """The tested neck (test piece 1's profile), from inside the deck to the tip."""
    z = T
    prof = [(0, 62), (8.5, 62), (8.5, 65), (z.FOOT_R, 66.5), (z.FOOT_R, 67.6), (z.LOW_R, 68.35), (z.LOW_R, z.SEAT_Z0),
            (z.NECK_R, z.SEAT_Z1), (z.NECK_R, NECK_TOP), (z.TIP_R, NECK_TOP), (z.TIP_R, z.GROOVE_Z0),
            (z.GROOVE_R, z.GROOVE_Z0), (z.GROOVE_R, z.GROOVE_Z1), (z.TIP_R, z.GROOVE_Z1), (z.TIP_R, z.TIP_Z - 0.5),
            (z.TIP_R - 0.5, z.TIP_Z), (0, z.TIP_Z)]
    n = z.revolve_z(prof)
    n -= block((-20, 20), (-30, z.FLAT_Y), (z.SEAT_Z1, NECK_TOP))        # the print flat
    return move_axis(n)


def fork():
    bore_d = 22 + SEAT_ADD
    rs = bore_d / 2
    ow = rs + 1.2                                   # wall round the side shaft's bearings
    d = DECK_Z
    rel = lambda x, y: ((AX + x[0], AX + x[1]), (AX + y[0], AX + y[1]))
    box = lambda x, y, z: block(*rel(x, y), z)
    face = FK_FACE_R
    parts = [
        box((-17.5, 17.5), (-25, 12), d),
        box((-17.3, -11), (12, 31.3), d), box((11, 17.3), (12, 31.3), d),
        box((-ow, ow), (11, E), d), cyl(ow, d[0], d[1], C),
        box((-22, -17.4), (-25, 27), (61, 70.5)), box((17.4, 22), (-25, 27), (61, 70.5)),
        # bearing B's pocket: sides and a closed back, so the outer race is held all round; B comes from below
        box((-ow, ow), (face, E), (52, d[0] + 0.1)), cyl(ow, 52, d[0] + 0.1, C),
        box((-19.5, -12), (face, 29), (31, d[0] + 0.1)), box((12, 19.5), (face, 29), (31, d[0] + 0.1)),
        box((-14, 14), (-25, FK_FACE_L), (22, d[0] + 0.1)),
        box((-19.5, 19.5), (face, 29), (21.5, 34)),
        cyl(3.0, 33.9, 42.7, C),
        # gussets where the arms meet the deck (above the wheel, clear of it)
        prism_x([(AX + FK_FACE_L - 0.1, 61.1), (AX + FK_FACE_L + 2.5, 61.1), (AX + FK_FACE_L - 0.1, 58.5)], AX - 14, AX + 14),
        neck(),
    ]
    for x in ((-17.3, -12), (12, 17.3)):
        parts.append(prism_x([(AX + face + 0.1, 61.1), (AX + face - 2.5, 61.1), (AX + face + 0.1, 58.5)], AX + x[0], AX + x[1]))
    s = union(parts)
    # side shaft bearings: A from above into the deck, B from below-then-up under the lip
    s -= seat_bore(bore_d, 60, 71, C)
    s -= seat_bore(bore_d, 51.9, 59, C)
    s -= cyl(9.5, 58.9, 60.1, C)                    # the lip between them
    s -= cyl(rs, 40, 52.01, C) - cyl(3.0, 30, 43, C)   # nothing of the pocket below B
    # the ring round bearing B stops short of the wheel
    s -= block((AX - ow - 1, AX + ow + 1), (AX + 8, AX + 13.1), (45, 60.5))
    # neck: core pressed in from below, magnet in the tip
    s -= hexz(HEX_PRESS, 60.0, T.CORE_Z1, A, relief=HEX_RELIEF)
    s -= cyl(MAG_POCKET / 2, T.MAG_Z0, T.TIP_Z + 1, A)
    # axle: blind socket in the left arm, through bore in the right web
    zc = Z0
    s -= hexy(HEX_FIT, AX + AXLE_Y[0] - 0.15, AX + FK_FACE_L + 0.1, AX, zc, relief=HEX_RELIEF)
    s -= hexy(HEX_FIT, AX + face - 0.1, AX + 30, AX, zc, relief=HEX_RELIEF)
    # axle set screw: insert from below into the web
    s -= cyl(INSERT_D / 2, 20, Z0 - 2.4, (AX, AX + 20.4))
    s -= cone(INSERT_D / 2 + 0.3, INSERT_D / 2, 21.5, 21.8, (AX, AX + 20.4))
    s = one(s, "fork")
    return bed_chamfer(s, 1, AX - 25, 0.4, "pod fork")


def clutch_pulley():
    return move_axis(T.clutch_pulley())


def spacer(length):
    return move_axis(T.spacer(length))


# ================================================================ wheel
CROWN = gears.Crown(CP_T, CROWN_T, MOD, X_CP, BL_CROWN, (13.0, 20.0), CROWN_RHO, YC + MOD, 12.3)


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
    body = about_y([(9.5, -15.5), (12.7, -15.5), (12.7, -12.5), (HUB_R, -12.5), (HUB_R, 12.5), (12.7, 12.5),
                    (12.7, 17), (9.5, 17)])
    s = union([body, crown()] + _keys(HUB_R))
    s -= cyly(seat, AX - 16, AX - 8.5, AX, Z0)
    s -= cyly(seat, AX + 10, AX + 18, AX, Z0)
    s -= cyly(9.5, AX - 9, AX + 10.5, AX, Z0)
    for y, up in ((-15.5, 1), (17.0, -1)):                        # lead-in on both seats
        s -= Solid.make_cone(seat + 0.4, seat, 0.4, Plane(origin=(AX, AX + y, Z0), z_dir=(0, up, 0)))
    s = one(s, "wheel hub")
    return bed_chamfer(s, 1, AX - 15.5, 0.4, "wheel hub")


def tyre():
    ri = HUB_R - TYRE_STRETCH / 2
    s = about_y([(ri, -12.5), (29.2, -12.5), (30, -11.7), (30, 11.7), (29.2, 12.5), (ri, 12.5)])
    for k in _keys(ri, 0.1):
        s -= k
    for i in range(24):                                           # tread: shallow grooves across
        s -= Pos(AX, AX, Z0) * Rot(0, 15 * i + 7.5, 0) * block((-1.0, 1.0), (-13, 13), (29.2, 31))
    return one(s, "tyre")


def sleeve(left):
    if left:
        parts = [about_y([(0, SLEEVE_L[0]), (5.5, SLEEVE_L[0]), (5.5, -15.5), (STUB_D / 2, -15.5), (STUB_D / 2, -8.9),
                          (STUB_D / 2 - 0.4, -8.5), (0, -8.5)])]
    else:
        parts = [about_y([(0, 10), (STUB_D / 2 - 0.4, 10), (STUB_D / 2, 10.4), (STUB_D / 2, 17), (5.5, 17),
                          (5.5, 18.1), (0, 18.1)])]
    s = union(parts) - cyly(SLEEVE_BORE / 2, AX - 20, AX + 20, AX, Z0)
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
    s = union([gear(CP_T, X_CP, 0.0, 43.0, 50.0, CP_PHASE, C, deep=CP_DEEP), cyl(5.5, 49.9, 51.8, C)])
    s -= hexz(HEX_FIT, 44.0, 53, C, relief=HEX_RELIEF)
    s -= cone(3.4, 2.9, 51.3, 51.8, C)
    return one(s, "crown pinion")


def pod_pinion():
    s = union([gear(POD_T, X_POD, BL_RING_POD / 2, 67.5, 72.0, POD_PHASE, C, "top"), cyl(5.5, 67.0, 67.6, C),
               cyl(STUB_D / 2, 52.5, 67.1, C), cone(STUB_D / 2 - 0.5, STUB_D / 2, 52.0, 52.5, C)])
    s -= hexz(HEX_FIT, 50, 71.5, C, relief=HEX_RELIEF)
    return one(s, "pod pinion")


# ================================================================ ring
RING_LIP = (83.45, 84.05)              # design: 0.2 over the 6003 that is dropped in at the pause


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
def radial_screw(s, xy, z, pocket=True):
    """Insert hole for a set screw from -x into a hex bore: a flat for the head at radius 8.5."""
    if pocket:
        s -= block((xy[0] - 14, xy[0] - 8.5), (xy[1] - 3.2, xy[1] + 3.2), (z - 3.2, z + 3.2))
    s -= cylx(INSERT_D / 2, xy[0] - 9, xy[0] - 2.0, xy[1], z)
    s -= Solid.make_cone(INSERT_D / 2 + 0.3, INSERT_D / 2, 0.3, Plane(origin=(xy[0] - 8.5, xy[1], z), x_dir=(0, 1, 0), z_dir=(1, 0, 0)))
    return s


def jack_gear():
    s = union([gear(JACK_T, 0.0, BL_JACK_RING / 2, 74.25, 82.25, JACK_PHASE, JACK), cyl(9.0, 82.2, 89.0, JACK), cyl(STUB_D / 2, 88.9, 95.5, JACK), cone(STUB_D / 2, STUB_D / 2 - 0.5, 95.5, 96.0, JACK)])
    s -= hexz(HEX_FIT, 75.75, 97, JACK, turn=30, relief=HEX_RELIEF)       # blind below: the shaft's end stop
    return one(s, "jack gear")


JP_SCREW_Z, MP_SCREW_Z = 132.3, 135.0


def cap40(xy):
    return union([cyl(13.5, TEETH40[1] - 0.01, TEETH40[1] + 0.6, xy), cone(13.5, 13.1, TEETH40[1] + 0.6, TEETH40[1] + 1.0, xy)])


def jack_pulley():
    flange = union([cone(9.0, 13.5, 135.1, 137.0, JACK), cone(13.5, 12.4, 137.0, TEETH40[0] + 0.1, JACK)])
    s = union([cyl(STUB_D / 2, 118.5, 125.6, JACK), cone(STUB_D / 2 - 0.5, STUB_D / 2, 118.0, 118.5, JACK),
               cyl(9.0, 125.5, TEETH40[0] + 0.01, JACK), flange, toothed(40, JACK, TEETH40[0], TEETH40[1]), cap40(JACK)])
    s -= hexz(HEX_FIT, 110, TEETH40[1], JACK, turn=30, relief=HEX_RELIEF)
    s = radial_screw(s, JACK, JP_SCREW_Z)
    return one(s, "jack pulley")


def motor_pulley():
    s = union([cyl(9.0, 131.7, TEETH40[0] + 0.01, MOTOR), toothed(40, MOTOR, TEETH40[0], TEETH40[1]), cap40(MOTOR)])
    s -= hexz(HEX_FIT, 130, TEETH40[1], MOTOR, turn=30, relief=HEX_RELIEF)
    s -= block((MOTOR[0] - 14, MOTOR[0] - 8.5), (MOTOR[1] - 3.2, MOTOR[1] + 3.2), (131, TEETH40[0]))
    s -= cylx(3.1, MOTOR[0] - 14, MOTOR[0] - 8.5, MOTOR[1], MP_SCREW_Z)
    s = radial_screw(s, MOTOR, MP_SCREW_Z, pocket=False)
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
def bridge():
    posts = [block((AX + dx - 4, AX + dx + 4), (AX - 4, AX + 4), (NECK_TOP, BAR_Z[0] + 0.1)) for dx in (-22, 22)]
    bar = block((AX - 26, AX + 26), (AX - 11, AX + 11), BAR_Z)
    pins = [union([cyl(PIN_D / 2, PCB[0] - 0.3 + 0.4, BAR_Z[0] + 0.1, (AX - HOLES, AX + dy)),
                   cone(PIN_D / 2 - 0.4, PIN_D / 2, PCB[0] - 0.3, PCB[0] + 0.1, (AX - HOLES, AX + dy))]) for dy in (-HOLES, HOLES)]
    # 45 degree gussets post to bar, outside the pulley
    g = []
    for sx in (-1, 1):
        x = AX + sx * 18
        g.append(extrude(make_face(Polyline((x + sx * 0.1, AX - 4, BAR_Z[0] + 0.1), (x - sx * 3, AX - 4, BAR_Z[0] + 0.1),
                                            (x + sx * 0.1, AX - 4, BAR_Z[0] - 3), close=True)), amount=8, dir=(0, 1, 0)))
    s = union(posts + [bar] + pins + g)
    for dx in (-22, 22):
        s -= cyl(M3_CLEAR / 2, 100, 150, (AX + dx, AX))
        s -= cyl(M3_CBORE / 2, BAR_Z[1] - 4.5, 150, (AX + dx, AX))
    s -= cyl(INSERT_D / 2, BAR_Z[0] - 1, BAR_Z[0] + INSERT_DEEP, (AX + HOLES, AX + HOLES))
    s -= cone(INSERT_D / 2 + 0.3, INSERT_D / 2, BAR_Z[0], BAR_Z[0] + 0.3, (AX + HOLES, AX + HOLES))
    s = one(s, "bridge")
    return bed_chamfer(s, 2, BAR_Z[1], 0.4, "sensor bridge")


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
        cyl(13.5, 89, TOP, JACK), rbar(toward(A, JACK, 19), toward(JACK, A, 13), 10, (96, nt)),
        # back tie, inward of the frame ledges
        b((3, 54), (88, 91.85), (96, 112)), rbar(toward(JACK, (6, 89), 13), (6, 89), 6, (99, 112)),
        # motor side
        b((46, 54.5), (57, 66), (101, TOP)), rbar(toward(A, (50, 58), 19), (50, 58), 8, (101, nt)),
        b((48, 53), (66, 91.85), (101, 112)),
        b((52, 91.7), (55.65, 57), (92.6, 100.6)), b((52, 66), (55.65, 60), (100.6, 112)),
        tube(19, 13.25, FACE, TOP, MOTOR), b((50, 62), (62, 76), (FACE, TOP)), b((70, 89.2), (57, 66), (FACE, TOP)),
        # servo ledges; a beam past the servo's end ties them (the design tied along y = 0, under flange 0's ledge)
        b((70.9, 99.9), (0, 7), (TAB - 8.5, TAB)),
        b((70.9, 91.85), (49.2, 57), (TAB - 8.5, TAB)), b((91.8, 99.9), (49.2, 55.9), (TAB - 8.5, TAB)),
        b((70.9, 73.4), (6.9, 49.3), (TAB - 8.5, TAB)),
        # sensor bridge pads
        b((AX - 26.5, AX - 17.5), (AX - 4, AX + 4), (nt - 8.6, nt)), b((AX + 17.5, AX + 26.5), (AX - 4, AX + 4), (nt - 8.6, nt)),
        # flanges
        b((64, 74), (0, 10.6), fz),
        prism([(96.1, 49.5), (99.9, 49.5), (99.9, 62), (93, 62.2), (89, 61.1), (89, 55.65), (96.1, 55.65)], *fz),
        b((0, 10), (86, 99.9), fz), b((44, 54), (86, 99.9), fz),
        # columns
        prism([(84, 55.65), (91.7, 55.65), (91.7, 61.8), (84, 59.9)], 92.6, 118.1),
        b((96.1, 99.9), (41.8, 55.9), (TAB - 0.1, 118.1)),
        b((0, 10), (84, 91.85), (99, 118.1)), b((3, 8), (89.9, 91.85), (99, 112)),
        b((44, 54), (84, 91.85), (99, 118.1)), b((46, 52), (89.9, 91.85), (99, 112)),
        # gussets under the flanges beside their columns
        gusset_x(64, 1, (0, 2.4), 118), gusset_x(91.7, 1, (55.7, 56.0), 118, 0.3),
        # wire leg, clip post
        b((95.9, 99.9), (41.8, 45.2), (10.2, 101)), b((96.3, 99.9), (45.1, 49.3), (92.5, 101)),
        b((96.3, 99.9), (5, 10.9), (TAB - 8.5, TOP)),
    ]
    p += [b((x0, x1), (y0, y1), (118 - LUG_H, 118.1)) for x0, x1, y0, y1 in LUGS]
    # gussets under flanges 2 and 3 at the column's face (the ledge's edge is chamfered to suit)
    for x0, x1 in ((0, 10), (44, 54)):
        p.append(prism_x([(91.75, 118.1), (92.45, 118.1), (91.75, 117.4)], x0, x1 - T.LUG - 0.2))
    # wire clips on the leg: a finger round the outside of the motor leads, 45 degrees on the side that prints last
    for z in (24.0, 70.0):
        for root, far, way in ((41.9, 36.1, -1), (45.1, 50.9, 1)):
            p.append(prism_x([(root, z), (far, z), (far, z + 4), (root, z + 4 + abs(far - root))], 98.9, 99.9))
            p.append(prism([(97.6, far), (99.0, far), (99.0, far - way * 1.1), (97.6, far - way * 1.1)], z, z + 4))
    # sensor lead: an open hook on the post
    p += [b((96.3, 99.9), (10.8, 16.4), (123.9, 125.2)), b((96.3, 99.9), (15.2, 16.4), (125.1, TOP))]
    s = union(p)

    # bearing seats
    s -= cyl(seat35, zl - 1, zl + 10, A)
    s -= cyl(31.0 / 2, zl + 9.9, Z_UP + 0.1, A)
    s -= cyl(seat35, Z_UP, TOP + 1, A)
    s -= cyl(seat22, 88, 96, JACK)
    s -= cyl(9.0, 95.9, 118.1, JACK)
    s -= cyl(seat22, 118, 125, JACK)
    s -= cyl(12.5, 125, 150, JACK)
    for xy, r, z, up in ((A, seat35, zl, 1), (A, seat35, nt, -1), (JACK, seat22, 89, 1)):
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
        s -= extrude(make_face(Polyline((64.0, -1, z1 + 0.1), (65.8, -1, z1 + 0.1), (64.0, -1, z1 - 1.7), close=True)), amount=13, dir=(0, 1, 0))
    elif i == 1:
        s = cyl(3.3, z0, z1, (x, y)) + block((x, 104), (y - 3.3, y + 3.3), (z0, z1))
    else:
        x0 = 0 if i == 2 else 44
        s = block((x0, x0 + 10), (T.LEDGE_FACE, 104), (z0, z1))
        s -= prism_x([(T.LEDGE_FACE - 0.1, z1 + 0.1), (T.LEDGE_FACE + 0.8, z1 + 0.1), (T.LEDGE_FACE - 0.1, z1 - 0.8)], x0 - 1, x0 + 11)
    s -= cyl(INSERT_D / 2, z1 - INSERT_DEEP, z1 + 1, (x, y))
    s -= cone(INSERT_D / 2, INSERT_D / 2 + 0.3, z1 - 0.3, z1, (x, y))
    x0, x1, y0, y1 = LUGS[i]
    g = FREE
    s -= block((x0 - g, x1 + g), (y0 - g, y1 + g), (z1 - LUG_H - 0.2, z1 + 1))
    return one(s, f"ledge {i}")
