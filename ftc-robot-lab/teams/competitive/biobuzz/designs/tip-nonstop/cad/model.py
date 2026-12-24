"""Ramp, gate and launcher of tip-nonstop. Millimetres. X right, Y forward, Z up, Z = 0 on the TILES.

Mechanism: from where a ball enters the single-file channel to where it leaves the hood.
"""
from math import sin, cos, tan, radians, degrees, hypot, atan2, pi, asin, acos
from build123d import Solid, Face, Wire, Vector, Plane, Location, Rotation, Compound

# ---------------------------------------------------------------- clearances (assumed, for an H2D)
BEARING_SEAT = 9.10     # press seat for the hex-bore bearing
SCREW_CLEAR = 3.40      # M3 through hole
CBORE_D, CBORE_H = 6.40, 3.20
INSERT_HOLE, INSERT_L = 4.00, 4.0   # M3 heat-set insert
HEX_BORE = 5.20         # printed bore on 5 mm hex (flats)
SLOT_W = 6.40           # slot for the 6.0 guide sleeve
BOSS_HOLE = 22.40       # motor pilot boss
BALL_GAP = 0.05         # modelling only, so a ball resting on a surface is not an overlap

# ---------------------------------------------------------------- balls
BALLS = {"small pollen": 67.3, "big pollen": 74.9, "small nectar": 87.6, "big nectar": 95.3}  # gaps.md 5: 2.8/3.6 in +-0.15 (assumed)
SQUEEZE = 6.35          # computed target squeeze in the launcher, 0.25 in (concept)

# ---------------------------------------------------------------- bought sizes (inventory/dimensions.csv and library/*.json)
MOTOR_AF = 38.0         # sourced REV-41-1600 drawing
MOTOR_CAP_D, MOTOR_CAP_L = 38.8, 12.0     # sourced diameter; cap length assumed
MOTOR_BOSS_D, MOTOR_BOSS_L = 22.0, 6.0    # sourced drawing
MOTOR_PCD = 32.0        # sourced drawing: six M3, 7 deep, 60 degrees apart, in line with the middle of the flats
MOTOR_HOLE_D, MOTOR_HOLE_L = 3.0, 7.0     # thread drawn at screw size, so a screw off its hole is a clash
MOTOR_SOCKET = 10.0     # sourced model: hex from 2 to about 10.2 from the boss end, behind a 9 dia mouth
MOTOR_SET_AT = 4.3      # sourced model: M3 radial set screw, from the boss end
MOTOR_L1, MOTOR_L2 = 100.0, 110.0         # sourced drawing, 1 and 2 cartridges
WHEEL_D, WHEEL_W = 90.0, 25.0             # sourced REV-41-1267
SERVO = (40.05, 20.15, 37.9)              # sourced REV-41-3334: case length, width, height under the boss
SERVO_EARS, SERVO_EAR_T = 54.0, 2.8       # sourced drawing
EAR_T_OFF, EAR_N_OFF = 24.75, 5.0         # sourced drawing: four 4.5 holes, +-24.75 along the case, +-5 across
SPLINE_D, SPLINE_L = 6.0, 4.2             # sourced drawing, 25T
SPLINE_TIP_X = -47.7                      # computed: ears on the left plate's outer face
BRG_OD, BRG_L = 9.0, 3.0                  # sourced REV-41-1326 drawing: barrel
BRG_FLANGE_D, BRG_FLANGE_T = 13.0, 2.0    # sourced drawing
COLLAR_OD, COLLAR_W, COLLAR_BORE = 13.0, 8.0, 6.0   # sourced REV-41-1327: one M3 radial set screw at mid length
MOD = 0.75              # sourced REV-41-1332/1335 models
GEAR_W, GEAR_TEETH_W, GEAR_BOSS_D = 15.0, 11.0, 8.8    # sourced models
PITCH = 6.35            # #25 chain
SPR_PD = PITCH / sin(pi / 10)             # computed 10 tooth pitch diameter (sourced model: 20.55)
SPR_W, SPR_PLATE, SPR_OD, SPR_BOSS_D = 15.0, 2.8, 23.36, 9.0    # sourced REV-41-1338 model
CHAIN_W, CHAIN_H = 7.8, 5.8               # assumed
SHAFT_HOLE = 6.5        # plain hole beyond a bearing seat (5.77 across the shaft's corners); hubs thrust on its face

# ---------------------------------------------------------------- frame of the robot (the early layout, inches to mm)
RAIL = 15.0
RAIL_TOP = 91.2         # computed from layout cross rails
RAIL_Y = (-99.2, -12.8) # computed: layout flywheel and middle cross rails
STAND_H = 30.0

# ---------------------------------------------------------------- ramp path
A = (-80.0, 335.3)      # flywheel axle (Y, Z), layout
RH = WHEEL_D / 2 + 71.1 - SQUEEZE         # computed hood inner radius: 2.8 in POLLEN squeezed 0.25 in
SLOPE = radians(46.0)   # layout
F0 = (69.7, 72.6)       # channel floor at the channel entrance, layout
T = (-cos(SLOPE), sin(SLOPE))             # up the ramp
N = (sin(SLOPE), cos(SLOPE))              # out of the floor
S_LIP = 188.0           # rigid floor ends here (layout x = -2.4 in); the rest of the crest moves with the hood
FLOOR_T = 4.0
WALL_H = 65.0
HALF_CH = 50.0          # computed: channel 100 mm (largest NECTAR 95.3)
PLATE_IN, PLATE_T = 56.0, 6.0
PLATE_OUT = PLATE_IN + PLATE_T

# crest: circular arc tangent to the 46 degree floor and to the hood at 5 degrees
def hood_pt(phi, r=RH):
    return (A[0] - r * sin(radians(phi)), A[1] - r * cos(radians(phi)))
def add(p, q, k=1.0):
    return (p[0] + k * q[0], p[1] + k * q[1])
H5 = hood_pt(5)
_nh = (sin(radians(5)), cos(radians(5)))
RC = (N[0] * (H5[0] - F0[0]) + N[1] * (H5[1] - F0[1])) / (cos(SLOPE - radians(5)) - 1)
CC = add(H5, _nh, -RC)
S46 = (add(CC, N, RC)[0] - F0[0]) / T[0]  # path length where the crest arc starts

def floor(s, h=0.0):
    "Point h above the straight floor, s mm up the ramp from the channel entrance."
    return (F0[0] + s * T[0] + h * N[0], F0[1] + s * T[1] + h * N[1])

# hood slides along U to take NECTAR
U = (-sin(radians(35)), -cos(radians(35)))
TRAVEL = 24.5           # computed: biggest NECTAR at 0.25 in squeeze needs 24.2

# ---------------------------------------------------------------- moving axes
# three finger rollers on one straight line 100.5 mm above the floor (layout 98, raised so a 95 NECTAR clears the hub);
# roller 1 also moved 7 mm up the ramp
_u23 = (-0.6955, 0.7185)
R2 = (46.22, 242.39)
R3 = add(R2, _u23, -63.5)                  # computed: 30 pitch loop with two 10T; far enough from the intake
R1 = (-8.6, 298.3)            # hand-over to wheel (mechanism review, fault 3)
ROLLER_R, ROLLER_HUB = 42.0, 9.0           # computed: a 67 POLLEN is never more than a few mm from a finger
SLOT_L, BLADE_W = 12.0, 11.4
ROLLER_1_R = 47.0        # computed: the top roller overlaps a held small POLLEN by 8, not 3
# eight 12 mm slots along each shaft; a disc in these, spacers in the rest, so neighbours' fingers pass each other
DISCS = {1: (3, 4), 2: (1, 2, 5, 6), 3: (0, 3, 4, 7)}
MG = (A[0] + MOD * (30 + 60) / 2, A[1])    # flywheel motor gear axis, computed 33.75
MY = -33.0                                 # ramp motor moved 0.5 in forward (mechanism review, fault 5)

def _loop(mz):
    pts = [(MY, mz), R1, R2]
    return sum(hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]) for i in range(3)) + pi * SPR_PD
_lo, _hi = 100.0, 150.0
_n = round(_loop(127.0) / PITCH / 2) * 2
for _ in range(50):
    _mid = (_lo + _hi) / 2
    _lo, _hi = (_mid, _hi) if _loop(_mid) > _n * PITCH else (_lo, _mid)
MOTOR = (MY, _lo)
CHAIN_A_LINKS, CHAIN_B_LINKS = _n, 30

# gate
S_GATE = 226.0          # paddle axis, mm up the ramp: in the sprung part, so a held POLLEN sits where the early layout has it
G_DEPTH = 61.5          # below the 46 degree line: under the hood at full travel
G = floor(S_GATE, -G_DEPTH)
FLAG_UP = 30.0          # paddle above the floor
GATE_OPEN = -95.0       # computed: the paddle tips UP the ramp, away from the held ball; 95 clears the hood when it is out
PADDLE_HALF, SLOT_HALF = 7.0, 8.5   # narrow paddle so a POLLEN barely sags into the hood's slot (1.1)

# intake parts that belong to another mechanism (the early layout)
INTAKE = (160.0, 116.8)
INTAKE_R, INTAKE_CORE_R = 63.5, 6.5     # fingers (layout); core: the most that fits, was 17.8 in the layout

# ================================================================ helpers
def xcyl(x0, x1, y, z, r):
    return Solid.make_cylinder(r, x1 - x0, Plane(origin=(x0, y, z), z_dir=(1, 0, 0)))

def prism(pts, x0, x1):
    w = Wire.make_polygon([Vector(x0, y, z) for y, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(x1 - x0, 0, 0))

def hexpts(c, af):
    r = af / 2 / cos(pi / 6)
    return [(c[0] + r * cos(i * pi / 3), c[1] + r * sin(i * pi / 3)) for i in range(6)]

def hexbar(x0, x1, c, af=5.0):
    return prism(hexpts(c, af), x0, x1)

def box(x0, x1, y0, y1, z0, z1):
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane((x0, y0, z0)))

def hull(circles, n=32):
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

def fuse(*s):
    out = s[0].fuse(*s[1:]).clean() if len(s) > 1 else s[0]
    sols = out.solids()
    keep_ = max(sols, key=lambda q: q.volume)
    lost = sum(q.volume for q in sols) - keep_.volume
    assert lost < 1.0, f"fuse would drop {lost:.0f} mm3 that does not touch the rest"
    return keep_

def cut(s, *tools):
    out = s.cut(*tools)
    sols = out.solids()
    return max(sols, key=lambda q: q.volume)

PARTS, OK = [], []
CUTS = []          # holes this module needs in another module's parts (robot.py applies them)
def printed(name, solid, up, material="PETG", walls=3, infill=25, **kw):
    PARTS.append({"name": name, "kind": "printed", "solid": solid, "material": material, "up": up,
                  "walls": walls, "infill": infill, "qty": 1, **kw})
def bought(name, solid, part, basis="assumed", **kw):
    if not part.startswith(("REV-", "Adafruit-")):
        part += " (to choose)"
    for start, density in (("REV-41-1335", 1.41), ("REV-41-1332", 1.41), ("REV-41-1326", 1.41),     # acetal gears and bushes,
                           ("REV-41-1828", 2.70), ("thin rubber", 1.1)):                             # aluminium horn, rubber:
        if part.startswith(start):                                                                   # no weighed figure, so
            kw.setdefault("mass_g", round(solid.volume / 1000 * density, 1))                         # volume x density, not steel
    if part.startswith("Adafruit-2168"):
        kw.setdefault("uses", 0.5)                                                                   # one sold unit is a pair
    PARTS.append({"name": name, "kind": "bought", "solid": solid, "part": part, "basis": basis, **kw})

