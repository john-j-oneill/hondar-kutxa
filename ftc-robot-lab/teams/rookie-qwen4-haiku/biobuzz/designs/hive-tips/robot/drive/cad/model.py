"""drive module of the hive-tips robot: floor, rails, deck, drive motors and wheels, omni wheels, and the
joints to the intake (J1), the launcher (J2) and the electronics (J3, J4). Built to robot/interfaces.md section 2.

Robot frame, mm: X right, Y forward, Z up, Z = 0 on the tiles. Right side is +X; left parts are mirrored where
the interfaces give one side. Every printed part is split to fit the 256 mm bed.
"""
from build123d import Box, Cylinder, Location

from robot import neighbours

# ---- dimensions (mm) and where each comes from --------------------------------------------------
FZ0, FZ1 = 4.15, 16.15        # sourced: interfaces.md section 2, floor underside and top (top = foot level)
AXIS_Z = 45.0                 # sourced: interfaces.md section 2, motor and wheel axis height
CLEAR_R = 1.8                 # computed: M3 clearance hole, 3.6 dia (3.0 shank + 0.3 each side)
INS_R = 2.0                   # sourced: M3 heat-set insert, 4.0 mm install hole (dimensions.csv M3-heat-set-insert)
INS_L = 4.0                   # sourced: same insert, 4.0 mm long
SHANK_R = 1.5                 # sourced: M3 screw shank
HEAD_R = 2.75                 # sourced: M3 truss head, 5.5 dia (intake cad, FIT0224 kit)
HEAD_H = 2.0                  # sourced: same head, 2.0 high
NUT_R, NUT_H = 3.2, 2.4       # sourced: M3 nut, 6.4 across corners, 2.4 thick (intake cad, FIT0224 kit)
BUSH_BARREL_R = 4.5           # sourced: REV-41-1326 barrel 9.0 dia (dimensions.csv)
BUSH_FLANGE_R = 6.5           # sourced: REV-41-1326 flange 13.0 dia, 2.0 thick
SEAT_R = 4.7                  # computed: printed seat 9.4 dia, so the bush turns in it (measured.md)
BUSH_BORE_R = 2.95            # computed: bore clearance over the 5 mm hex
AXLE_R = 2.885                # sourced: 5 mm hex, 5.77 across corners (dimensions.csv REV-41-1347)
BLOCK_BORE_R = 3.2            # computed: bore for the 5 mm hex through a printed block
COLLAR_R, COLLAR_L = 6.5, 8.0  # sourced: REV-41-1327 shaft collar, 13 dia x 8 long (inboard collars only)
CAP_R = 6.5                   # computed: printed axle cap, 13 dia x 2.5 thick, same diameter as the collar
CAP_BORE_R = 2.4              # computed: press-fit bore in the cap, 4.8 dia against the 5.77 hex corners
COLLAR_BORE_R = 2.95          # computed: bore clearance over the hex
WHEEL_R, WHEEL_W = 45.0, 25.0  # sourced: REV-41-1267 grip wheel, 90 dia x 25 wide
RECESS_R, RECESS_D = 35.0, 12.0  # assumed: recess on the wheel's inner face for the motor boss (wheel's own hub is off centre)
OMNI_W = 15.0                 # sourced: REV-41-1190 omni wheel, 15 wide, 90 dia
MOTOR_H = 38.0                # sourced: REV-41-1600 38 mm square (dimensions.csv)
BOSS_R, BOSS_L = 11.0, 6.0    # sourced: REV-41-1600 output boss 22 dia x 6
WHEEL_HOLE_R = 2.95           # computed: bore clearance in wheels
GRUB_L = 6.0                  # sourced: M3 x 6 grub screw in the collar
FLOOR_LIFT = (-120, -84)      # sourced: interfaces.md section 2, floor cut for the lift's bottom wrap (X); Y 94 to 160
FLOWER_Y = 176.0              # assumed: FLOWER ring (intake's field stand-in, size assumed) spans X -165 to -38 from Y 177

# ---- helpers ------------------------------------------------------------------------------------
def bx(x0, x1, y0, y1, z0, z1):
    return Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) * Box(x1 - x0, y1 - y0, z1 - z0)


def cz(x, y, z0, z1, r):
    return Location((x, y, (z0 + z1) / 2)) * Cylinder(r, z1 - z0)


