"""Launcher of tip-the-hive: gate exit to hood exit. mm, X right, Y forward, Z up, Z=0 on the TILES."""
from math import sin, cos, radians, sqrt
from build123d import *
from robot import neighbours

# ---- fits (assumed; the intake's coupons test them)
CL_SCREW = 3.4                  # M3 clearance hole
CB_D, CB_H = 6.4, 3.2           # M3 socket head counterbore
INS_D, INS_OD, INS_L = 4.0, 4.6, 4.0   # M3 heat-set insert: printed hole, outside, length
BRG_D = 22.1                    # 608 pocket (press)
HEX = 5.0                       # REV hex shaft across flats (sourced)
HEX_SLIDE, HEX_DISC = 5.15, 5.1  # printed hex bores: spacers, disc
BOSS_D = 22.4                   # hole for the motor's 22 boss
JOURNAL = 7.95                  # right spacer's end through the 608's 8 bore
POCKET = 0.2                    # tie bar pocket, total
PLAY = 0.2                      # end play left in each spacer

# ---- positions (interfaces.md, section 4)
AY, AZ = -40.0, 277.0           # wheel axis (computed there)
WHEEL_R, WHEEL_W = 45.0, 25.0   # REV-41-1267 (sourced)
HOOD_R, HOOD_T = 106.0, 4.0     # inner radius, thickness
HOOD_A0, HOOD_A1 = 162.0, 234.0  # degrees from +Y toward +Z
HOOD_W = 52.5                   # half width: it sits behind and above the channel walls
EARS = (170.0, 215.0)           # hood screw angles (interfaces says 175; 170 keeps the slot inside Y -160)
EAR_R, SLIDE, SLIDE_DIR = 114.0, 2.5, 195.0   # screw radius, hood travel each way and its direction
TI, TO = 52.5, 58.5             # tower inner and outer face, |X|
L1 = ((-12, 150), (-28, 184))                 # tower to rear wall (Y, Z); interfaces' middle one dropped
BAR_Y, BAR_Z, BAR_A, BAR_B = 0.0, 236.0, 10.0, 8.0   # tie bar: place, Y and Z size
BAR_IN = 4.0                    # bar end in each tower
RECESS = 2.0                    # motor face sunk into the left tower's outer face
MOT_X = -TO + RECESS            # motor face (interfaces says -58.5)
MOT_L = 90.0                    # REV-41-1600, no cartridge (sourced: REV files)
MOT_AF = 38.0                   # across flats (sourced)
MOUTH_D, MOUTH_L = 9.0, 2.0     # round mouth of the hex socket, from the boss end (sourced: REV STEP)
HEX_END = 10.2                  # hex ends this far inside the boss end (sourced: REV STEP)
PAST = 4.0                      # shaft past the motor face (computed in measured.md)
SHAFT = (MOT_X - PAST, 68.5)    # REV-41-1349 135, cut to this
MOT_HOLES = [(sy * 8.0, sz * 13.86) for sy in (-1, 1) for sz in (-1, 1)]   # 32 circle, 60 deg off level (sourced)
BOSS_X = MOT_X + 6.0            # boss end
# REV-41-1267 (sourced: REV STEP), turned so the boss faces left
HUB_FACE, BOSS_FACE = -1.5, -3.5   # recessed hub face, end of its 8.5 boss
RECESS_R = 30.0                 # outer radius of the wheel's side recess (assumed; only its looks)
BRG_X = (53.5, 60.5)            # 608, 1 lip inside the tower
DISC_X = (60.5, 68.5)
DISC_R = 44.5
GRUB_R = 7.5                    # disc hub radius
PILOT_D = 2.7                   # grub cuts its own thread
GRUB_X = 63.8
GUARD_R, GUARD_X1 = 48.0, 73.0
GUARD_A = (180.0, 285.0)        # guard screw angles
GUARD_SR = 52.0                 # guard screw radius