def screw(name, seat, y, z, sx, length, **kw):
    "M3 along X. seat = X of the underside of the head; sx = +1 if the head is on the +X side of the seat."
    head = xcyl(min(seat, seat + 3 * sx), max(seat, seat + 3 * sx), y, z, 2.75)
    shank = xcyl(min(seat, seat - length * sx), max(seat, seat - length * sx), y, z, 1.5)
    head = cut(head, xcyl(min(seat + sx, seat + 3 * sx), max(seat + sx, seat + 3 * sx), y, z, 1.25))
    bought(f"screw {name}", fuse(head, shank), f"M3x{length} socket head", "assumed", **kw)

def insert(name, x0, x1, y, z, **kw):
    bought(f"insert {name}", cut(xcyl(x0, x1, y, z, INSERT_HOLE / 2), xcyl(x0, x1, y, z, 1.5)), "M3 heat-set insert, 4 long", **kw)

def bearing_solid(face, side, y, z):
    "Flange 2 thick behind the face (toward the machine's middle), barrel 3 long beyond it. face = |X| of the face."
    b = fuse(xcyl(*sorted((side * face, side * (face + BRG_L))), y, z, BRG_OD / 2),
             xcyl(*sorted((side * (face - BRG_FLANGE_T), side * face)), y, z, BRG_FLANGE_D / 2))
    return cut(b, hexbar(-200, 200, (y, z), 5.0))

def bearing(name, side, y, z):
    bought(f"bearing {name}", bearing_solid(PLATE_IN, side, y, z), "REV-41-1326 through bore bearing short", "sourced")

def seat_cut(face, side, y, z, through):
    "Bearing seat from a face at |X| = face, then a 45 degree step down to the shaft hole."
    d, r0, r1 = BEARING_SEAT / 2, BEARING_SEAT / 2, SHAFT_HOLE / 2
    a = face + BRG_L + 0.2
    cone = Solid.make_cone(r0, r1, r0 - r1, Plane(origin=(side * a, y, z), z_dir=(side, 0, 0)))
    return [xcyl(*sorted((side * (face - 1), side * a)), y, z, d), cone,
            xcyl(*sorted((side * a, side * (through + 1))), y, z, r1)]

def collar(name, x0, x1, c, set_dir=(0, 1), **kw):
    "REV-41-1327: 6 round bore on the 5 hex, one M3 set screw at mid length."
    s = cut(xcyl(x0, x1, c[0], c[1], COLLAR_OD / 2), xcyl(x0, x1, c[0], c[1], COLLAR_BORE / 2),
            Solid.make_cylinder(1.23, COLLAR_OD / 2, Plane(origin=((x0 + x1) / 2, c[0], c[1]), z_dir=(0, set_dir[0], set_dir[1]))))
    bought(f"collar {name}", s, "REV-41-1327 shaft collar", "sourced", **kw)

def shaft(name, x0, x1, c):
    bought(f"shaft {name}", hexbar(x0, x1, c), "REV-41-1362 5 mm hex, cut to length", "computed")

def motor(name, face_x, sx, c, length, af=MOTOR_AF):
    "face_x = front face; body goes toward -sx; boss goes toward +sx."
    r = af / 2 / cos(pi / 6)
    body = prism([(c[0] + r * cos(i * pi / 3 + pi / 2), c[1] + r * sin(i * pi / 3 + pi / 2)) for i in range(6)],
                 *sorted((face_x, face_x - sx * length)))
    boss = xcyl(*sorted((face_x, face_x + sx * MOTOR_BOSS_L)), c[0], c[1], MOTOR_BOSS_D / 2)
    back = face_x - sx * length
    m = fuse(body, boss, xcyl(*sorted((back, back + sx * MOTOR_CAP_L)), c[0], c[1], MOTOR_CAP_D / 2))
    tip = face_x + sx * MOTOR_BOSS_L
    m = cut(m, hexbar(*sorted((tip, tip - sx * MOTOR_SOCKET)), c, 5.05), xcyl(*sorted((tip, tip - sx * 2)), *c, 4.5),
            Solid.make_cylinder(1.5, MOTOR_BOSS_D / 2, Plane(origin=(tip - sx * MOTOR_SET_AT, c[0], c[1]), z_dir=(0, -1, 0))),
            *[xcyl(*sorted((face_x, face_x - sx * MOTOR_HOLE_L)), *q, MOTOR_HOLE_D / 2) for q in motor_screw_pts(c, range(0, 360, 60))])
    bought(name, m, "REV-41-1600 UltraPlanetary HD Hex", "sourced")

def motor_screw_pts(c, angles):
    # body corners are at 90 and 270 degrees from +Y, so the flat middles (and holes) are at 0, 60, ...
    return [(c[0] + MOTOR_PCD / 2 * cos(radians(a)), c[1] + MOTOR_PCD / 2 * sin(radians(a))) for a in angles]

def letter(ch, x, side, y, z):
    "Cutter for a 7 x 10 mm L or R, 0.6 deep, in the face at X = x; reads correctly from outside (side = +-1)."
    bars = [(0, 0, 1.6, 10)] + ([(0, 0, 7, 1.6)] if ch == "L" else
            [(0, 8.4, 6, 10), (0, 4.2, 6, 5.8), (4.6, 4.2, 6, 10), (2.4, 2.2, 4.4, 4.4), (4, 0, 6, 2.4)])
    return [box(*sorted((x, x - side * 0.6)), *sorted((y + side * u0, y + side * u1)), z + v0, z + v1) for u0, v0, u1, v1 in bars]

# ================================================================ flywheel
WX0, WX1 = 14.0, 14.0 + WHEEL_W            # wheels, each side
RING = (WX1, WX1 + 10.0)
FLY_COLLAR = (PLATE_IN - BRG_FLANGE_T - COLLAR_W, PLATE_IN - BRG_FLANGE_T)   # 46 to 54, 3 of it inside the ring
GEAR_X = (PLATE_OUT, PLATE_OUT + GEAR_W)   # 62 to 77: a gear's boss thrusts on the plate face
MP_IN, MP_OUT = 79.0, 85.0               # flywheel motor plates
STUB_X0 = PLATE_IN - BRG_FLANGE_T        # motor stub shafts use the whole bearing bore
FLY_X = 78.0                             # flywheel shaft ends
FLY_A, RAMP_A = (60, 120, 240, 300), (0, 60, 120, 180)   # which four of the six face holes are used

def grip_wheel(side):
    "REV-41-1267. w runs from the flush face (-12.5), fitted toward the middle; the hub stops at w +1.5, its boss at 3.5."
    mid = (WX0 + WX1) / 2
    def cyl(w0, w1, y, z, r):
        return xcyl(*sorted((side * (mid + w0), side * (mid + w1))), y, z, r)
    rim = cut(cyl(-12.5, 12.5, *A, WHEEL_D / 2), cyl(-12.5, 12.5, *A, 36.0))
    web = cyl(-6.0, -4.0, *A, 36.1)
    hub = [cyl(-12.5, 1.5, *A, 6.0), cyl(1.4, 3.5, *A, 4.25)]
    holes = [(A[0] + u, A[1] + v) for x, y in ((8, 0), (4, 6.93), (16, 0), (8, 13.86)) for u, v in {(x, y), (-x, y), (x, -y), (-x, -y)}]
    w = fuse(rim, web, *hub, *[cyl(-12.5, 1.5, *q, 3.4) for q in holes])
    return cut(w, hexbar(*sorted((side * (mid - 10.0), side * (mid + 3.5))), A), cyl(-12.5, -10.0, *A, 4.5),
               *[cyl(-13, 2, *q, 1.7) for q in holes])

def gear(name, teeth, side, c, part):
    g = fuse(xcyl(*sorted((side * (GEAR_X[0] + 2), side * (GEAR_X[0] + 2 + GEAR_TEETH_W))), *c, MOD * (teeth + 2) / 2),
             xcyl(*sorted((side * GEAR_X[0], side * GEAR_X[1])), *c, GEAR_BOSS_D / 2))
    bought(name, cut(g, hexbar(-90, 90, c)), part, "sourced")

for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    bought(f"flywheel wheel {lab}", grip_wheel(side), "REV-41-1267 90 mm grip wheel", "sourced")
    # ring and the boss that reaches the wheel's recessed hub, one part; the collar sits in a coned recess
    ring = fuse(xcyl(*sp(*RING), *A, 38.0), xcyl(*sp(WX0 + 16.0, RING[0] + 0.1), *A, 7.0))
    holes = [xcyl(*sp(*RING), A[0] + 18 * cos(radians(a)), A[1] + 18 * sin(radians(a)), 6.0) for a in range(0, 360, 60)]
    r0 = (COLLAR_OD + 2.0) / 2
    holes += [xcyl(*sp(FLY_COLLAR[0], RING[1] + 1), *A, r0),
              Solid.make_cone(r0, HEX_BORE / 2, r0 - HEX_BORE / 2, Plane(origin=(side * FLY_COLLAR[0], *A), z_dir=(-side, 0, 0)))]
    ring = cut(ring, hexbar(-60, 60, A, HEX_BORE), *holes)
    printed(f"inertia ring {lab}", ring, (0, 90 * side, 0), walls=8, infill=80)
    collar(f"flywheel {lab}", *sp(*FLY_COLLAR), A)
    bearing(f"flywheel {lab}", side, *A)
    gear(f"gear 30T {lab}", 30, side, A, "REV-41-1332 30 tooth gear")
    gear(f"gear 60T {lab}", 60, side, MG, "REV-41-1335 60 tooth gear")
    bearing(f"motor stub {lab}", side, *MG)
    bought(f"motor stub shaft {lab}", hexbar(*sp(STUB_X0, MP_IN + MOTOR_SOCKET), MG), "REV-41-1347 5 mm hex, 35 mm piece", "computed")
spacer = cut(xcyl(-WX0, WX0, *A, 8.0), hexbar(-WX0, WX0, A, HEX_BORE))
printed("wheel spacer", spacer, (0, 90, 0), infill=60)
shaft("flywheel", -FLY_X, FLY_X, A)