def cx(x0, x1, y, z, r):
    return Location(((x0 + x1) / 2, y, z), (0, 90, 0)) * Cylinder(r, x1 - x0)


def U(*s):
    out = s[0]
    for p in s[1:]:
        out = out + p
    return out


def D(s, *t):
    for p in t:
        s = s - p
    return s


PARTS = []
HOLES = []      # (host, insert name or None, cutter solid, insert solid or None)
SCREWS = []     # (name, into names)


def add(name, kind, solid, **kw):
    PARTS.append({"name": name, "kind": kind, "solid": solid, **kw})


def printed(name, host, base, up=(0, 0, 0)):
    s = base
    for h, ins, cutter, insert in HOLES:
        if h == host:
            s = s - cutter
            if ins:
                add(ins, "bought", insert, part="M3-heat-set-insert", basis="sourced")
    add(name, "printed", s, material="PETG", walls=4, infill=30, up=up, qty=1)


def clear_z(host, x, y, z0, z1):
    HOLES.append((host, None, cz(x, y, z0, z1, CLEAR_R), None))


def ins_z(host, name, x, y, z0, z1, bore=None):
    """Insert pocket in the host; the insert is a tube when bore is given (its own through-bore)."""
    ins = cz(x, y, z0, z1, INS_R) if bore is None else cz(x, y, z0, z1, INS_R) - cz(x, y, z0 - 1, z1 + 1, bore)
    HOLES.append((host, name, cz(x, y, z0, z1, INS_R), ins))


def clear_x(host, x0, x1, y, z):
    HOLES.append((host, None, cx(x0, x1, y, z, CLEAR_R), None))


def ins_x(host, name, x0, x1, y, z):
    HOLES.append((host, name, cx(x0, x1, y, z, INS_R), cx(x0, x1, y, z, INS_R)))


def screw_z(name, x, y, zf, L, d, into=()):
    """M3 screw along Z. zf = bearing face (head side, the face the head touches). d = +1: shank goes up from zf."""
    if d > 0:
        shank = cz(x, y, zf, zf + L, SHANK_R)
        head = cz(x, y, zf - HEAD_H, zf, HEAD_R)
    else:
        shank = cz(x, y, zf - L, zf, SHANK_R)
        head = cz(x, y, zf, zf + HEAD_H, HEAD_R)
    add(name, "bought", shank + head, part="M3 screw", basis="assumed")
    SCREWS.append((name, into))


def screw_x(name, y, z, xf, L, d, into=()):
    """M3 screw along X. xf = bearing face. d = +1: shank goes toward +X from xf."""
    if d > 0:
        shank = cx(xf, xf + L, y, z, SHANK_R)
        head = cx(xf - HEAD_H, xf, y, z, HEAD_R)
    else:
        shank = cx(xf - L, xf, y, z, SHANK_R)
        head = cx(xf, xf + HEAD_H, y, z, HEAD_R)
    add(name, "bought", shank + head, part="M3 screw", basis="assumed")
    SCREWS.append((name, into))


def nut_z(name, x, y, z0):
    add(name, "bought", D(cz(x, y, z0, z0 + NUT_H, NUT_R), cz(x, y, z0 - 1, z0 + NUT_H + 1, SHANK_R)),
        part="M3 nut", basis="assumed")


def grub(name, collar_name, shaft_name, x, y):
    add(name, "bought", cz(x, y, AXIS_Z + 0.5, AXIS_Z + COLLAR_R, SHANK_R), part="M3 grub screw", basis="assumed")
    SCREWS.append((name, (collar_name, shaft_name)))


# ---- neighbours that are not written yet, or drawn elsewhere: plain stand-ins -------------------
# launcher base (module not yet drawn): the three J2 screws go up into its inserts
LB = [(25, 98.5), (60, 98.5), (85, 98.5)]
add("launcher base (stand-in)", "field",
    D(bx(15.5, 105, 94, 174, 78.6, 82.6), *[cz(x, y, 78.6, 82.6, INS_R) for x, y in LB]))
for x, y in LB:
    add(f"insert M3 in launcher base {x:g}", "bought", cz(x, y, 78.6, 82.6, INS_R),
        part="M3-heat-set-insert", basis="sourced")