# ramp (intake model): point s up the belt, h off it
TH = radians(36.0)


def P(s, h):
    return (135.53 - cos(TH) * s + sin(TH) * h, 16.85 + sin(TH) * s + cos(TH) * h)


def pol(r, a, c=(AY, AZ)):
    return (c[0] + r * cos(radians(a)), c[1] + r * sin(radians(a)))


def prism(pts, x0, x1):
    w = Wire.make_polygon([Vector(x0, y, z) for y, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(x1 - x0, 0, 0))


def cyl(p0, d, r, h):
    return Solid.make_cylinder(r, h, Plane(origin=Vector(*p0), z_dir=Vector(*d).normalized()))


def xcyl(x0, x1, p, r):
    return cyl((x0, p[0], p[1]), (1, 0, 0), r, x1 - x0)


def box(x0, x1, y0, y1, z0, z1):
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane(origin=(x0, y0, z0)))


def hexa(x0, x1, p, af, ang=0.0):
    r = af / sqrt(3)
    return prism([pol(r, 60 * i + ang, p) for i in range(6)], x0, x1)


def slot(x0, x1, p, r, ang, half):
    """A stadium along angle `ang`, pulled from x0 to x1."""
    a, b = pol(half, ang + 180, p), pol(half, ang, p)
    side = lambda q, d: pol(r, ang + d, q)
    return xcyl(x0, x1, a, r) + xcyl(x0, x1, b, r) + prism([side(a, -90), side(b, -90), side(b, 90), side(a, 90)], x0, x1)


def one(s):
    ss = s.solids()
    return max(ss, key=lambda q: q.volume) if len(ss) > 1 else ss[0]


PARTS, CUTS = [], []


def printed(name, solid, up, walls=3, infill=15):
    PARTS.append({"name": name, "kind": "printed", "solid": one(solid), "material": "PETG", "up": up,
                  "walls": walls, "infill": infill, "qty": 1})


def bought(name, solid, part, basis="assumed", **more):
    PARTS.append({"name": name, "kind": "bought", "solid": solid, "part": part, "basis": basis, **more})


def screw(name, seat, d, length):
    """M3 socket head; seat = underside of the head, d = drive direction."""
    d = Vector(*d).normalized()
    u = Vector(*seat)
    s = cyl(tuple(u), tuple(d), 1.5, length) + cyl(tuple(u - d * 3.0), tuple(d), 2.75, 3.0)
    bought(f"screw {name}", one(s), f"ebay-168480201567 M3x{length} socket head")


def insert(name, face, d):
    ins = cyl(face, d, INS_OD / 2, INS_L) - cyl(face, d, 1.5, INS_L)
    bought(f"insert {name}", one(ins), "walmart-14560424380 M3 heat-set insert")


# ======================= towers =======================
# front, top, rear (round the hood screws), bottom
OUTLINE = [(-2, 141), (-2, 200), (-9, 228), (8, 228), (8, 244), (-13, 250), (-14, 262), (-12, 290), (-22, 305),
           (-55, 310), pol(122, 162), pol(120.5, 176), pol(120, 190), pol(122, 205), pol(122, 223),
           (-104, 212), (-66, 206), (-36, 178), (-22, 141)]
LIGHT = [((-108, 281), 19), ((-124, 248), 15), ((-88, 248), 14)]   # holes that only save filament
# stiffening ribs up the front edge of each outer face, clear of the screw heads
RIB = [(-2, 141), (-2, 200), (-9, 228), (-15, 228), (-8, 200), (-8, 141)]
RIB_UP = [(-9, 228), (-14, 262), (-12, 290), (-18, 290), (-20, 262), (-15, 228)]   # left only: the guard is in the way on the right
RIB_L, RIB_R = 8.0, 4.0         # how far proud; the round belt is 5.7 from the right tower
WINDOW = [P(240, 28), P(316, 28), P(316, 47), P(240, 47)]          # gate finger
RELIEF = [P(216, -10), P(270, -10), P(270, 30), P(216, 30)]        # gate servo, 1 deep
TIES = ((-58, 240), (-68, 240))                                    # motor lead