# ---------------------------------------------------------------- flywheel motor plates (both the same part)
MOTOR_CB = 1.2            # counterbore under a motor screw head, so M3x10 gives 5.2 of thread, flywheel and ramp
SO_SEAT = 77.0            # standoff screw head, sunk so an M3x20 reaches its insert
STANDOFFS = [(MG[0] + dy, MG[1] + dz) for dy, dz in ((24, 22), (24, -22), (-8, 31), (-8, -31))]
for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    outline = hull([(c, 5.5) for c in STANDOFFS] + [(MG, 22.0), (A, 9.0)])
    p = prism(outline, *sp(MP_IN, MP_OUT))
    p = fuse(p, *[xcyl(*sp(PLATE_OUT, MP_IN + 0.1), c[0], c[1], 4.6) for c in STANDOFFS])
    holes = [xcyl(*sp(MP_IN - 1, MP_OUT + 1), *MG, BOSS_HOLE / 2)]
    for c in motor_screw_pts(MG, FLY_A):
        holes += [xcyl(*sp(MP_IN - 1, MP_OUT + 1), *c, SCREW_CLEAR / 2), xcyl(*sp(MP_IN - 1, MP_IN + MOTOR_CB), *c, CBORE_D / 2)]
    for c in STANDOFFS:
        holes += [xcyl(*sp(PLATE_OUT - 1, MP_OUT + 1), *c, SCREW_CLEAR / 2), xcyl(*sp(SO_SEAT, MP_OUT + 1), *c, CBORE_D / 2)]
    p = cut(p, *holes)
    printed(f"flywheel motor plate {lab}", p, (0, 90 * side, 0), walls=4, infill=40)
    motor(f"flywheel motor {lab}", side * MP_OUT, -side, MG, MOTOR_L1)
    for i, c in enumerate(motor_screw_pts(MG, FLY_A)):
        screw(f"flywheel motor {lab} {i}", side * (MP_IN + MOTOR_CB), *c, -side, 10)
    for i, c in enumerate(STANDOFFS):
        screw(f"motor plate {lab} {i}", side * SO_SEAT, *c, side, 20)
        insert(f"motor plate {lab} {i}", *sp(PLATE_OUT - INSERT_L, PLATE_OUT), *c)

# ---------------------------------------------------------------- braces under the flywheel motors (they shook at 34 to 56 Hz)
# Two walls in X-Z, a web across their top, a V saddle under the motor and a screwed cap over it. Prints standing on the saddle end.
BR_X0, BR_X1 = 135.0, 165.0                  # saddle and cap, along the motor
BRACE_DY = ((-17.0, -11.0), (8.0, 14.0))    # the walls, from the motor's axis: clear of chain A (right side)
BRACE_SCREWS = [(MG[0] + dy, z) for dy in (-6.5, 3.0) for z in (244.0, 284.0)]
CAP_DY = 23.3
def motor_hex(c, grow, x0, x1):
    r = (MOTOR_AF + 2 * grow) / 2 / cos(pi / 6)
    return prism([(c[0] + r * cos(i * pi / 3 + pi / 2), c[1] + r * sin(i * pi / 3 + pi / 2)) for i in range(6)], x0, x1)