# electronics: hub, battery and sign post base (module not yet drawn)
HUB_HOLES = [(44, -163.1), (-44, -163.1), (44, -35.1), (-44, -35.1)]
add("control hub (stand-in)", "field",
    D(bx(-51.5, 51.5, -170.6, -27.6, 85.1, 114.6), *[cz(x, y, 84, 116, 1.7) for x, y in HUB_HOLES]))
add("battery (stand-in)", "field", bx(53.7, 144.7, -158.4, -44.8, 85.1, 108.1))
SIGN = [(-93.9, -190.5), (-83.9, -190.5)]
add("sign post base (stand-in)", "field", bx(-96.5, -81.3, -198.1, -182.9, 85.1, 95))


def rc(side):
    """Rail centre X: the left and right rails are not mirror images (interfaces.md section 2)."""
    return -122.5 if side == "left" else 115.5


def mir(s, a, b):
    return (min(s * a, s * b), max(s * a, s * b))


# ---- floor: four printed pieces, held from below by the posts and the side-plate feet -----------
# The floor front stops at FLOWER_Y for X -165..-38: the FLOWER ring's walls are there (field stand-in).
PF1_BASE = D(U(bx(-208, -40, 94, FLOWER_Y, FZ0, FZ1), bx(-208, -166, FLOWER_Y, 217, FZ0, FZ1)),
             bx(FLOOR_LIFT[0], FLOOR_LIFT[1], 94, 160, FZ0 - 1, FZ1 + 1))
clear_z("floor front-left", -122.5, 96, FZ0 - 1, FZ1 + 1)
clear_z("floor front-left", -122.5, 102, FZ0 - 1, FZ1 + 1)
clear_z("floor front-left", -202.5, 106.6, FZ0 - 1, FZ1 + 1)
for x, y in [(-180, 124), (-180, 140), (-200, 124), (-200, 140)]:
    clear_z("floor front-left", x, y, FZ0 - 1, FZ1 + 1)
ins_z("floor front-left", "insert M3 in floor front-left at outboard foot (-170,168)", -170, 168, FZ1 - INS_L, FZ1)
ins_z("floor front-left", "insert M3 in floor front-left at outboard foot (-170,213)", -170, 213, FZ1 - INS_L, FZ1)
ins_z("floor front-left", "insert M3 in floor front-left at lift tall foot (-46,99)", -46, 99, FZ1 - INS_L, FZ1)
ins_z("floor front-left", "insert M3 in floor front-left at lift tall foot (-46,142)", -46, 142, FZ1 - INS_L, FZ1)
for y in (162, 172):
    ins_z("floor front-left", f"insert M3 in floor front-left splice x-43 y{y}", -43, y, FZ1 - INS_L, FZ1)
printed("floor front-left", "floor front-left", PF1_BASE)

PF2_BASE = U(bx(-40, 172, 94, 196, FZ0, FZ1), bx(172, 208, 120, 144, FZ0, FZ1), bx(-10, 172, 196, 215, FZ0, FZ1))
for x in (-10, 75, 115.5):
    for y in (96, 102):
        clear_z("floor front-right", x, y, FZ0 - 1, FZ1 + 1)
for x, y in [(180, 124), (180, 140), (200, 124), (200, 140)]:
    clear_z("floor front-right", x, y, FZ0 - 1, FZ1 + 1)
clear_z("floor front-right", 166.4, 106.6, FZ0 - 1, FZ1 + 1)
ins_z("floor front-right", "insert M3 in floor front-right at lift tall foot (-28,99)", -28, 99, FZ1 - INS_L, FZ1)
ins_z("floor front-right", "insert M3 in floor front-right at lift tall foot (-28,142)", -28, 142, FZ1 - INS_L, FZ1)
for y in (162, 172):
    ins_z("floor front-right", f"insert M3 in floor front-right splice x-37 y{y}", -37, y, FZ1 - INS_L, FZ1)
printed("floor front-right", "floor front-right", PF2_BASE)
for y in (162, 172):
    for x in (-43, -37):
        clear_z("floor splice", x, y, FZ1, FZ1 + 5)
printed("floor splice", "floor splice", bx(-45, -35, 160, 176, FZ1, FZ1 + 4))

PW_L_BASE = D(bx(-208, -178, -76, 94, FZ0, FZ1), bx(-209, -198.5, -46, 46, FZ0 - 1, FZ1 + 1))
clear_z("floor wing left", -202.5, 76.3, FZ0 - 1, FZ1 + 1)
printed("floor wing left", "floor wing left", PW_L_BASE)
clear_z("floor wing right", 166.4, 76.2, FZ0 - 1, FZ1 + 1)
printed("floor wing right", "floor wing right", bx(152, 172, -76, 94, FZ0, FZ1))