for sx, nm in ((-1, "left"), (1, "right")):
    xi, xo = sx * TI, sx * TO
    t = prism(OUTLINE, *sorted((xi, xo)))
    for c, r in LIGHT:
        t = t - xcyl(-70, 70, c, r)
    if sx < 0:
        t = t + prism(RIB, -TO - RIB_L, -TO) + prism(RIB_UP, -TO - RIB_L, -TO)
    else:
        t = t + prism(RIB, TO, TO + RIB_R)
    # tie bar pocket, from the inside face
    t = t - box(*sorted((xi - sx, sx * (TI + BAR_IN))), BAR_Y - (BAR_A + POCKET) / 2, BAR_Y + (BAR_A + POCKET) / 2,
                BAR_Z - (BAR_B + POCKET) / 2, BAR_Z + (BAR_B + POCKET) / 2)
    seat = sx * (TO - CB_H)
    # L1: to the channel wall
    for i, (y, z) in enumerate(L1):
        t = t - xcyl(-70, 70, (y, z), CL_SCREW / 2) - xcyl(*sorted((seat, sx * (TO + 1))), (y, z), CB_D / 2)
        screw(f"{nm} wall {i + 1}", (seat, y, z), (-sx, 0, 0), 8)
        CUTS.append((f"intake: {nm} channel wall rear", cyl((sx * (TI + 0.1), y, z), (-sx, 0, 0), INS_D / 2, 6.1),
                     "M3 insert for the launcher tower"))
        insert(f"{nm} wall {i + 1}", (xi, y, z), (-sx, 0, 0))
    # hood screws in slots, so the hood slides toward or away from the wheel
    for i, a in enumerate(EARS):
        c = pol(EAR_R, a)
        t = t - slot(-70, 70, c, CL_SCREW / 2, SLIDE_DIR, SLIDE) - slot(*sorted((seat, sx * (TO + 1))), c, CB_D / 2, SLIDE_DIR, SLIDE)
        screw(f"{nm} hood {i + 1}", (seat, c[0], c[1]), (-sx, 0, 0), 8)
    if sx < 0:
        t = t - xcyl(-70, -45, (AY, AZ), BOSS_D / 2) - prism(WINDOW, -70, -45) - prism(RELIEF, -TO - 1, -TO + 1)
        t = t - hexa(-TO - 1, MOT_X, (AY, AZ), MOT_AF + 0.2, 30)     # the motor sits in this
        for i, (dy, dz) in enumerate(MOT_HOLES):     # motor face screws, heads on the inside face
            t = t - xcyl(-70, -45, (AY + dy, AZ + dz), CL_SCREW / 2)
            screw(f"motor {i + 1}", (-TI, AY + dy, AZ + dz), (-1, 0, 0), 8)
        for c in TIES:
            t = t - xcyl(-70, -45, c, 2.0)
    else:
        t = t - xcyl(TI - 1, BRG_X[0], (AY, AZ), 7.0) - xcyl(BRG_X[0], TO + 1, (AY, AZ), BRG_D / 2)
        for i, a in enumerate(GUARD_A):
            c = pol(GUARD_SR, a)
            t = t + xcyl(TI, TO, c, 5.0)     # the upper one falls in a lightening hole
            t = t - cyl((TO + 0.1, c[0], c[1]), (-1, 0, 0), INS_D / 2, 5.6)
            insert(f"guard {i + 1}", (TO, c[0], c[1]), (-1, 0, 0))
    printed(f"{nm} tower", t, (0, -90 * sx, 0), 4, 40)