def yprism(pts, y0, y1):
    "Prism along Y from (x, z) points."
    w = Wire.make_polygon([Vector(x, y0, z) for x, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(0, y1 - y0, 0))
def zprism(pts, z0, z1):
    w = Wire.make_polygon([Vector(x, y, z0) for x, y in pts], close=True)
    return Solid.extrude(Face(w), Vector(0, 0, z1 - z0))
def motor_brace(side, lab):
    X = lambda pts: [(side * x, v) for x, v in pts]
    y = MG[0]
    bits = [yprism(X([(PLATE_OUT, 228), (72, 228), (BR_X1, 303), (BR_X1, 312), (BR_X0, 312), (122, 296), (PLATE_OUT, 296)]), y + a, y + b)
            for a, b in BRACE_DY]
    bits.append(yprism(X([(PLATE_OUT, 290), (124, 290), (BR_X0 + 1, 303), (BR_X0 + 1, 312), (122, 296), (PLATE_OUT, 296)]), y + BRACE_DY[0][1] - 0.1, y + BRACE_DY[1][0] + 0.1))
    bits.append(box(*sorted((side * BR_X0, side * BR_X1)), y - 27.0, y + 27.0, 303.0, MG[1]))
    for edge in ([(PLATE_OUT, 228), (72, 228), (BR_X1, 303), (BR_X1 - 8, 303), (72 - 2, 234), (PLATE_OUT, 234)],     # two webs close the box:
                 [(PLATE_OUT, 290), (122, 290), (BR_X0, 306), (BR_X0, 312), (122, 296), (PLATE_OUT, 296)]):              # the walls alone swayed fore and aft
        bits.append(yprism(X(edge), y + BRACE_DY[0][1] - 0.1, y + BRACE_DY[1][0] + 0.1))
    for wall, tip in ((BRACE_DY[0][1], -2.0), (BRACE_DY[1][0], -1.5)):        # screw pads, 45 degrees under them
        reach = abs(tip - wall)
        bits.append(zprism(X([(PLATE_OUT, y + wall - 0.1), (PLATE_OUT, y + wall + 0.1), (PLATE_OUT, y + tip), (68, y + tip),
                               (68 + reach, y + wall), (68 + reach, y + wall - 0.1)] if tip > wall else
                            [(PLATE_OUT, y + wall + 0.1), (68 + reach, y + wall + 0.1), (68 + reach, y + wall), (68, y + tip), (PLATE_OUT, y + tip)]),
                           236.0, 288.0))
    b = fuse(*bits)
    tools = [motor_hex(MG, 0.15, *sorted((side * 80, side * 190)))]
    for c in BRACE_SCREWS:
        tools += [xcyl(*sorted((side * 60, side * 90)), *c, SCREW_CLEAR / 2), xcyl(*sorted((side * 68, side * 190)), *c, CBORE_D / 2)]     # and the driver's way in
    mid = (BR_X0 + BR_X1) / 2
    for k in (-1, 1):
        q = (side * mid, y + k * CAP_DY, MG[1])
        tools.append(Solid.make_cylinder(INSERT_HOLE / 2, 8.0, Plane(origin=(q[0], q[1], q[2] - 8.0), z_dir=(0, 0, 1))))
    tools.append(box(*sp(PLATE_OUT - 1, 80), -62, -30, 215, 231.5))      # room to come out past the drive's bay roof
    printed(f"motor brace {lab}", cut(b, *tools), (0, 90 * side, 0), walls=5, infill=40)
    # cap
    xs = sorted((side * BR_X0, side * BR_X1))
    z0 = MG[1] + 0.3
    cap = fuse(motor_hex(MG, 4.5, *xs).intersect(box(*xs, y - 30, y + 30, z0, z0 + 40)).solids()[0],
               box(*xs, y - 27.0, y + 27.0, z0, z0 + 6.0))
    holes = [motor_hex(MG, 0.05, *sorted((side * 80, side * 190)))]
    for k in (-1, 1):
        q = (side * mid, y + k * CAP_DY)
        holes.append(Solid.make_cylinder(SCREW_CLEAR / 2, 30.0, Plane(origin=(*q, MG[1] - 5.0), z_dir=(0, 0, 1))))
        holes.append(Solid.make_cylinder(CBORE_D / 2, 30.0, Plane(origin=(*q, z0 + 6.0), z_dir=(0, 0, 1))))
        ins = cut(Solid.make_cylinder(INSERT_HOLE / 2, INSERT_L, Plane(origin=(*q, MG[1] - INSERT_L), z_dir=(0, 0, 1))),
                  Solid.make_cylinder(1.5, INSERT_L, Plane(origin=(*q, MG[1] - INSERT_L), z_dir=(0, 0, 1))))
        bought(f"insert motor cap {lab} {k}", ins, "M3 heat-set insert, 4 long")
        head = Solid.make_cylinder(2.75, 3.0, Plane(origin=(*q, z0 + 6.0), z_dir=(0, 0, 1)))
        shank = Solid.make_cylinder(1.5, 12.0, Plane(origin=(*q, z0 + 6.0), z_dir=(0, 0, -1)))
        bought(f"screw motor cap {lab} {k}", fuse(head, shank), "M3x12 socket head")
    printed(f"motor cap {lab}", cut(cap, *holes), (0, 90 * side, 0), walls=5, infill=40)
    for i, c in enumerate(BRACE_SCREWS):
        screw(f"motor brace {lab} {i}", side * 68.0, *c, side, 10)
        insert(f"motor brace {lab} {i}", *sorted((side * (PLATE_OUT - INSERT_L), side * PLATE_OUT)), *c)
for side, lab in ((1, "right"), (-1, "left")):
    motor_brace(side, lab)

# ================================================================ finger rollers
def finger_disc(c, x0, reach=ROLLER_R):
    hub = xcyl(x0, x0 + SLOT_L, *c, ROLLER_HUB / 2)
    blades = []
    for i in range(8):
        d, e = (cos(i * pi / 4), sin(i * pi / 4)), (-sin(i * pi / 4), cos(i * pi / 4))
        blades.append(prism([add(add(c, d, q), e, w) for q, w in ((3.6, -1.0), (reach, -0.9), (reach, 0.9), (3.6, 1.0))], x0, x0 + BLADE_W))
    return cut(fuse(hub, *blades), hexbar(-60, 60, c, HEX_BORE))

def spacer_tube(c, x0):
    return cut(xcyl(x0, x0 + SLOT_L, *c, ROLLER_HUB / 2), hexbar(-60, 60, c, HEX_BORE))

ENDS = {1: 85.0, 2: 100.0, 3: 100.0}        # right ends: sprockets, then a collar
LEFT_X = PLATE_OUT + COLLAR_W                # left ends: a collar against the plate's outer face
DISC_X = 48.0
for i, c in ((1, R1), (2, R2), (3, R3)):
    for k in range(8):
        x0 = -48.0 + SLOT_L * k
        if k in DISCS[i]:
            printed(f"finger disc {i}-{k}", finger_disc(c, x0, ROLLER_1_R if i == 1 else ROLLER_R), (0, -90, 0), material="TPU", walls=3, infill=20, soft=True)
        else:
            printed(f"roller spacer {i}-{k}", spacer_tube(c, x0), (0, -90, 0), walls=3, infill=40)
    shaft(f"roller {i}", -LEFT_X, ENDS[i], c)
    for side, lab in ((1, "right"), (-1, "left")):
        bearing(f"roller {i} {lab}", side, *c)
        end = cut(xcyl(*sorted((side * DISC_X, side * (PLATE_IN - BRG_FLANGE_T))), *c, ROLLER_HUB / 2), hexbar(-60, 60, c, HEX_BORE))
        printed(f"roller end spacer {i} {lab}", end, (0, -90, 0), walls=3, infill=40)
    collar(f"roller {i} left", -LEFT_X, -PLATE_OUT, c)
    collar(f"roller {i} right", ENDS[i] - COLLAR_W, ENDS[i], c)

# ---------------------------------------------------------------- chains and sprockets (right side)
CA = PLATE_OUT + SPR_W / 2       # 69.5: sprocket bosses on the plate face
CB = CA + SPR_W                  # 84.5: two sprockets share a shaft
def sprocket(name, xc, c):
    s = fuse(xcyl(xc - SPR_PLATE / 2, xc + SPR_PLATE / 2, *c, SPR_OD / 2), xcyl(xc - SPR_W / 2, xc + SPR_W / 2, *c, SPR_BOSS_D / 2))
    bought(f"sprocket {name}", cut(s, hexbar(-100, 100, c)), "REV-41-1338 10 tooth #25", "sourced")
def chain(name, xc, centres, links):
    band = prism(hull([(c, SPR_PD / 2 + CHAIN_H / 2) for c in centres], 48), xc - CHAIN_W / 2, xc + CHAIN_W / 2)
    band = cut(band, prism(hull([(c, SPR_PD / 2 - CHAIN_H / 2) for c in centres], 48), xc - 10, xc + 10))
    bought(name, band, f"REV-41-1365 #25 chain, {links} links", "computed")
sprocket("motor", CA, MOTOR); sprocket("roller 1", CA, R1); sprocket("roller 2 a", CA, R2)
sprocket("roller 2 b", CB, R2); sprocket("roller 3", CB, R3)
chain("chain motor to rollers 1 and 2", CA, [MOTOR, R1, R2], CHAIN_A_LINKS)
chain("chain roller 2 to 3", CB, [R2, R3], CHAIN_B_LINKS)
spacer3 = cut(xcyl(PLATE_OUT, CB - SPR_W / 2, *R3, 6.0), hexbar(-100, 100, R3, HEX_BORE))
printed("sprocket spacer roller 3", spacer3, (0, -90, 0), walls=4, infill=60)

# chain tensioner: a fixed shoe on the long run of chain A, set in a slot
_run = (R1[0] - MOTOR[0], R1[1] - MOTOR[1])
_len = hypot(*_run)
_out = (-_run[1] / _len, _run[0] / _len)
_p = add(MOTOR, _run, (170.0 - MOTOR[1]) / _run[1])
IDLER = add(_p, _out, SPR_PD / 2 + CHAIN_H / 2 + 4.05)
IDLER_IN, IDLER_OUT = add(IDLER, _out, -3.5), add(IDLER, _out, 1.5)
def ring_x(x0, x1, c, r, ri):
    return cut(xcyl(x0, x1, *c, r), xcyl(x0, x1, *c, ri))
SHOE_X = CA + CHAIN_W / 2 + 0.4                 # past the chain, so the washer is clear of it
printed("chain tensioner shoe", ring_x(PLATE_OUT, SHOE_X, IDLER, 4.0, 1.7), (0, -90, 0), infill=80, walls=6)
bought("washer tensioner", ring_x(SHOE_X, SHOE_X + 0.7, IDLER, 4.5, 1.6), "M3 washer 9 mm OD")
screw("tensioner", SHOE_X + 0.7, *IDLER, 1, 25)
bought("nut tensioner", cut(box(PLATE_IN - 2.4, PLATE_IN, IDLER[0] - 2.75, IDLER[0] + 2.75, IDLER[1] - 2.75, IDLER[1] + 2.75),
                            xcyl(50, 60, *IDLER, 1.5)), "M3 hex nut")
OK.append(("screw tensioner", "nut tensioner", "thread"))

# ---------------------------------------------------------------- ramp motor, across and under the floor
motor("ramp motor", PLATE_IN, 1, MOTOR, MOTOR_L2)
BR_X = 79.4                  # stub bracket's inner face: 0.4 float on the sprocket between boss and bearing flange
BR_W = 5.0
STUB_END = BR_X + BRG_L
bought("ramp stub shaft", hexbar(PLATE_IN + MOTOR_BOSS_L - MOTOR_SOCKET, STUB_END, MOTOR), "REV-41-1347 5 mm hex, 30 mm piece", "computed")
for i, c in enumerate(motor_screw_pts(MOTOR, RAMP_A)):
    screw(f"ramp motor {i}", PLATE_OUT - MOTOR_CB, *c, 1, 10)
BR_SEAT = 82.0
BR = [(MOTOR[0] + 23 * cos(radians(a)), MOTOR[1] + 23 * sin(radians(a))) for a in (200, 260)]   # clear of the feet's screws
br = prism(hull([(c, 5.2) for c in BR] + [(MOTOR, 8.5)]), BR_X, BR_X + BR_W)
br = fuse(br, *[xcyl(PLATE_OUT, BR_X + 0.1, *c, 4.5) for c in BR])
br = cut(br, *seat_cut(BR_X, 1, *MOTOR, BR_X + BR_W), *[xcyl(60, 90, *c, SCREW_CLEAR / 2) for c in BR],
         *[xcyl(BR_SEAT, 90, *c, CBORE_D / 2) for c in BR])
printed("ramp stub bracket", br, (0, 90, 0), walls=4, infill=50)
bought("bearing ramp stub", bearing_solid(BR_X, 1, *MOTOR), "REV-41-1326 through bore bearing short", "sourced")
for i, c in enumerate(BR):
    screw(f"stub bracket {i}", BR_SEAT, *c, 1, 25)
    insert(f"stub bracket {i}", PLATE_OUT - INSERT_L, PLATE_OUT, *c)

# ================================================================ channel floor and walls (two halves)
def arc(c, r, a0, a1, n=16):
    "Points at angle a from the +Z axis toward +Y."
    return [(c[0] + r * sin(radians(a0 + (a1 - a0) * i / n)), c[1] + r * cos(radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

SWEEP = xcyl(-200, 200, *INTAKE, INTAKE_R + 0.8)
def mouth_cut(side):
    "Everything of ours in front of the funnel's rear wall (the early layout), outside the channel: balls go there."
    pts = [(x * side, 90.2 + (x - 78.2) / 1.413 - 2.8) for x in (50.0, 80.0)] + [(80.0 * side, 200.0), (50.0 * side, 200.0)]
    return Solid.extrude(Face(Wire.make_polygon([Vector(x, y, 0) for x, y in pts], close=True)), Vector(0, 0, 140.5))   # the wall's top, 5.5 in
WALL_PTS = [floor(0, -FLOOR_T), floor(0, WALL_H), floor(S_LIP - 30, WALL_H), floor(S_LIP, 36), floor(S_LIP, -FLOOR_T)]
TRAY_SCREWS = {"lower": floor(52, 24), "upper": floor(130, 14), "low": floor(24, 14)}
BEAM = floor(160, 30)
COLOUR = floor(36, 15)
# colour sensor REV-31-1557: flange outside the left plate, body inward through plate and wall, window just behind the wall face
CS_BACK = HALF_CH + 0.2 + 16.8          # |X| of the flange's back face
CS_PAD = CS_BACK - 3.0                  # |X| of the raised seat on the plate
CS_EAR = add(COLOUR, N, -16.0)          # the one screwed ear; the cable end (up the floor normal) is tied
CS_TIE = add(COLOUR, N, 13.0)
def nt(n0, n1, t0, t1, c=None):
    "Corners of a rectangle in (floor normal, floor direction) about c."
    c = c or COLOUR
    q = lambda n, t: (c[0] + n * N[0] + t * T[0], c[1] + n * N[1] + t * T[1])
    return [q(n0, t0), q(n1, t0), q(n1, t1), q(n0, t1)]
CS_HOLE = nt(-10.25, 20.0, -6.75, 6.75)   # body, plus room above it for the cable plug (size assumed)
def obround(x0, x1, c, d=6.0, long=10.0):
    "Beam hole, long up and down, so the sensor can be slid into line."
    return prism(hull([((c[0], c[1] - (long - d) / 2), d / 2), ((c[0], c[1] + (long - d) / 2), d / 2)]), x0, x1)
def gate_slot():
    "The hood's slot: everything the paddle passes, closed to open, with the hood anywhere in its travel (hood at rest)."
    pts = [G]
    for d in (0.0, TRAVEL):
        for k in range(0, 17):
            th = radians(-GATE_OPEN * k / 16)
            for r in (0.0, G_DEPTH + FLAG_UP):
                for t in (-4.0, 1.0):
                    along, up = r * sin(th) + t * cos(th), r * cos(th) - t * sin(th)
                    pts.append((G[0] + along * T[0] + up * N[0] - U[0] * d, G[1] + along * T[1] + up * N[1] - U[1] * d))
    return prism(hull([(p, 1.0) for p in pts], 16), -SLOT_HALF, SLOT_HALF)
for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    wall = prism(WALL_PTS, *sp(HALF_CH, PLATE_IN))
    fl = prism([floor(0, 0), floor(S_LIP, 0), floor(S_LIP, -FLOOR_T), floor(0, -FLOOR_T)], *sp(0.0, HALF_CH + 0.1))
    half = fuse(wall, fl)
    tools = [SWEEP, mouth_cut(side), obround(*sp(40, 70), BEAM)]
    for c in TRAY_SCREWS.values():
        tools += [xcyl(*sp(PLATE_IN - INSERT_L - 0.5, PLATE_IN + 1), *c, INSERT_HOLE / 2), xcyl(*sp(50.4, PLATE_IN), *c, SCREW_CLEAR / 2)]
    if side < 0:
        tools.append(prism(CS_HOLE, *sp(40, 70)))
    half = cut(half, *tools, *letter("R" if side > 0 else "L", side * PLATE_IN, side, floor(100, 32)[0] - side * 3.5, floor(100, 32)[1] - 5))
    printed(f"channel half {lab}", half, (0, 90 * side, 0), walls=3, infill=20)

# ================================================================ sprung hood (two halves and a strap)
def hood_profile(inner_in, outer):
    "Ball side: inner_in mm inside the running surface; back: outer mm outside it."
    pts = []
    s0 = S_LIP + 0.8
    if inner_in == 0:
        pts += [floor(s0, 0)] + arc(CC, RC, 46, 5, 10) + [hood_pt(p) for p in range(8, 66, 3)] + [hood_pt(65)]
    else:
        pts += [floor(s0, 6)] + [hood_pt(p, RH - inner_in) for p in range(3, 66, 2)] + [hood_pt(65, RH - inner_in)]
    pts += [hood_pt(p, RH + outer) for p in (65, 59, 53, 47, 44, 38, 32, 26, 20, 14, 8, 5)] + arc(CC, RC - outer, 5, 46, 10) + [floor(s0, -outer)]
    return pts

SHELL_T, FL_IN = 4.5, 15.0
HORN_SLOT_R = 20.5       # the 40 mm horn disc, about the gate axis, as the hood slides onto it
def horn_slot():
    "Through the left hood shell at X -48.5 to -43.5; then a 45 degree roof, so it prints without support."
    ends = [floor(S_GATE, -61.5), add(floor(S_GATE, -61.5), U, -TRAVEL)]
    def loop(x, r):
        return Wire.make_polygon([Vector(x, y, z) for y, z in hull([(c, r) for c in ends])], close=True)
    roof = Solid.make_loft([loop(-43.5, HORN_SLOT_R), loop(-29.5, HORN_SLOT_R - 14.0)], True)
    return [prism(hull([(c, HORN_SLOT_R) for c in ends]), -48.5, -43.5), roof]
FL_X0, FL_X1 = 50.0, 55.0
PIN_PHI = (16.0, 56.0)
PINS = [hood_pt(p, RH - 8.0) for p in PIN_PHI]
# the two halves are joined under the crest, below where the paddle goes
STRAP_S, PAD_T, STRAP_T = (188.8, 200.0), 7.0, 4.0     # along the floor; the back of the pad below it; the strap
STRAP_S_SCREW, STRAP_X = 194.4, (9.0, 21.0)
def crest_box(h0, h1, x0, x1):
    return prism([floor(STRAP_S[0], h0), floor(STRAP_S[1], h0), floor(STRAP_S[1], h1), floor(STRAP_S[0], h1)], x0, x1)
for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    shell = prism(hood_profile(0, SHELL_T), *sp(0.0, FL_X0 + 0.1))
    fl = prism(hood_profile(FL_IN, SHELL_T), *sp(FL_X0, FL_X1))
    h = fuse(shell, fl, crest_box(-PAD_T, -SHELL_T + 0.3, *sp(0.0, FL_X1)))
    tools = []
    for c in PINS:
        tools.append(xcyl(*sp(FL_X1 - INSERT_L, FL_X1 + 1), *c, INSERT_HOLE / 2))
    q = floor(STRAP_S_SCREW, -PAD_T)
    for x in STRAP_X:
        tools.append(Solid.make_cylinder(INSERT_HOLE / 2, INSERT_L + 0.3, Plane(origin=(side * x, q[0], q[1]), z_dir=(0, N[0], N[1]))))
    h = cut(h, gate_slot(), *tools, *(horn_slot() if side < 0 else []), *letter("R" if side > 0 else "L", side * FL_X1, side, hood_pt(36, RH - 6)[0] - side * 3.5, hood_pt(36, RH - 6)[1] - 5))
    printed(f"hood half {lab}", h, (0, 90 * side, 0), walls=4, infill=25, moves="hood")
strap = crest_box(-PAD_T - STRAP_T, -PAD_T, -28.0, 28.0)
for side, lab in ((1, "right"), (-1, "left")):
    for j, x in enumerate(STRAP_X):
        q = floor(STRAP_S_SCREW, -PAD_T)
        pl = Plane(origin=(side * x, q[0], q[1]), z_dir=(0, N[0], N[1]))
        strap = cut(strap, Solid.make_cylinder(SCREW_CLEAR / 2, 14.0, Plane(origin=(side * x, *floor(STRAP_S_SCREW, -PAD_T - STRAP_T - 2)), z_dir=(0, N[0], N[1]))))
        ins = cut(Solid.make_cylinder(INSERT_HOLE / 2, INSERT_L, pl), Solid.make_cylinder(1.5, INSERT_L, pl))
        bought(f"insert hood strap {lab} {j}", ins, "M3 heat-set insert, 4 long", moves="hood")
        seat = floor(STRAP_S_SCREW, -PAD_T - STRAP_T)
        head = Solid.make_cylinder(2.75, 3.0, Plane(origin=(side * x, seat[0], seat[1]), z_dir=(0, -N[0], -N[1])))
        shank = Solid.make_cylinder(1.5, 8.0, Plane(origin=(side * x, seat[0], seat[1]), z_dir=(0, N[0], N[1])))
        bought(f"screw hood strap {lab} {j}", fuse(head, shank), "M3x8 socket head", moves="hood")
printed("hood joint strap", strap, (46, 0, 0), infill=40, moves="hood")

# ---------------------------------------------------------------- hood guide pins, band posts, bands
ANCHORS = [add(c, U, -60.0) for c in PINS]
SPARE_ANCHORS = [add(c, U, -d) for c in PINS for d in (48.0, 74.0)]     # other places for the post: pick the pull by test
def sleeve(x0, x1, c):
    return cut(xcyl(x0, x1, *c, 3.0), xcyl(x0, x1, *c, SCREW_CLEAR / 2 - 0.1))
def washer(x0, x1, c):
    return cut(xcyl(x0, x1, *c, 4.5), xcyl(x0, x1, *c, 1.6))
for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    for i, c in enumerate(PINS):
        printed(f"sleeve guide {lab} {i}", sleeve(*sp(FL_X1, 62.3), c), (0, 90, 0), walls=8, infill=80, moves="hood")
        bought(f"washer guide {lab} {i}", washer(*sp(62.3, 63.0), c), "M3 washer 9 mm OD", moves="hood")
        printed(f"sleeve band {lab} {i}", sleeve(*sp(63.0, 70.3), c), (0, 90, 0), walls=8, infill=80, moves="hood")
        bought(f"washer cap {lab} {i}", washer(*sp(70.3, 71.0), c), "M3 washer 9 mm OD", moves="hood")
        screw(f"hood pin {lab} {i}", side * 71.0, *c, side, 20, moves="hood")
        insert(f"hood pin {lab} {i}", *sp(FL_X1 - INSERT_L, FL_X1), *c, moves="hood")
        a = ANCHORS[i]
        printed(f"sleeve anchor {lab} {i}", sleeve(*sp(PLATE_OUT, 69.3), a), (0, 90, 0), walls=8, infill=80)
        bought(f"washer anchor {lab} {i}", washer(*sp(69.3, 70.0), a), "M3 washer 9 mm OD")
        screw(f"band post {lab} {i}", side * 70.0, *a, side, 12)
        insert(f"band post {lab} {i}", *sp(PLATE_OUT - INSERT_L, PLATE_OUT), *a)

# ================================================================ gate
def tn(t, n):
    return (G[0] + t * T[0] + n * N[0], G[1] + t * T[1] + n * N[1])
tip = G_DEPTH + FLAG_UP
HORN_D, HORN_T = 40.0, 3.5        # sourced REV-41-1828 drawing: disc, and a 9 dia x 3.5 boss on the servo side
HX0 = SPLINE_TIP_X                # computed: horn face toward the servo, at the spline tip
HX1 = HX0 + HORN_T                # face against the flag
HORN_HOLES = [tn(0, -8.0), tn(6.93, -4.0)]     # sourced: two of its tapped M3 holes, 60 degrees apart at radius 8
# every hole of the horn, (t, n) about the axis, turned as fitted
_TAP = [(0, 8), (4.6, 8), (6.9, 4), (6.9, 12), (9.2, 0), (13.9, 0)]
HORN_TAPPED = sorted({(a * u, b * v) for u, v in _TAP for a in (1, -1) for b in (1, -1)})
HORN_CLEAR = [(0, 16), (0, -16), (13.9, 8), (13.9, -8), (-13.9, 8), (-13.9, -8)]
FLAG_SEAT = HX1 + 4.8
bar = prism([tn(-4, -4), tn(4, -4), tn(4, 4), tn(-4, 4)], HX1, PLATE_IN - 0.5)
journal = xcyl(PLATE_IN - 1.0, PLATE_OUT, *G, 4.0)
flange = prism([tn(-4, -11.5), tn(8, -11.5), tn(11, -7.5), tn(11, 4.5), tn(-4, 4.5)], HX1, HX1 + 6.0)   # flat on the print face
paddle = prism([tn(-4, 0), tn(1, 0), tn(1, tip), tn(-4, tip)], -PADDLE_HALF, PADDLE_HALF)
flag = cut(fuse(bar, journal, flange, paddle), xcyl(HX1, HX1 + 3.0, *G, 3.5),
           *[xcyl(HX1 - 1, HX1 + 7, *c, SCREW_CLEAR / 2) for c in HORN_HOLES],
           *[xcyl(FLAG_SEAT, HX1 + 30, *c, CBORE_D / 2) for c in HORN_HOLES])
printed("gate flag", flag, (-44, 0, 0), walls=5, infill=60, moves="gate")
horn = fuse(xcyl(HX0, HX1, *G, HORN_D / 2), xcyl(HX0 - 3.5, HX0 + 0.1, *G, 4.5))
horn = cut(horn, xcyl(HX0 - 4, HX0, *G, SPLINE_D / 2), xcyl(HX0 - 4, HX1, *G, 1.6), xcyl(HX1 - 2.25, HX1 + 1, *G, 4.25),
           *[xcyl(-55, -40, *tn(t, n), 1.5) for t, n in HORN_TAPPED],
           *[xcyl(-55, -40, *tn(t, n), 1.6) for t, n in HORN_CLEAR])
bought("servo horn", horn, "REV-41-1828 aluminium servo horn V2", "sourced", moves="gate")
CS_SEAT = HX1 - 2.25      # the horn's counterbore floor
centre = fuse(xcyl(CS_SEAT, CS_SEAT + 3.0, *G, 2.75), xcyl(CS_SEAT - 6.0, CS_SEAT + 0.1, *G, 1.5))
bought("screw horn centre", centre, "M3x6 socket head (sold with the horn)", "assumed", moves="gate")
for i, c in enumerate(HORN_HOLES):
    screw(f"flag to horn {i}", FLAG_SEAT, *c, 1, 8, moves="gate")
OK.append(("screw flag to horn *", "servo horn", "thread"))
# servo through the left plate, ears on its outer face
L, W, H = SERVO
ec = 10 - L / 2          # case centre along t: the shaft is 10 from one end
case_top = SPLINE_TIP_X - 5.7          # sourced: top of case 5.7 below the spline tip
body = prism([tn(10 - L, -W / 2), tn(10, -W / 2), tn(10, W / 2), tn(10 - L, W / 2)], case_top - H, case_top)
ears = prism([tn(ec - SERVO_EARS / 2, -W / 2), tn(ec + SERVO_EARS / 2, -W / 2), tn(ec + SERVO_EARS / 2, W / 2), tn(ec - SERVO_EARS / 2, W / 2)], -PLATE_OUT - SERVO_EAR_T, -PLATE_OUT)
EAR_HOLES = [tn(ec + a * EAR_T_OFF, b * EAR_N_OFF) for a in (-1, 1) for b in (-1, 1)]
servo = fuse(body, ears, xcyl(case_top - 0.1, SPLINE_TIP_X - SPLINE_L, *G, 4.5), xcyl(SPLINE_TIP_X - SPLINE_L - 0.1, SPLINE_TIP_X, *G, SPLINE_D / 2))
slots = []
for a in (-1, 1):
    for b in (-1, 1):
        h, e = ec + a * EAR_T_OFF, ec + a * (SERVO_EARS / 2 + 1)
        slots.append(prism([tn(h, b * EAR_N_OFF - 1.15), tn(e, b * EAR_N_OFF - 1.15), tn(e, b * EAR_N_OFF + 1.15), tn(h, b * EAR_N_OFF + 1.15)], -80, -55))
servo = cut(servo, *[xcyl(-80, -55, *c, 2.25) for c in EAR_HOLES], *slots, xcyl(SPLINE_TIP_X - 6, SPLINE_TIP_X + 1, *G, 1.5))
bought("gate servo", servo, "REV-41-3334 Smart Robot Servo V2", "sourced")
for i, c in enumerate(EAR_HOLES):
    bought(f"washer servo ear {i}", cut(xcyl(-PLATE_OUT - SERVO_EAR_T - 0.5, -PLATE_OUT - SERVO_EAR_T, *c, 3.5),
                                        xcyl(-80, -55, *c, 1.6)), "M3 washer 7 mm OD")
    screw(f"servo ear {i}", -PLATE_OUT - SERVO_EAR_T - 0.5, *c, -1, 8)
    insert(f"servo ear {i}", -PLATE_OUT, -PLATE_OUT + INSERT_L, *c)

# ================================================================ sensors
def beam_box(side):
    return box(*sorted((side * PLATE_OUT, side * (PLATE_OUT + 8))), BEAM[0] - 5, BEAM[0] + 5, BEAM[1] - 10, BEAM[1] + 10)
TIE_W, TIE_T = 2.5, 1.1        # 2.5 mm zip ties
BEAM_TIE_Z = 14.0              # tie holes above and below the beam hole
def v_groove(side, along, a0, a1, c):
    "Triangular groove in the plate's inner face, 5 wide 2.5 deep, for a tie to run behind the channel wall. along = unit (y, z)."
    across = (-along[1], along[0])
    pts = []
    for a in (a0, a1):
        base = add(c, along, a)
        pts.append([Vector(side * (PLATE_IN - 0.01), *add(base, across, -2.5)), Vector(side * (PLATE_IN - 0.01), *add(base, across, 2.5)),
                    Vector(side * (PLATE_IN + 2.5), *base)])
    return Solid.make_loft([Wire.make_polygon(p, close=True) for p in pts], True)
def tie(name, side, p, q, face):
    "A tie from the plate's inner groove, through the holes at p and q, over the part whose back face is at |X| = face."
    v = (q[0] - p[0], q[1] - p[1])
    ln = hypot(*v)
    u = (v[0] / ln, v[1] / ln)
    w = (-u[1] * TIE_W / 2, u[0] * TIE_W / 2)
    def strip(a, b, x0, x1):
        return prism([add(a, w), add(b, w), add(b, w, -1), add(a, w, -1)], *sorted((side * x0, side * x1)))
    x_in = PLATE_IN + 0.3
    s = fuse(strip(add(p, u, -0.6), add(q, u, 0.6), face, face + TIE_T),
             strip(add(p, u, -0.6), add(p, u, 0.6), x_in, face + 0.1),
             strip(add(q, u, -0.6), add(q, u, 0.6), x_in, face + 0.1),
             strip(p, q, x_in, x_in + TIE_T))
    bought(f"zip tie {name}", s, "2.5 mm zip tie", "assumed")
for side, lab in ((1, "right"), (-1, "left")):
    bought(f"beam sensor {lab}", beam_box(side), "Adafruit-2168 break beam (one of the pair)")
    tie(f"beam sensor {lab}", side, (BEAM[0], BEAM[1] - BEAM_TIE_Z), (BEAM[0], BEAM[1] + BEAM_TIE_Z), PLATE_OUT + 8)
# colour sensor, at its real outline: 41.5 x 15 x 3 flange, holes 32 apart, raised body to 16.8, window facing the balls
cs = fuse(prism(nt(-20.75, 20.75, -7.5, 7.5), -CS_BACK, -CS_PAD), prism(nt(-10.0, 11.4, -6.25, 6.25), -CS_PAD - 0.1, -CS_BACK + 16.8))
cs = cut(cs, *[xcyl(-90, -CS_PAD, *add(COLOUR, N, k), 1.8) for k in (-16.0, 16.0)])
bought("colour sensor", cs, "REV-31-1557 Color Sensor V3", "sourced")
screw("colour sensor", -CS_BACK, *CS_EAR, -1, 8)
insert("colour sensor", -CS_PAD, -CS_PAD + INSERT_L, *CS_EAR)
CS_TIES = [add(CS_TIE, T, -9.6), add(CS_TIE, T, 9.6)]
tie("colour sensor", -1, CS_TIES[0], CS_TIES[1], CS_BACK)

# 4th piece: a second break beam ahead of the channel, low enough to stay under the intake's fingers,
# carried outside the funnel wall on an arm from each side plate
FULL = floor(-16, 12)
ARM_SCREWS = [(14.0, 101.0), (32.0, 101.0)]
ARM_X = 90.0                              # inner face of the arm: it goes round the outside of the funnel's rear wall
for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    arm = fuse(prism(hull([(c, 6.0) for c in ARM_SCREWS]), *sp(PLATE_OUT, ARM_X + 0.1)),
               prism(hull([(c, 6.0) for c in ARM_SCREWS] + [(FULL, 6.0), ((FULL[0], FULL[1] - 16), 5.0), ((FULL[0], FULL[1] + 16), 5.0)]), *sp(ARM_X, ARM_X + 6)))
    ch = "R" if side > 0 else "L"
    clear_cs = [prism(nt(-21.25, 21.25, -8.3, 8.3), -CS_BACK - 1.6, -PLATE_OUT + 0.1)] if side < 0 else []
    arm = cut(arm, *[xcyl(*sp(55, 120), *c, SCREW_CLEAR / 2) for c in ARM_SCREWS],
              *[xcyl(*sp(PLATE_OUT + 6, 120), *c, CBORE_D / 2) for c in ARM_SCREWS], obround(*sp(55, 120), FULL), *clear_cs,
              *[obround(*sp(55, 120), (FULL[0], FULL[1] + z), 3.5, 8.0) for z in (-14.0, 14.0)],   # zip tie slots round the sensor
              *letter(ch, side * (ARM_X + 6), side, 55.0 - side * 3.5, 84.0))
    printed(f"full sensor arm {lab}", arm, (0, 90 * side, 0), walls=4, infill=30)
    bought(f"full sensor {lab}", box(*sp(ARM_X + 6, ARM_X + 14), FULL[0] - 5, FULL[0] + 5, FULL[1] - 10, FULL[1] + 10), "Adafruit-2168 break beam (second pair)")
    for i, c in enumerate(ARM_SCREWS):
        screw(f"full arm {lab} {i}", side * (PLATE_OUT + 6), *c, side, 12)
        insert(f"full arm {lab} {i}", *sp(PLATE_OUT - INSERT_L, PLATE_OUT), *c)

# ================================================================ lid
LID_H = 145.0
LID_T = 5.0
SWEEP_ = xcyl(-200, 200, *INTAKE, INTAKE_R + 0.8)
LID_S = (38.0, 142.0)
lid = prism([floor(LID_S[0], LID_H), floor(LID_S[1], LID_H), floor(LID_S[1], LID_H + LID_T), floor(LID_S[0], LID_H + LID_T)], -PLATE_IN, PLATE_IN)
LID_S_SCREWS = (134.0, 52.0)   # both inside the lid's length, so both tabs are one part with it
LID_SCREWS = [floor(s, 122) for s in LID_S_SCREWS]   # above the chain runs
tabs = []
for side in (1, -1):
    for s in LID_S_SCREWS:
        tabs.append(prism([floor(s - 7, 116), floor(s + 7, 116), floor(s + 7, LID_H + 0.1), floor(s - 7, LID_H + 0.1)], *sorted((side * 50.0, side * PLATE_IN))))
lid = fuse(lid, *tabs)
tools = [xcyl(*sorted((side * (PLATE_IN - INSERT_L - 0.5), side * 57)), *c, INSERT_HOLE / 2) for side in (1, -1) for c in LID_SCREWS]
tools += [xcyl(*sorted((side * 49.0, side * 57)), *c, SCREW_CLEAR / 2) for side in (1, -1) for c in LID_SCREWS]
for s in range(48, 135, 28):
    for x in (-24.0, 24.0):
        tools.append(prism([floor(s, LID_H - 6), floor(s + 16, LID_H - 6), floor(s + 16, LID_H + 9), floor(s, LID_H + 9)], x - 17, x + 17))
tools.append(xcyl(52.5, 60, 116.8, 254.0, 23.0))   # clear of the intake motor
printed("lid", cut(lid, SWEEP_, *tools), (226, 0, 0), infill=20)

# ================================================================ side plates
REAR_RAIL_Y = -207.5          # robot's rear cross rail (../robot/interfaces.md): a third foot, to brace the flywheel head
FEET_Y = [RAIL_Y[0], RAIL_Y[1], REAR_RAIL_Y]
# a tie from each side plate, high up, to the drive's rear inner plate (|X| 155..161): without it the head shook
TIE_Y = (-81.0, -63.0)        # between the middle foot and the ramp stub bracket, so the launcher still lifts straight up
TIE_X1 = 155.0                # the drive plate's inboard face
TIE_Z = (188.0, 220.0, 162.0)     # underside; top at the launcher; bottom of the flange on the drive's plate
TIE_UP_X, TIE_Y_MID = 68.0, sum(TIE_Y) / 2
TIE_DRIVE_PTS = [(TIE_Y_MID - 4.0, 170.0), (TIE_Y_MID + 4.0, 170.0)]
FOOT_OFF = (-5.0, 17.0)      # upright from the rail centre line, toward +Y: clear of chain A
def foot_screw_pt(y):
    return (y + 6.0, RAIL_TOP + 25.0)
ZIPS = [(14.0, 112.0), (-62.0, 150.0), (-98.0, 185.0)]   # pairs of tie holes for the leads
LEAD = (-22.0, 156.0)        # right break beam's lead goes in here, under the floor, inside the chain loop
def side_plate(side):
    sp = lambda a, b: sorted((side * a, side * b))
    circles = [(A, 14), (MG, 14), (MOTOR, 24), (R1, 10), (R2, 10), (R3, 10), (G, 12), (COLOUR, 11), (TRAY_SCREWS["low"], 7)]
    circles += [(c, 7) for c in BRACE_SCREWS]
    circles += [(CS_TIE, 6)] + [(c, 7) for c in [(BEAM[0], BEAM[1] - BEAM_TIE_Z), (BEAM[0], BEAM[1] + BEAM_TIE_Z)]]
    circles += [((y + o, RAIL_TOP + 8), 8) for y in FEET_Y for o in (0.5 if y == REAR_RAIL_Y else -4, 16)]   # rear: not behind Y -215, the 18 in limit
    circles += [(foot_screw_pt(y), 7) for y in FEET_Y] + [(c, 7) for c in ARM_SCREWS + SPARE_ANCHORS + ZIPS] + [(IDLER, 8), (LEAD, 6)]
    circles += [(c, 7) for c in STANDOFFS + LID_SCREWS + ANCHORS + BR + EAR_HOLES]
    circles += [(CS_EAR, 6.4)]
    circles += [(c, 8) for c in PINS] + [(add(c, U, TRAVEL), 8) for c in PINS]
    circles += [((-206.0, 97.2), 6), ((-205.0, 180.0), 7), ((-180.0, 254.0), 7)]     # the leg back to the rear rail
    p = prism(hull(circles), *sp(PLATE_IN, PLATE_OUT))
    # the tab the tie's screw goes down through: stands on the outer face, prints upward
    p = fuse(p, box(*sp(PLATE_OUT - 0.1, TIE_UP_X + 6), *TIE_Y, TIE_Z[1], TIE_Z[1] + 7))
    if side < 0:
        p = fuse(p, *[prism(nt(n0, n1, -t, t), -CS_PAD, -PLATE_OUT + 0.1) for n0, n1, t in ((-20.75, 20.75, 8.0),)])   # colour sensor's seat
    tools = [SWEEP, mouth_cut(side), xcyl(-200, 200, 116.8, 254.0, 25.0)]   # intake sweep and intake motor (layout)
    def thru(c, d):
        tools.append(xcyl(*sp(PLATE_IN - 1, PLATE_OUT + 1), *c, d / 2))
    def ins(c):
        tools.append(xcyl(*sp(PLATE_IN - 1, PLATE_OUT + 1), *c, INSERT_HOLE / 2))
    def cbore(c):
        thru(c, SCREW_CLEAR)
        tools.append(xcyl(*sp(PLATE_OUT - CBORE_H, PLATE_OUT + 1), *c, CBORE_D / 2))
    for c in (A, MG, R1, R2, R3):
        tools.extend(seat_cut(PLATE_IN, side, *c, PLATE_OUT))
    thru(G, 8.3) if side > 0 else None
    for c in STANDOFFS + ANCHORS + SPARE_ANCHORS + ARM_SCREWS + BRACE_SCREWS:
        ins(c)
    for c in ZIPS:
        thru((c[0], c[1] - 4), 4.0); thru((c[0], c[1] + 4), 4.0)
    for c in list(TRAY_SCREWS.values()) + LID_SCREWS:
        cbore(c)
    for y in FEET_Y:
        ins(foot_screw_pt(y))
    for c in PINS:
        q = add(c, U, TRAVEL)
        w = SLOT_W / 2
        e = (-U[1] * w, U[0] * w)
        tools.append(prism([add(c, e), add(q, e), add(q, e, -1), add(c, e, -1)], *sp(PLATE_IN - 1, PLATE_OUT + 1)))
        thru(c, SLOT_W); thru(q, SLOT_W)
    def tie_hole(c, along):
        across = (-along[1], along[0])
        q = lambda a, b: add(add(c, along, a), across, b)
        tools.append(prism([q(-1.5, -1.7), q(1.5, -1.7), q(1.5, 1.7), q(-1.5, 1.7)], *sp(PLATE_IN - 1, CS_PAD + 1)))
    for k in (-1, 1):
        tie_hole((BEAM[0], BEAM[1] + k * BEAM_TIE_Z), (0, 1))
    tools.append(v_groove(side, (0, 1), -BEAM_TIE_Z, BEAM_TIE_Z, BEAM))
    tools.append(obround(*sp(PLATE_IN - 1, PLATE_OUT + 1), BEAM))
    if side > 0:
        thru(MOTOR, BOSS_HOLE)
        e = (-_out[1] * SCREW_CLEAR / 2, _out[0] * SCREW_CLEAR / 2)
        tools.append(prism([add(IDLER_IN, e), add(IDLER_OUT, e), add(IDLER_OUT, e, -1), add(IDLER_IN, e, -1)], *sp(PLATE_IN - 1, PLATE_OUT + 1)))
        thru(IDLER_IN, SCREW_CLEAR); thru(IDLER_OUT, SCREW_CLEAR)
        thru(LEAD, 5.0)
        for c in motor_screw_pts(MOTOR, RAMP_A):
            thru(c, SCREW_CLEAR)
            tools.append(xcyl(*sp(PLATE_OUT - MOTOR_CB, PLATE_OUT + 1), *c, CBORE_D / 2))
        for c in BR:
            ins(c)
    else:
        rr = 39.5 / 2 / cos(pi / 6)      # the ramp motor backs out through here (38 AF, 38.8 end cap), and its lead leaves
        tools.append(prism([(MOTOR[0] + rr * cos(i * pi / 3 + pi / 2), MOTOR[1] + rr * sin(i * pi / 3 + pi / 2)) for i in range(6)], -70, -50))
        tools.append(prism([tn(10 - L - 0.3, -W / 2 - 0.3), tn(10.3, -W / 2 - 0.3), tn(10.3, W / 2 + 0.3), tn(10 - L - 0.3, W / 2 + 0.3)], -70, -50))
        for c in EAR_HOLES:
            ins(c)
        tools.append(xcyl(-CS_PAD, -CS_PAD + INSERT_L + 2.0, *CS_EAR, INSERT_HOLE / 2))
        tools.append(prism(CS_HOLE, -CS_PAD - 1, -PLATE_IN + 1))
        for c in CS_TIES:
            tie_hole(c, T)
        tools.append(v_groove(side, T, -9.6, 9.6, CS_TIE))
    tools += letter("R" if side > 0 else "L", side * PLATE_OUT, side, -84.0 - side * 3.5, 170.0)
    tools.append(Solid.make_cylinder(SCREW_CLEAR / 2, 12, Plane((side * TIE_UP_X, TIE_Y_MID, TIE_Z[1] - 1))))
    return cut(p, *tools)
for side, lab in ((1, "right"), (-1, "left")):
    printed(f"side plate {lab}", side_plate(side), (90, -74 * side, 90 * side), walls=4, infill=30)

# tray and lid screws
for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    for k, c in list(TRAY_SCREWS.items()) + [("lid a", LID_SCREWS[0]), ("lid b", LID_SCREWS[1])]:
        screw(f"{k} {lab}", side * (PLATE_OUT - CBORE_H), *c, side, 8)
        insert(f"{k} {lab}", *sp(PLATE_IN - INSERT_L, PLATE_IN), *c)

# ================================================================ feet, cross rails, bench stands
def rail(y):
    r = box(-112.5, 112.5, y - RAIL / 2, y + RAIL / 2, RAIL_TOP - RAIL, RAIL_TOP)
    z0, z1 = RAIL_TOP - RAIL, RAIL_TOP
    tools = []
    for zz, d in ((z1, -1), (z0, 1)):
        tools += [box(-113, 113, y - 1.7, y + 1.7, *sorted((zz, zz + d * 1.2))), box(-113, 113, y - 3.0, y + 3.0, *sorted((zz + d * 1.2, zz + d * 4.0)))]
    return cut(r, *tools)
def nut(x, y, z0):
    return cut(box(x - 2.75, x + 2.75, y - 2.75, y + 2.75, z0, z0 + 2.4), Solid.make_cylinder(1.5, 2.4, Plane((x, y, z0))))
def zscrew(x, y, seat, up, length):
    head = Solid.make_cylinder(2.75, 3.0, Plane(origin=(x, y, seat), z_dir=(0, 0, -up)))
    shank = Solid.make_cylinder(1.5, length, Plane(origin=(x, y, seat), z_dir=(0, 0, up)))
    return fuse(head, shank)
for j, y in enumerate(FEET_Y):
    if j < 2:
        bought(f"cross rail {j}", rail(y), "REV-41-1431 15 mm extrusion 225 mm (robot: frame cross rail)", "sourced")
    for side, lab in ((1, "right"), (-1, "left")):
        sp = lambda a, b: sorted((side * a, side * b))
        z0 = RAIL_TOP
        ya, yb = y + FOOT_OFF[0], y + FOOT_OFF[1]
        ft = fuse(box(*sp(PLATE_OUT, PLATE_OUT + 6), ya, yb, z0, z0 + 32),
                  box(*sp(PLATE_OUT, PLATE_OUT + 24), ya, yb, z0, z0 + 8))
        fx = side * (PLATE_OUT + (16 if j == 1 and side > 0 else 11))      # right middle: clear of chain A, so a straight driver reaches it
        fc = foot_screw_pt(y)
        ft = cut(ft, xcyl(*sp(55, 90), *fc, SCREW_CLEAR / 2), Solid.make_cylinder(SCREW_CLEAR / 2, 10, Plane((fx, y, z0 - 1))),
                 *letter("R" if side > 0 else "L", side * (PLATE_OUT + 6), side, fc[0] - side * 3.5, z0 + 10))
        if j == 1 and side < 0:       # the ramp motor backs out past here
            ft = cut(ft, box(-86.0, -62.0 + 0.01, y - 30.0, -13.4, 106.0, 124.0))
        printed(f"foot {j} {lab}", ft, (-90, 0, 0) if j == 1 and side < 0 else (90, 0, 0), walls=4, infill=50)
        screw(f"foot {j} {lab} side", side * (PLATE_OUT + 6), *fc, side, 12)
        insert(f"foot {j} {lab}", *sp(PLATE_OUT - INSERT_L, PLATE_OUT), *fc)
        bought(f"screw foot {j} {lab} down", zscrew(fx, y, z0 + 8, -1, 12), "M3x12 socket head")
        bought(f"nut foot {j} {lab}", nut(fx, y, z0 - 3.6), "M3 extrusion nut")
        if j == 2:
            continue
        # bench stand
        sx = side * 95.0
        zr = RAIL_TOP - RAIL
        st = box(sx - 15, sx + 15, y - 20, y + 20, zr - STAND_H, zr)
        st = cut(st, Solid.make_cylinder(SCREW_CLEAR / 2, 10, Plane((sx, y, zr - 8))),
                 Solid.make_cylinder(CBORE_D / 2, STAND_H - 5, Plane((sx, y, zr - STAND_H))),
                 *[Solid.make_cylinder(2.25, STAND_H, Plane((sx, y + dy, zr - STAND_H))) for dy in (-13, 13)])
        printed(f"bench stand {j} {lab}", st, (0, 0, 0), walls=4, infill=15)
        bought(f"screw stand {j} {lab}", zscrew(sx, y, zr - 5, 1, 8), "M3x8 socket head")
        bought(f"nut stand {j} {lab}", nut(sx, y, zr + 1.2), "M3 extrusion nut")

# ---------------------------------------------------------------- head ties, to the drive's rear inner plate
for side, lab in ((1, "right"), (-1, "left")):
    sp = lambda a, b: sorted((side * a, side * b))
    z0, z1, zf = TIE_Z
    tie = yprism([(side * x, z) for x, z in ((PLATE_OUT, z0), (TIE_X1 - 4, z0), (TIE_X1 - 4, zf), (TIE_X1, zf), (TIE_X1, 208.0),
                                             (TIE_X1 - 4, 208.0), (TIE_UP_X + 8, z1), (PLATE_OUT, z1))], *TIE_Y)
    top = (side * TIE_UP_X, TIE_Y_MID)
    tools = [Solid.make_cylinder(INSERT_HOLE / 2, 6.0, Plane((*top, z1 - 6.0))),
             xcyl(*sp(TIE_X1 - 4.5, TIE_X1 + 1), -69.5, 203.0, 6.8)]      # round the boss of the drive's hub screw
    for c in TIE_DRIVE_PTS:
        tools.append(xcyl(*sp(TIE_X1 - 5, TIE_X1 + 1), *c, SCREW_CLEAR / 2))
    printed(f"head tie {lab}", cut(tie, *tools), (90, 0, 0), walls=5, infill=40)
    bought(f"insert head tie {lab}", cut(Solid.make_cylinder(INSERT_HOLE / 2, INSERT_L, Plane((*top, z1 - INSERT_L))),
                                         Solid.make_cylinder(1.5, INSERT_L, Plane((*top, z1 - INSERT_L)))), "M3 heat-set insert, 4 long")
    bought(f"screw head tie {lab} top", zscrew(*top, z1 + 7, -1, 10), "M3x10 socket head")
    holes = []
    for i, c in enumerate(TIE_DRIVE_PTS):
        holes.append(xcyl(*sp(TIE_X1, TIE_X1 + INSERT_L + 0.8), *c, INSERT_HOLE / 2))   # 0.8 spare for the screw's tip
        screw(f"head tie {lab} drive {i}", side * (TIE_X1 - 4), *c, -side, 8)
        insert(f"head tie {lab} drive {i}", *sp(TIE_X1, TIE_X1 + INSERT_L), *c)
    CUTS.append((f"drive: rear inner plate {lab}", fuse(*holes) if len(holes) == 1 else Compound(holes), "inserts for the head tie"))
    # the drive's plate where the tie sits, for this module's own checks (left out of the robot)
    PARTS.append({"name": f"stand in drive rear plate {lab}", "kind": "field", "stand_in": True,
                  "solid": cut(box(*sp(TIE_X1, TIE_X1 + 6), TIE_Y_MID - 15, TIE_Y_MID + 15, 152.0, 212.0), *holes)})

# ================================================================ fit coupon (print first)
cp = box(250, 320, 0, 30, 0, 8)
cyl = lambda x, y, z0, h, r: Solid.make_cylinder(r, h, Plane((x, y, z0)))
cp = cut(cp, cyl(260, 9, -1, 10, BEARING_SEAT / 2), cyl(274, 9, -1, 10, 8.3 / 2), cyl(286, 9, 3, 6, INSERT_HOLE / 2),
         cyl(296, 9, -1, 10, SCREW_CLEAR / 2), cyl(296, 9, 8 - CBORE_H, 5, CBORE_D / 2),
         box(304, 316 , 9 - SLOT_W / 2, 9 + SLOT_W / 2, -1, 9),
         Solid.extrude(Face(Wire.make_polygon([Vector(u, v, -1) for u, v in hexpts((260, 22), HEX_BORE)], close=True)), Vector(0, 0, 10)))
printed("fit coupon PETG", cp, (0, 0, 0), infill=25, poses=["fit coupon"])
cp2 = cut(cyl(340, 15, 0, SLOT_L, ROLLER_HUB / 2), Solid.extrude(Face(Wire.make_polygon([Vector(u, v, -1) for u, v in hexpts((340, 15), HEX_BORE)], close=True)), Vector(0, 0, SLOT_L + 2)))
printed("fit coupon TPU bore", cp2, (0, 0, 0), material="TPU", poses=["fit coupon"])

# ================================================================ balls and poses
def path(s, r, d=0.0):
    "Ball centre at path position s (mm along the floor from the entrance) on the rigid floor and crest."
    if s <= S46:
        return floor(s, r + BALL_GAP)
    a = 46 - degrees((s - S46) / RC)
    n = (sin(radians(a)), cos(radians(a)))
    return add(CC, n, RC + r + BALL_GAP)

def on_hood(phi, r, d):
    c = hood_pt(phi, RH - r - BALL_GAP)
    return add(c, U, d)

def lift(r):
    return max(0.0, min(TRAVEL, WHEEL_D / 2 + 2 * r - SQUEEZE - RH))

def s_of(c):
    return (c[0] - F0[0]) * T[0] + (c[1] - F0[1]) * T[1]

def touch_s(r):
    s = 0.0
    while s < S46 + radians(41) * RC:
        p = path(s, r)
        if hypot(p[0] - A[0], p[1] - A[1]) <= WHEEL_D / 2 + r:
            return s
        s += 0.25
    return s

def gate_s(r):
    "Ball resting on the mouth side of the closed paddle (t = -4)."
    face = S_GATE - 4.0
    top = FLAG_UP
    if r <= top:
        return face - r - 0.05
    return face - (r * r - (r - top) ** 2) ** 0.5 - 0.05

# ================================================================ parts of other mechanisms, as keep-outs
CAM_GAP = 3.0
R_BIG = BALLS["big nectar"] / 2
NIP = 6.35          # squeeze the way in may put on a NECTAR (assumed: the same as the launcher's)
Y_ON = 160.0        # computed: where a NECTAR on the TILES meets the 46 degree floor line
def keep(name, solid, **kw):
    PARTS.append({"name": name, "kind": "field", "solid": solid, **kw})
keep("keepout intake fingers", cut(xcyl(-163, 163, *INTAKE, INTAKE_R), xcyl(-163, 163, *INTAKE, INTAKE_CORE_R)), soft=True)
def funnel_wall(x, y, z, length, height, yaw):     # the early layout numbers, inches, x forward, y left
    return Location((-y * 25.4, x * 25.4, z * 25.4)) * (Rotation(0, 0, yaw) * box(-1.9, 1.9, -length * 12.7, length * 12.7, -height * 12.7, height * 12.7))
for side, lab in ((1, "right"), (-1, "left")):
    keep(f"keepout funnel wall rear {lab}", funnel_wall(3.55, -3.08 * side, 3.0, 2.597, 5.0, -54.72 * side))
    keep(f"keepout funnel wall front {lab}", funnel_wall(5.05, -5.22 * side, 2.15, 2.63, 3.3, -55.22 * side))
# Room a NECTAR needs on its way under the intake and in: the biggest ball less NIP of squeeze, swept along the floor.
# Nothing rigid of the intake's (core, axle) goes inside; at the layout's axle that leaves a core of INTAKE_CORE_R.
keep("keepout nectar way in", fuse(prism(hull([((230.0, R_BIG), R_BIG - NIP), ((Y_ON, R_BIG), R_BIG - NIP)], 72), -50.0, 50.0),
                                   prism(hull([((Y_ON, R_BIG), R_BIG - NIP), (floor(0, R_BIG), R_BIG - NIP)], 72), -50.0, 50.0)))
keep("keepout intake motor", xcyl(53.3, 163.8, 116.8, 254.0, 22.0))
# the hubs and switch are the drive module's (../robot); the early layout's old boxes for them are gone
keep("keepout battery", box(-45.2, 45.2, -139.7, -26.2, 15.1, 38.2))
# Room the camera must leave: the hood all the way out plus CAM_GAP, and the biggest NECTAR's way out of it
HOOD_ROOM = hull([(add(hood_pt(p, RH + SHELL_T + CAM_GAP), U, d), 0.01) for p in range(42, 66, 1) for d in (0.0, TRAVEL)])
keep("keepout hood travel", prism(HOOD_ROOM, -58.0, 58.0))
_e = (-cos(radians(65)), sin(radians(65)))
_c = on_hood(65, R_BIG, lift(R_BIG))
_w = R_BIG + CAM_GAP
_f = lambda along, side_: add(add(_c, _e, along), (-_e[1], _e[0]), side_ * _w)
keep("keepout nectar flight", prism([_f(70.0, -1), _f(130.0, -1), _f(130.0, 1), _f(70.0, 1)], -_w - 2.4, _w + 2.4))
keep("keepout camera post", box(-6.35, 6.35, -214.6, -207.0, 90.2, 230.0))

POSES = {}
BALL_AT = {}
def pose(name, hood=0.0, gate=0.0, balls=()):
    POSES[name] = {"hood": Location((0, U[0] * hood, U[1] * hood)),
                   "gate": Location((0, G[0], G[1])) * Rotation(-gate, 0, 0) * Location((0, -G[0], -G[1]))}
    BALL_AT[name] = (hood, balls)

pose("empty")
pose("fit coupon")
pose("gate half", gate=GATE_OPEN / 2)
pose("gate open", gate=GATE_OPEN)
pose("hood out", hood=TRAVEL, gate=GATE_OPEN)
for label, dia in BALLS.items():
    r = dia / 2
    d = lift(r)
    stations = [("entrance", 0, 0), ("roller 3", s_of(R3), 0), ("at gate", gate_s(r), 0), ("roller 2", s_of(R2), 0),
                ("crest", S_LIP - 4, 0), ("roller 1", min(s_of(R1), touch_s(r)), 0), ("touching wheel", touch_s(r), 0)]
    for where, at, hd in stations:
        pose(f"{label} {where}", gate=GATE_OPEN if at > gate_s(r) + 0.5 else 0, balls=[(label, r, path(at, r))])
    for where, phi in (("hood halfway", 35), ("leaving", 65)):
        pose(f"{label} {where}", hood=d, gate=GATE_OPEN, balls=[(label, r, on_hood(phi, r, d))])
# full queue of 4 POLLEN, nominal and biggest
for label, dia in (("small pollen", BALLS["small pollen"]), ("big pollen", BALLS["big pollen"])):
    r = dia / 2
    s0 = gate_s(r)
    pose(f"full queue {label}", balls=[(f"{label} {k + 1}", r, path(s0 - k * (dia + 0.1), r)) for k in range(4)])
pose("big nectar in funnel", balls=[("big nectar", BALLS["big nectar"] / 2, floor(-31.0, BALLS["big nectar"] / 2 + BALL_GAP))])
# a third NECTAR, which the intake core does not leave room for
r = BALLS["big nectar"] / 2
pose("three big nectar", balls=[(f"big nectar {k + 1}", r, path(gate_s(r) - k * (2 * r + 0.1), r)) for k in range(3)])
# the next ball waits below the beam (ramp stopped) while the gate comes back up behind the one just fed
r = BALLS["small pollen"] / 2
d = lift(r)
pose("follower gate closed", balls=[("small pollen fed", r, on_hood(35, r, d)), ("small pollen next", r, path(124, r))])
pose("follower gate half", gate=GATE_OPEN / 2, balls=[("small pollen next 2", r, path(150, r))])      # the fed ball has left; the follower is 23 mm on
# the gate moving with a ball waiting at it, hood at rest and pushed out; and with a follower that has coasted up to it
for k in (1, 2, 3, 4):
    deg = round(-GATE_OPEN * k / 4)
    for label in ("small pollen", "big pollen", "small nectar", "big nectar"):
        r = BALLS[label] / 2
        pose(f"gate {deg} waiting {label}", gate=GATE_OPEN * k / 4, balls=[(label, r, path(gate_s(r), r))])
    for label in ("small nectar", "big nectar"):
        r = BALLS[label] / 2
        pose(f"gate {deg} waiting {label} hood out", hood=TRAVEL, gate=GATE_OPEN * k / 4, balls=[(label, r, path(gate_s(r), r))])
    r = BALLS["small pollen"] / 2
    pose(f"gate {deg} follower late", gate=GATE_OPEN * k / 4, balls=[("small pollen late", r, path(180.0, r))])
for name, (hd, balls) in BALL_AT.items():
    for label, r, c in balls:
        keep_ = Solid.make_sphere(r, Plane((0, c[0], c[1])))
        PARTS.append({"name": f"ball {label} in {name}", "kind": "ball", "solid": keep_, "poses": [name]})

# rubber bands: drawn at both ends of the travel
REST = [n for n in POSES if BALL_AT[n][0] == 0]
MOVED = [n for n in POSES if BALL_AT[n][0] != 0]
for tag, poses_, shift in (("rest", REST, 0.0), ("stretched", MOVED, TRAVEL)):
    for side, lab in ((1, "right"), (-1, "left")):
        for i, c in enumerate(PINS):
            p, q = add(c, U, shift if tag == "stretched" else 0.0), ANCHORS[i]
            v = (q[0] - p[0], q[1] - p[1])
            ln = hypot(*v)
            e = (-v[1] / ln * 3.6, v[0] / ln * 3.6)
            e2 = (-v[1] / ln * 3.0, v[0] / ln * 3.0)
            band = prism(hull([(p, 4.2), (q, 4.2)]), *sorted((side * 64.0, side * 68.0)))
            band = cut(band, prism(hull([(p, 3.0), (q, 3.0)]), -80, 80))
            bought(f"band {tag} {lab} {i}", band, "thin rubber band, single loop, about 1 N at rest", "assumed", poses=poses_)

OK += [
    ("gate flag", "keepout hood travel", "it turns in the hood's own slot"),
    ("ball *", "flywheel wheel *", "the wheel squeezes the ball: that is the launch"),
    ("screw *", "insert *", "thread"),
    ("screw foot*", "nut foot*", "thread"),
    ("screw stand*", "nut stand*", "thread"),
    ("gear 30T *", "gear 60T *", "teeth mesh"),
    ("chain *", "sprocket *", "chain on teeth"),
    ("ball *", "keepout nectar way in", "this is the balls' own way in"),
    ("ball *", "keepout hood travel", "balls ride inside the hood"),
    ("ball *", "keepout nectar flight", "the ball in flight"),
    ("hood *", "keepout hood travel", "the hood's own room"),
    ("side plate *", "keepout hood travel", "carries the hood: outside the camera's width"),
    ("sleeve guide *", "keepout hood travel", "rides with the hood"),
    ("screw hood pin *", "keepout hood travel", "rides with the hood"),
    ("insert hood pin *", "keepout hood travel", "rides with the hood"),
    ("zip tie *", "beam sensor *", "tie round it"),
    ("zip tie colour sensor", "colour sensor", "tie over the flange"),
    ("band *", "sleeve *", "band hooked on the sleeve"),
    ("screw horn centre", "gate servo", "horn screw into the spline"),
    ("screw horn centre", "servo horn", "clamps the horn"),
]