# ---- posts: 12 x 12, so two M3 inserts fit side by side (9 x 9 cannot take two 4.2 mm inserts) -----
for side, x0 in (("left", -128.5), ("right", 109.5)):
    xc = x0 + 6
    for y in (96, 102):
        ins_z(f"rail post {side}", f"insert M3 in rail post {side} top y{y}", xc, y, 60.5, 64.5)
    for y in (96, 102):
        ins_z(f"rail post {side}", f"insert M3 in rail post {side} bottom y{y}", xc, y, FZ1, FZ1 + INS_L)
    printed(f"rail post {side}", f"rail post {side}", bx(x0, x0 + 12, 93, 105, FZ1, 64.5))

BAR = U(bx(-20, 90, 94, 103, 64.5, 78.6), bx(-16, -4, 93, 105, FZ1, 64.5), bx(69, 81, 93, 105, FZ1, 64.5))
for x in (-10, 75):
    for y in (96, 102):
        ins_z("front bar with posts", f"insert M3 in front bar post x{x} y{y}", x, y, FZ1, FZ1 + INS_L)
for x in (25, 60, 85):
    clear_z("front bar with posts", x, 98.5, 60, 80)
printed("front bar with posts", "front bar with posts", BAR, up=(180, 0, 0))

# ---- rails (each split at Y -40 to fit the bed), splices under the joint -----------------------------
for side, (x0, x1) in (("left", (-128, -118)), ("right", (108, 123))):
    c = rc(side)
    rear = f"rail {side} rear"
    front = f"rail {side} front"
    clear_x(rear, x0, x1, -178, 72)
    for y in (-138, -126):
        ins_z(rear, f"insert M3 in rail {side} rear under arm y{y}", c, y, 64.5, 64.5 + INS_L)
    ins_z(rear, f"insert M3 in rail {side} rear splice y-46", c, -46, 64.5, 64.5 + INS_L)
    if side == "right":
        for y in (-170, -190):
            ins_z(rear, f"insert M3 in rail right rear deck y{y}", c, y, 76, 80)
    printed(rear, rear, bx(x0, x1, -203, -40, 64.5, 80), up=(0, 90, 0))

    clear_x(front, x0, x1, -12, 72)
    clear_x(front, x0, x1, 12, 72)
    for y in (96, 102):
        clear_z(front, c, y, 64, 81)
    ins_z(front, f"insert M3 in rail {side} front splice y-34", c, -34, 64.5, 64.5 + INS_L)
    if side == "right":
        for y in (20, 60):
            ins_z(front, f"insert M3 in rail right front deck y{y}", c, y, 76, 80)
    printed(front, front, bx(x0, x1, -40, 105, 64.5, 80), up=(0, 90, 0))

    spl = f"rail splice {side}"
    clear_z(spl, c, -46, 60, 65)
    clear_z(spl, c, -34, 60, 65)
    printed(spl, spl, bx(x0, x1, -52, -28, 60.5, 64.5))


# ---- rear cross bar under the deck: keeps the middle of the rear deck up -------------------------
ins_x("rear bar", "insert M3 in rear bar left end", -118, -114, -178, 72)
ins_x("rear bar", "insert M3 in rear bar right end", 104, 108, -178, 72)
ins_z("rear bar", "insert M3 in rear bar deck x-70", -70, -178, 76, 80)
ins_z("rear bar", "insert M3 in rear bar deck x85", 85, -178, 76, 80)
printed("rear bar", "rear bar", bx(-118, 108, -186, -170, 64.5, 80))

# ---- cross-members (one each side) and drive mounts ---------------------------------------------
for side, (x0, x1), railx in (("left", (-118, -81.3), -118), ("right", (81.3, 108), 108)):
    host = f"cross-member {side}"
    end_x = (-118, -114) if side == "left" else (104, 108)
    plate_x = (-85.3, -81.3) if side == "left" else (81.3, 85.3)
    deck_x = -84 if side == "left" else 95
    for y in (-12, 12):
        ins_x(host, f"insert M3 in cross-member {side} rail end y{y:+d}", end_x[0], end_x[1], y, 72)
        ins_x(host, f"insert M3 in cross-member {side} plate y{y:+d}", plate_x[0], plate_x[1], y, 72)
        ins_z(host, f"insert M3 in cross-member {side} deck y{y:+d}", deck_x, y, 76, 80)
    printed(host, host, bx(x0, x1, -22.9, 22.9, 64.5, 80))