# ======================= hood =======================
A = [HOOD_A0 + (HOOD_A1 - HOOD_A0) * k / 36 for k in range(37)]
hood = prism([pol(HOOD_R, a) for a in A] + [pol(HOOD_R + HOOD_T, a) for a in A[::-1]], -HOOD_W, HOOD_W)
for a in EARS:                                      # full width ribs that take the inserts
    u = (-sin(radians(a)) * 5, cos(radians(a)) * 5)
    p, q = pol(HOOD_R + HOOD_T - 1, a), pol(EAR_R + 5, a)
    hood = hood + prism([(p[0] - u[0], p[1] - u[1]), (p[0] + u[0], p[1] + u[1]), (q[0] + u[0], q[1] + u[1]), (q[0] - u[0], q[1] - u[1])], -HOOD_W, HOOD_W)
for sx, nm in ((-1, "left"), (1, "right")):
    for i, a in enumerate(EARS):
        c = pol(EAR_R, a)
        hood = hood - cyl((sx * (HOOD_W + 0.1), c[0], c[1]), (-sx, 0, 0), INS_D / 2, 5.6)
        insert(f"{nm} hood {i + 1}", (sx * HOOD_W, c[0], c[1]), (-sx, 0, 0))
printed("hood", hood, (0, 90, 0), 3, 15)

# ======================= tie bar =======================
bx = TI + BAR_IN - 0.2
printed("tie bar", box(-bx, bx, BAR_Y - BAR_A / 2, BAR_Y + BAR_A / 2, BAR_Z - BAR_B / 2, BAR_Z + BAR_B / 2), (0, 0, 0), 3, 30)

# ======================= shaft line =======================
mot = hexa(MOT_X - MOT_L, MOT_X, (AY, AZ), MOT_AF, 30) + xcyl(MOT_X, BOSS_X, (AY, AZ), 11.0)
mot = mot - xcyl(BOSS_X - MOUTH_L, BOSS_X + 0.1, (AY, AZ), MOUTH_D / 2) - hexa(BOSS_X - HEX_END, BOSS_X, (AY, AZ), HEX + 0.02)
for dy, dz in MOT_HOLES:
    mot = mot - xcyl(MOT_X - 7, MOT_X + 1, (AY + dy, AZ + dz), 1.5)
bought("flywheel motor", one(mot), "REV-41-1600 with no cartridge (1:1)", "sourced", mass_g=340)
bought("flywheel shaft", hexa(*SHAFT, (AY, AZ), HEX), "REV-41-1349 5 mm hex shaft 135 mm, cut to %.0f" % (SHAFT[1] - SHAFT[0]), "sourced", uses=1)
wh = xcyl(-WHEEL_W / 2, WHEEL_W / 2, (AY, AZ), WHEEL_R) - (xcyl(-20, HUB_FACE, (AY, AZ), RECESS_R) - xcyl(BOSS_FACE, HUB_FACE + 1, (AY, AZ), 4.25))
wh = wh - xcyl(WHEEL_W / 2 - 2.5, 20, (AY, AZ), 4.5) - hexa(-20, 20, (AY, AZ), HEX + 0.02)
bought("flywheel wheel", one(wh), "REV-41-1267 90 mm grip wheel", "sourced", soft=True)
sp = xcyl(BOSS_X + PLAY, BOSS_FACE - PLAY, (AY, AZ), 5.5) - hexa(-60, 0, (AY, AZ), HEX_SLIDE)
printed("left spacer", sp, (0, -90, 0), 4, 40)
sp = xcyl(WHEEL_W / 2 + PLAY, BRG_X[0], (AY, AZ), 5.5) + xcyl(BRG_X[0] - 0.1, BRG_X[1], (AY, AZ), JOURNAL / 2)
printed("right spacer", sp - hexa(0, 70, (AY, AZ), HEX_SLIDE), (0, -90, 0), 4, 40)
bought("608 flywheel", one(xcyl(*BRG_X, (AY, AZ), 11) - xcyl(50, 65, (AY, AZ), 4)), "walmart-15065414976 608", "sourced")