for side, (x0, x1) in (("left", (-81.3, -77.3)), ("right", (77.3, 81.3))):
    host = f"drive mount {side}"
    for y in (-12, 12):
        clear_x(host, x0 - 1, x1 + 1, y, 72)
    for y in (-10, 10):
        clear_x(host, x0 - 1, x1 + 1, y, AXIS_Z)
    printed(host, host, bx(x0, x1, -22.9, 22.9, 26, 80), up=(0, 90, 0))

# ---- drive motors, output bosses, hex shafts, wheels, caps ----------------------------------------
CAP_FITS = []   # (cap, shaft): press fits, allowed in the OK list


def axle_cap(name, shaft, s, yc, x_face):
    """Printed retainer, 2.5 mm thick, pressed on the outboard hex end of an axle and touching the wheel's outer
    face. A grub screw would need X 225 to 226.5 (no room inside X 226, and it would poke into the wheel), so the
    cap is a press fit on the 5 mm hex: bore 4.8, interference at the hex corners. Keeps the part inside X 226."""
    c0, c1 = mir(s, x_face, x_face + 2.5)
    base = D(cx(c0, c1, yc, AXIS_Z, CAP_R), cx(c0 - 1, c1 + 1, yc, AXIS_Z, CAP_BORE_R))
    printed(name, name, base, up=(0, 90, 0))
    CAP_FITS.append((name, shaft))

for s in (-1, 1):
    side = "left" if s < 0 else "right"
    body = bx(*mir(s, 81.3, 195), -19, 19, AXIS_Z - 19, AXIS_Z + 19)
    boss = cx(*mir(s, 195, 201), 0, AXIS_Z, BOSS_R)
    add(f"drive motor {side}", "bought", body + boss, part="REV-41-1600", basis="sourced")

    w0, w1 = mir(s, 198.5, 223.5)
    rec0, rec1 = mir(s, 198, 210.5)
    wheel = D(cx(w0, w1, 0, AXIS_Z, WHEEL_R), cx(rec0, rec1, 0, AXIS_Z, RECESS_R),
              cx(w0 - 1, w1 + 1, 0, AXIS_Z, WHEEL_HOLE_R))
    add(f"drive grip wheel {side}", "bought", wheel, part="REV-41-1267", basis="sourced")

    add(f"drive hex shaft {side}", "bought", cx(*mir(s, 199, 226), 0, AXIS_Z, AXLE_R),
        part="REV-41-1347", basis="sourced", uses=round(27 / 75, 2))
    axle_cap(f"axle cap {side} drive wheel", f"drive hex shaft {side}", s, 0, 223.5)

    # motor back: two M3 screws from the drive mount, tapped into the motor
    xf = s * 77.3
    for y in (-10, 10):
        nm = "front" if y > 0 else "rear"
        screw_x(f"M3 x 12 screw drive motor back {side} {nm}", y, AXIS_Z, xf, 12, s, into=(f"drive motor {side}",))
    # mount to cross-member: two M3 x 8 screws through the plate into the cross-member inserts
    for y in (-12, 12):
        nm = "front" if y > 0 else "rear"
        ins = f"insert M3 in cross-member {side} plate y{y:+d}"
        screw_x(f"M3 x 8 screw drive mount {side} to cross-member {nm}", y, 72, xf, 8, s, into=(ins,))

# ---- omni wheels on axles at Y +132 (front) and -132 (rear); two bushes, one collar each side -----
for s in (-1, 1):
    side = "left" if s < 0 else "right"
    for yc, tag in ((132, "front"), (-132, "rear")):
        w0, w1 = mir(s, 208.5, 223.5)
        add(f"drive omni wheel {side} {tag}", "bought", D(cx(w0, w1, yc, AXIS_Z, 45.0), cx(w0 - 1, w1 + 1, yc, AXIS_Z, WHEEL_HOLE_R)),
            part="REV-41-1190", basis="sourced")
        a0, a1 = mir(s, 160, 226)
        add(f"drive omni axle {side} {tag}", "bought", cx(a0, a1, yc, AXIS_Z, AXLE_R), part="REV-41-1348",
            basis="sourced", uses=round((a1 - a0) / 90, 2))
        # inboard bush: flange outside the block, barrel inside it
        fl, br = mir(s, 168, 170), mir(s, 170, 173)
        def bushing_fn(nm, f_, b_):
            """REV-41-1326: flange (13 dia) and barrel (9 dia), bored for the hex. f_ and b_ are X intervals."""
            bore = cx(min(f_[0], b_[0]) - 1, max(f_[1], b_[1]) + 1, yc, AXIS_Z, BUSH_BORE_R)
            add(nm, "bought", D(cx(f_[0], f_[1], yc, AXIS_Z, BUSH_FLANGE_R) + cx(b_[0], b_[1], yc, AXIS_Z, BUSH_BARREL_R), bore),
                part="REV-41-1326", basis="sourced")
        bushing_fn(f"bearing REV-41-1326 omni {side} {tag} inboard", fl, br)
        fl2, br2 = mir(s, 206, 208), mir(s, 203, 206)
        bushing_fn(f"bearing REV-41-1326 omni {side} {tag} outboard", fl2, br2)
        c_a, c_b = mir(s, 160, 168)
        nm = f"collar omni axle {side} {tag} inboard"
        add(nm, "bought", D(cx(c_a, c_b, yc, AXIS_Z, COLLAR_R), cx(c_a - 1, c_b + 1, yc, AXIS_Z, COLLAR_BORE_R)),
            part="REV-41-1327", basis="sourced")
        grub(f"M3 x 6 grub screw omni axle {side} {tag} inboard", nm, f"drive omni axle {side} {tag}", s * 164, yc)
        axle_cap(f"axle cap {side} omni {tag}", f"drive omni axle {side} {tag}", s, yc, 223.5)


def hubname(x, y):
    return f"insert M3 in deck {'front' if y > -100 else 'rear'} hub x{x:g} y{y:g}"


# ---- front omni blocks (on the floor) and rear omni arms (hung from the rails) ----------------------
for s in (-1, 1):
    side = "left" if s < 0 else "right"
    host = f"front block {side}"
    seat_a, seat_b = mir(s, 170, 173), mir(s, 203, 206)
    cbore = mir(s, 205.9, 208.5)
    base = D(bx(*mir(s, 170, 208), 120, 144, FZ1, 56), cx(*mir(s, 169, 209), 132, AXIS_Z, BLOCK_BORE_R),
             cx(seat_a[0], seat_a[1], 132, AXIS_Z, SEAT_R), cx(seat_b[0], seat_b[1], 132, AXIS_Z, SEAT_R),
             cx(cbore[0], cbore[1], 132, AXIS_Z, BUSH_FLANGE_R + 0.2))
    for x in (180, 200):
        for y in (124, 140):
            ins_z(host, f"insert M3 in front block {side} floor x{s*x} y{y}", s * x, y, FZ1, FZ1 + INS_L)
    printed(host, host, base, up=(0, 90, 0))

    host = f"rear arm {side}"
    rcx = rc(side)
    seat_a, seat_b = mir(s, 170, 173), mir(s, 203, 206)
    cbore = mir(s, 205.9, 208.5)
    base = D(U(bx(*mir(s, 108, 158), -144, -120, 46, 64.5), bx(*mir(s, 158, 208), -144, -120, 52, 64.5),
               bx(*mir(s, 170, 208), -144, -120, 36, 64.5)),
             cx(*mir(s, 169, 209), -132, AXIS_Z, BLOCK_BORE_R),
             cx(seat_a[0], seat_a[1], -132, AXIS_Z, SEAT_R), cx(seat_b[0], seat_b[1], -132, AXIS_Z, SEAT_R),
             cx(cbore[0], cbore[1], -132, AXIS_Z, BUSH_FLANGE_R + 0.2))
    for y in (-138, -126):
        clear_z(host, rcx, y, 44, 66)
    printed(host, host, base, up=(180, 0, 0))

# ---- the deck, in two halves at Y -40 (bed), with a splice bar under the joint -------------------
for x, y in [(44, -35.1), (-44, -35.1)]:
    ins_z("deck front", hubname(x, y), x, y, 81.1, 85.1, bore=1.55)
for x, y in [(44, -163.1), (-44, -163.1)]:
    ins_z("deck rear", hubname(x, y), x, y, 81.1, 85.1, bore=1.55)