# disc: heavy rim, thin web on the outer face, grub in the hub
x0, x1 = DISC_X
d = xcyl(x1 - 3, x1, (AY, AZ), DISC_R)
d = d + (xcyl(x0 + 1, x1, (AY, AZ), DISC_R) - xcyl(x0, x1 + 1, (AY, AZ), DISC_R - 9))
d = d + xcyl(x0 + 1, x1, (AY, AZ), GRUB_R) + xcyl(x0, x0 + 1.1, (AY, AZ), 5.5)
d = d - hexa(x0 - 1, x1 + 1, (AY, AZ), HEX_DISC, 0)       # flats face +Z and -Z
d = d - cyl((GRUB_X, AY, AZ), (0, 0, 1), PILOT_D / 2, GRUB_R + 0.5)
d = d - cyl((GRUB_X, AY, AZ + 20), (0, 0, 1), 1.7, 30)    # the grub and its key go in through the rim
for k in range(6):
    d = d - xcyl(x0, x1 + 1, pol(21.5, 60 * k), 8.0)
printed("flywheel disc", d, (0, 90, 0), 5, 90)
bought("grub screw disc", cyl((GRUB_X, AY, AZ + HEX / 2), (0, 0, 1), 1.5, 4.0), "M3x4 grub screw (to choose)")

# guard: a cup over the disc, two lugs screwed to the right tower
g = xcyl(TO, GUARD_X1, (AY, AZ), GUARD_R) - xcyl(TO - 1, GUARD_X1 - 2, (AY, AZ), GUARD_R - 2)
for a in GUARD_A:
    c, u = pol(GUARD_SR, a), a + 90
    lug = [pol(4.5, u, pol(GUARD_R - 1.5, a)), pol(4.5, u, c), pol(4.5, u + 180, c), pol(4.5, u + 180, pol(GUARD_R - 1.5, a))]
    g = g + prism(lug, TO, GUARD_X1) + xcyl(TO, GUARD_X1, c, 4.5)
for i, a in enumerate(GUARD_A):
    c = pol(GUARD_SR, a)
    g = g - xcyl(TO - 1, GUARD_X1 + 1, c, CL_SCREW / 2) - xcyl(TO + 3, GUARD_X1 + 1, c, CB_D / 2)
    screw(f"guard {i + 1}", (TO + 3, c[0], c[1]), (-1, 0, 0), 8)
for k in range(8):
    g = g - xcyl(GUARD_X1 - 3, GUARD_X1 + 1, pol(29, 45 * k + 22), 8.5)
printed("disc guard", g, (0, 90, 0), 2, 15)

# ======================= balls (the 74.9 POLLEN) =======================
for name, y, z in (("ball at wheel", *P(267, 37.5)), ("ball mid hood", *pol(68.5, 200)), ("ball at exit", *pol(68.5, 162))):
    PARTS.append({"name": name, "kind": "ball", "solid": Solid.make_sphere(74.9 / 2, Plane(origin=(0, y, z))), "poses": [name]})

PARTS += neighbours(__file__, "intake", "drive", cuts=CUTS)
POSES = {"idle": {}, "ball at wheel": {}, "ball mid hood": {}, "ball at exit": {}}
OK = [
    ("insert * wall *", "intake: * channel wall rear", "heat-set insert melted into its hole"),
    ("insert * hood *", "hood", "heat-set insert melted into its hole"),
    ("insert guard *", "right tower", "heat-set insert melted into its hole"),
    ("grub screw disc", "flywheel disc", "the grub cuts its own thread in a 2.7 pilot"),
    ("608 flywheel", "right tower", "bearing pressed into its pocket, 0.05 each side"),
    ("ball at wheel", "intake: sprung plate", "the plate is sprung and the ball lifts it; the robot pose has it at the top of travel"),
    ("ball at wheel", "intake: gate finger", "the gate is open when a ball reaches the wheel; this stand-in is at rest, closed"),
]