for x, y in [(-84, 12), (-84, -12), (95, 12), (95, -12)]:
    clear_z("deck front", x, y, 79, 86)
clear_z("deck front", 115.5, 20, 79, 86)
clear_z("deck front", 115.5, 60, 79, 86)
ins_z("deck front", "insert M3 in deck front splice (5,-37)", 5, -37, 80, 84)
printed("deck front", "deck front", bx(-86, 150, -40, 86, 80, 85.1))

for x, y in [(-70, -178), (85, -178), (115.5, -170), (115.5, -190)]:
    clear_z("deck rear", x, y, 79, 86)
ins_z("deck rear", "insert M3 in deck rear splice (-5,-43)", -5, -43, 80, 84)
printed("deck rear", "deck rear", U(bx(-86, 150, -209, -40, 80, 85.1), bx(-104, -86, -203, -178, 80, 85.1)))

for x, y in [(-5, -43), (5, -37)]:
    clear_z("deck splice", x, y, 75, 81)
printed("deck splice", "deck splice", bx(-20, 10, -47, -33, 76, 80))

# ---- fasteners -----------------------------------------------------------------------------------
# floor: posts and blocks hang from below (head under the floor, tip in the insert on top of it)
for side in ("left", "right"):
    c = rc(side)
    for y in (96, 102):
        screw_z(f"M3 x 16 screw floor to rail post {side} y{y}", c, y, FZ0, 16, +1,
                into=(f"insert M3 in rail post {side} bottom y{y}",))
for x in (-10, 75):
    for y in (96, 102):
        screw_z(f"M3 x 16 screw floor to front bar x{x} y{y}", x, y, FZ0, 16, +1,
                into=(f"insert M3 in front bar post x{x} y{y}",))
for s in (-1, 1):
    side = "left" if s < 0 else "right"
    for x in (180, 200):
        for y in (124, 140):
            screw_z(f"M3 x 16 screw floor to front block {side} x{s*x} y{y}", s * x, y, FZ0, 16, +1,
                    into=(f"insert M3 in front block {side} floor x{s*x} y{y}",))

for y in (162, 172):
    screw_z(f"M3 x 8 screw floor splice x-43 y{y}", -43, y, FZ1 + 4, 8, -1,
            into=(f"insert M3 in floor front-left splice x-43 y{y}",))
    screw_z(f"M3 x 8 screw floor splice x-37 y{y}", -37, y, FZ1 + 4, 8, -1,
            into=(f"insert M3 in floor front-right splice x-37 y{y}",))

# side-plate feet (intake): a screw up through the foot hole into a nut on the foot
for x, y, side in [(-202.5, 76.3, "left"), (-202.5, 106.6, "left"), (166.4, 76.2, "right"), (166.4, 106.6, "right")]:
    nm = f"M3 nut plate foot {side} y{y}"
    nut_z(nm, x, y, 22.3)
    screw_z(f"M3 x 20 screw floor to plate foot {side} y{y}", x, y, FZ0, 20, +1, into=(nm,))

# intake feet with holes (lift tall block, outboard block) go down into the floor inserts; top at Z 22
for x, y, ins in [(-28, 99, "insert M3 in floor front-right at lift tall foot (-28,99)"),
                  (-28, 142, "insert M3 in floor front-right at lift tall foot (-28,142)"),
                  (-46, 99, "insert M3 in floor front-left at lift tall foot (-46,99)"),
                  (-46, 142, "insert M3 in floor front-left at lift tall foot (-46,142)"),
                  (-170, 168, "insert M3 in floor front-left at outboard foot (-170,168)"),
                  (-170, 213, "insert M3 in floor front-left at outboard foot (-170,213)")]:
    screw_z(f"M3 x 8 screw intake foot to floor x{x} y{y}", x, y, 22.2, 8, -1, into=(ins,))

# rails: posts under the rails (screws from the rail top), rail splices, rail-to-arm, rail-to-cross-member
for side in ("left", "right"):
    c = rc(side)
    for y in (96, 102):
        screw_z(f"M3 x 20 screw rail {side} to rail post y{y}", c, y, 80, 20, -1,
                into=(f"insert M3 in rail post {side} top y{y}", f"rail post {side}"))
    for y in (-138, -126):
        screw_z(f"M3 x 20 screw rear arm {side} to rail y{y}", c, y, 46, 20, +1,
                into=(f"insert M3 in rail {side} rear under arm y{y}",))
    screw_z(f"M3 x 8 screw rail splice {side} rear", c, -46, 60.5, 8, +1,
            into=(f"insert M3 in rail {side} rear splice y-46",))
    screw_z(f"M3 x 8 screw rail splice {side} front", c, -34, 60.5, 8, +1,
            into=(f"insert M3 in rail {side} front splice y-34",))

for y in (-12, 12):
    screw_x(f"M3 x 12 screw rail left to cross-member y{y:+d}", y, 72, -128, 12, +1,
            into=(f"insert M3 in cross-member left rail end y{y:+d}",))
    screw_x(f"M3 x 16 screw rail right to cross-member y{y:+d}", y, 72, 123, 16, -1,
            into=(f"insert M3 in cross-member right rail end y{y:+d}",))
    screw_z(f"M3 x 10 screw deck to cross-member left y{y:+d}", -84, y, 85.1, 10, -1,
            into=(f"insert M3 in cross-member left deck y{y:+d}", "cross-member left"))
    screw_z(f"M3 x 10 screw deck to cross-member right y{y:+d}", 95, y, 85.1, 10, -1,
            into=(f"insert M3 in cross-member right deck y{y:+d}", "cross-member right"))
for y in (20, 60):
    screw_z(f"M3 x 10 screw deck to rail right front y{y}", 115.5, y, 85.1, 10, -1,
            into=(f"insert M3 in rail right front deck y{y}", "rail right front"))
for y in (-170, -190):
    screw_z(f"M3 x 10 screw deck to rail right rear y{y}", 115.5, y, 85.1, 10, -1,
            into=(f"insert M3 in rail right rear deck y{y}", "rail right rear"))

# rear cross bar: screws from both rails into its ends, and from the deck into its top
screw_x("M3 x 12 screw rear bar to rail left", -178, 72, -128, 12, +1, into=("insert M3 in rear bar left end",))
screw_x("M3 x 16 screw rear bar to rail right", -178, 72, 123, 16, -1, into=("insert M3 in rear bar right end",))
for x in (-70, 85):
    screw_z(f"M3 x 10 screw deck to rear bar x{x}", x, -178, 85.1, 10, -1,
            into=(f"insert M3 in rear bar deck x{x}", "rear bar"))

# splice bar under the deck halves
screw_z("M3 x 8 screw deck splice rear", -5, -43, 76, 8, +1, into=("insert M3 in deck rear splice (-5,-43)",))
screw_z("M3 x 8 screw deck splice front", 5, -37, 76, 8, +1, into=("insert M3 in deck front splice (5,-37)",))

# hub (electronics) and sign post base: from above the deck, from below it
# hub and sign-post screws are drawn by electronics (M3 x 35 through the hub inserts)

# launcher (J2): screws from under the front bar, up into the launcher base inserts
for x, y in LB:
    screw_z(f"M3 x 16 screw front bar to launcher base x{x:g}", x, y, 64.5, 16, +1,
            into=(f"insert M3 in launcher base {x:g}",))

# omni axles: inboard collar (bought) and outboard press-fit cap; wheels: press-fit cap; motor shafts by the motor

# ---- assemble --------------------------------------------------------------------------------
# holes the intake's feet need for the J1 screws (robot.py applies them to the intake's part; intake owner to add)
CUTS = [("intake: lift bearing block, inboard (tall, with foot)", cz(-46, 142, 14, 26, CLEAR_R),
         "M3 clearance for the lift tall foot screw at (-46,142) (J1)"),
        ("intake: intake bearing block, outboard (with slotted foot)", cz(-170, 213, 14, 26, CLEAR_R),
         "M3 clearance for the outboard foot screw at (-170,213) (J1)")]
PARTS += neighbours(__file__, "intake", cuts=CUTS)
POSES = {"idle": {}}
OK = [(name, t, "screw runs into it" if "insert" in t else "screw passes into the host") for name, into in SCREWS for t in into]
OK += [(c, sh, "axle cap pressed on the hex (press fit)") for c, sh in CAP_FITS]
OK += [
    ("drive hex shaft left", "drive motor left", "shaft runs into the output boss"),
    ("drive hex shaft right", "drive motor right", "shaft runs into the output boss"),
]
