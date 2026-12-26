"""hive-tips: the intake and lift, from a POLLEN ball leaving the FLOWER opening to the
magazine's S1 gate. Launcher, drive, deck and electronics come in as field parts where they meet it.

Built in the layout frame (x forward, y left, z up, inches written as S * value) and turned into
CAD (X right, Y forward, Z up, mm) by one rotation of +90 deg about Z at the end (`cad()`).
Layout numbers come from ../layout.json; motion of the S1 linkage is solved in the pose notes below.
"""
from build123d import Axis, Box, Cylinder, Location, Rotation, Sphere, Vector

S = 25.4  # mm per inch

# ---- dimensions (mm) and where each comes from -----------------------------------------------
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
BLOCK_HOLE = 9.2        # computed: bearing OD + 0.1 mm print clearance per side
PIN_D = HEX5            # sourced: REV-41-1347 5 mm hex hinge pin
PIN_L = 75.0            # sourced: REV-41-1347 75 mm
CHAIN_W = 6.35          # assumed: #25 chain width, NOT in the files; to measure on the kit chain
CHAIN_REF = 0.6         # layout: chain pitch radius (in), used by the strand layout
SERVO_U, SERVO_V, SERVO_H = 40.05, 20.15, 37.9   # sourced: REV-41-3334 body (case; spline boss not counted)
HORN_L, HORN_W, HORN_T = 40.0, 13.0, 7.0          # sourced: REV-41-1820 double arm, 25T spline
CRANK_R = 2.55 * S      # computed: sweep needed for 3.6 in of blade travel at +/-45 deg (2.55 * sqrt 2 = 3.6)
PRINT_MATERIAL = "PETG"

# ---- helpers -----------------------------------------------------------------------------------
def P(*v):
    return Vector(*(c * S for c in v))


def turn(r):
    """Layout convention, copied from scripts/layout.py: rotate about x, then y, then z, all fixed axes."""
    return Rotation(0, 0, r[2]) * Rotation(0, r[1], 0) * Rotation(r[0], 0, 0)


LIFT_ROT = (0, -123.09743776395024, 0)   # the lift plane: local x runs along the chain (d), local z along h (= -normal)
D_VEC = (-0.5456, 0.0, 0.8379)           # chain direction up the lift, (x, z)
H_VEC = (-0.8380, 0.0, -0.5457)          # door height direction, (x, z)
DOOR_C = (1.9763, 5.9, 8.2541)           # side door centre
DOOR_ROT = LIFT_ROT


def bx(c, size, rot=(0, 0, 0)):
    return Location(P(*c)) * turn(rot) * Box(*(v * S for v in size))


def cy(c, d_mm, length_in, rot=(0, 0, 0)):
    """Cylinder along local z, diameter in mm, length in inches."""
    return Location(P(*c)) * turn(rot) * Cylinder(d_mm / 2, length_in * S)


def ball(c, d=BALL_D):
    return Location(P(*c)) * Sphere(d / 2)


def shift(c, v, s):
    return (c[0] + s * v[0], c[1] + s * v[1], c[2] + s * v[2])


def bearing(c):
    """REV-41-1326 through-bore bearing, sourced OD and length, bore assumed."""
    return cy(c, BRG_OD, BRG_L / S, (90, 0, 0)) - cy(c, BRG_BORE, 0.5, (90, 0, 0))


def cad(s):
    """Layout frame -> CAD frame: X right, Y forward."""
    return Location((0, 0, 0), (0, 0, 90)) * s


PARTS = []
def add(name, kind, solid, **kw):
    PARTS.append({"name": name, "kind": kind, "solid": cad(solid), **kw})


def printed(name, solid, **kw):
    add(name, "printed", solid, material=PRINT_MATERIAL, walls=4, infill=30, **kw)


def bought(name, solid, part, basis="sourced", **kw):
    add(name, "bought", solid, part=part, basis=basis, **kw)


def field(name, solid, **kw):
    add(name, "field", solid, **kw)


def ball_part(name, solid, poses):
    add(name, "ball", solid, poses=poses)


# ---- the S1 linkage (layout inches) -------------------------------------------------------------
# The blade (a plate across the column outlet) slides sideways (layout -y) 3.6 in. Its side tab carries a
# slot that a crank pin rides in. The crank (2.55 in, horn centre O) swings +/-45 deg, so the pin, and the
# blade, move 2 * 2.55 * sin 45 = 3.6 in in y, while its x swings between 4.1 and 3.35 in (inside the slot).
OUTLET = (4.148, 0.0, 7.352)     # outlet centre, blade plate centre
COL_U = (-0.7071, 0.0, 0.7071)   # column axis, up and back, toward the cap
COL_N = (0.7071, 0.0, 0.7071)    # column normal, toward the ceiling wall
PIN_X = 4.1                      # pin x at both ends of the sweep
PIN_Y_CLOSED = -1.8              # pin y with the blade closed (blade y 0, tab offset -1.8)
PIN_Y_OPEN = -5.4                # pin y with the blade open (blade y -3.6)
SERVO_O = (5.9, -3.6, 6.10)      # horn centre O: 2.55 in from both pin positions
HORN_Z = 6.95
BLADE_Z = 7.30                   # tab and pin height
CRANK_Z = 7.59                   # crank arm height (above the tab)


def col(t, n, y=0.0):
    """Point in the magazine column: t along it from the outlet, n across it, y across the width."""
    return (OUTLET[0] + t * COL_U[0] + n * COL_N[0], y, OUTLET[2] + t * COL_U[2] + n * COL_N[2])


# ---- intake ------------------------------------------------------------------------------------
bought("intake Core Hex motor (REV-41-1300)", bx((7.6, -3.57, 1.5), (1.44, 3.94, 1.36)), "REV-41-1300 Core Hex")
bought("intake shaft", cy((7.6, 2.25, 1.5), HEX5, 7.7, (90, 0, 0)), "REV-41-1362 cut 7.7 in")
bought("intake grip wheel", cy((7.6, 4.0, 1.5), GRIP_D, GRIP_W / S, (90, 0, 0)), "REV-41-2150 1 in grip wheel")
bought("intake sprocket 15T", cy((7.6, 5.75, 1.5), SPR_OD, SPR_W / S, (90, 0, 0)), "REV-41-1339 15T")
printed("intake bearing block", bx((7.6, 0.9, 1.5), (1.2, 0.6, 1.2)) - cy((7.6, 0.9, 1.5), BLOCK_HOLE, 1.5, (90, 0, 0)))
bought("intake bearing", bearing((7.6, 0.9, 1.5)), "REV-41-1326 through-bore (bore assumed)", basis="assumed")

# ---- lift: sprockets, shafts, blocks and bearings -----------------------------------------------
B = (4.75, 4.0, 2.9)         # bottom sprocket centre
T = (-2.2565, 4.0, 13.649)   # top sprocket centre
bought("lift bottom sprocket 15T", cy(B, SPR_OD, SPR_W / S, (90, 0, 0)), "REV-41-1339 15T")
bought("lift chain 2 sprocket 15T", cy((4.75, 5.75, 2.9), SPR_OD, SPR_W / S, (90, 0, 0)), "REV-41-1339 15T")
bought("lift top sprocket 15T", cy(T, SPR_OD, SPR_W / S, (90, 0, 0)), "REV-41-1339 15T")
bought("lift bottom shaft", cy((4.75, 3.95, 2.9), HEX5, 5.9, (90, 0, 0)), "REV-41-1362 cut 5.9 in")
bought("lift top shaft", cy((T[0], 5.45, T[2]), HEX5, 3.7, (90, 0, 0)), "REV-41-1362 cut 3.7 in")
for side, yy in (("inner", 1.2), ("outer", 6.6)):      # bottom shaft: one block each side
    cc = (B[0], yy, B[2])
    printed(f"lift shaft block bottom {side}", bx(cc, (1.2, 0.6, 1.2)) - cy(cc, BLOCK_HOLE, 1.5, (90, 0, 0)))
    bought(f"bearing lift bottom {side}", bearing(cc), "REV-41-1326 through-bore (bore assumed)", basis="assumed")
# top shaft: both bearings outboard, in one block (the column and the ramp take its inboard side)
TB = (T[0], 6.75, T[2])
top_block = (bx(TB, (1.2, 1.2, 1.2)) - cy((T[0], 6.45, T[2]), BLOCK_HOLE, 1.5, (90, 0, 0))
             - cy((T[0], 7.05, T[2]), BLOCK_HOLE, 1.5, (90, 0, 0)))
printed("lift shaft block top (two bearing seats)", top_block, up=(0, 90, 0))
for yy in (6.45, 7.05):
    bought(f"bearing lift top {yy}", bearing((T[0], yy, T[2])), "REV-41-1326 through-bore (bore assumed)", basis="assumed")

# ---- lift: chain, flights, floor rails, walls and side door -------------------------------------
bought("lift carry strand (#25 chain)", bx((1.6793, 4.0, 8.5266), (11.8809, CHAIN_W / S, 0.2), LIFT_ROT),
       "REV-41-1365 #25 chain", basis="assumed")
bought("lift return strand (#25 chain)", bx((0.7578, 4.0, 7.9259), (11.8809, CHAIN_W / S, 0.2), LIFT_ROT),
       "REV-41-1365 #25 chain", basis="assumed")
# chain 2 runs between the two 15T sprocket centres (3.175 in apart); its strand sits on the top side,
# tangent to the sprocket OD (radius 0.66 in), so it does not cut into either sprocket
bought("chain 2 (intake to lift)", bx((6.521, 5.75, 2.905), (3.175, CHAIN_W / S, 0.25), (0, -153.838, 0)),
       "REV-41-1365 #25 chain", basis="assumed")
for name, c in (("carry flight 1", (5.2294, 4.0, 5.003)), ("carry flight 2", (3.0451, 4.0, 8.354)),
                ("carry flight 3", (0.8609, 4.0, 11.705))):
    printed(f"lift flight {name}", bx(c, (0.15, 0.9, 1.9), LIFT_ROT))
for name, c in (("return flight 1", (1.5403, 4.0, 4.9857)), ("return flight 2", (-0.644, 4.0, 8.3367))):
    printed(f"lift flight {name}", bx(c, (0.15, 0.9, 1.5), LIFT_ROT))
printed("lift flight wrap", bx((6.0197, 4.0, 2.011), (1.9, 0.9, 0.15), (0, 35, 0)))
for side, yy in (("L", 2.95), ("R", 5.05)):
    c = (1.8652, yy, 8.2414)
    for s in (-2.725, 2.725):   # the 10.9 in rail is printed as two 5.45 in halves
        printed(f"lift floor rail {side} {'lower' if s < 0 else 'upper'}",
                bx(shift(c, D_VEC, s), (5.44, 1.5, 0.2), LIFT_ROT))
printed("lift inner wall", bx((1.9763, 2.1, 8.2541), (8.0, 0.2, 1.8), LIFT_ROT))

# side door, hinged on two knuckles at its bottom edge (h = +0.75), pins along the chain direction
knuckles = []
for s in (-4.0, 4.0):
    k = shift(shift(DOOR_C, D_VEC, s), H_VEC, 0.75)
    knuckles.append(k)
PIN_CUT = 1.2   # the 75 mm REV-41-1347 pin is cut to 1.2 in: the knuckle is its only bearing
door_solid = bx(DOOR_C, (8.0, 0.2, 1.8), DOOR_ROT)
for k in knuckles:
    door_solid = door_solid + bx((k[0], 5.9, k[2]), (0.5, 0.3, 0.3), DOOR_ROT)
for k in knuckles:   # bore for the pin, along the chain direction
    door_solid = door_solid - cy((k[0], 5.9, k[2]), PIN_D + 0.3, PIN_CUT, (0, -33.1, 0))
DOOR_CLOSED_POSES = ["start", "pickup", "handover_lift_entry", "lift", "lift_min", "lift_max", "handover_ramp",
                     "handover_port", "full", "full_min", "full_max", "open"]
printed("side door (closed)", door_solid, poses=DOOR_CLOSED_POSES)
# open at 90 deg about the knuckle axis (+90 deg about the chain direction moves it to +y, checked: y 5.75..7.55)
_axis_o = tuple(c * S for c in (knuckles[0][0], 5.9, knuckles[0][2]))
door_open = door_solid.rotate(Axis(_axis_o, (D_VEC[0], 0.0, D_VEC[2])), 90)
printed("side door (open 90 deg)", door_open, poses=["door_open"])
for i, k in enumerate(knuckles):
    bought(f"hinge pin {i + 1}", cy((k[0], 5.9, k[2]), PIN_D, PIN_CUT, (0, -33.1, 0)),
           "REV-41-1347 75 mm 5 mm hex, cut to 1.2 in", basis="sourced")
# stop: at 90 deg the open door's hinge face (h 0.75) meets this block; it resists any further swing
stop_c = shift(DOOR_C, H_VEC, 0.985)     # h 0.86 to 1.11: just beyond the open door's far face (h 0.85)
printed("side door stop (open at 90 deg)", bx((stop_c[0], 6.9, stop_c[2]), (8.4, 1.6, 0.25), DOOR_ROT),
        poses=["door_open"])

# ---- transfer ramp and magazine column ---------------------------------------------------------
printed("transfer ramp", bx((-4.2841, 2.5947, 14.0666), (2.4, 2.1, 0.2), (153.43, -135, 0)), up=(45, -26.57, 0))
# side wall R has a notch for the blade tab at t 0.1 to 1.2 (the tab runs through it)
printed("magazine side wall R (1 of 2, notched for the S1 tab)", bx(col(3.65, 0.0, -1.675), (4.88, 0.2, 3.55), (0, -135, 0)))
printed("magazine side wall R (2 of 2)", bx(col(9.1, 0.0, -1.675), (6.0, 0.2, 3.55), (0, -135, 0)))
printed("magazine side wall L (feed port cut t 9.1-12.1)", bx(col(4.6, 0.0, 1.675), (9.0, 0.2, 3.55), (0, -135, 0)))
printed("magazine rear wall", bx(col(4.6, -1.67, 0.0), (9.0, 3.15, 0.2), (0, -135, 0)))
printed("magazine front wall (1 of 2)", bx(col(3.1, 1.68, 0.0), (5.98, 3.15, 0.2), (0, -135, 0)))
# relief at the port: the largest POLLEN on the ramp (n up to 1.6, t 10.7 + 1.475) clears a corner notch in the
# ceiling and in the cap on the port side (y 0.4 to 1.9); the port is already open there
printed("magazine front wall (2 of 2, port-side relief)",
         bx(col(9.1, 1.68, 0.0), (5.98, 3.15, 0.2), (0, -135, 0))
         - bx(col(10.7, 1.65, 1.15), (3.4, 1.5, 0.7), (0, -135, 0)))
printed("magazine top cap (port-side relief)",
         bx(col(12.2, 0.0, 0.0), (0.2, 3.15, 3.15), (0, -135, 0))
         - bx(col(12.1, 0.0, 1.15), (0.6, 1.5, 3.6), (0, -135, 0)))

# blade plate + side tab with a slot for the crank pin (the slot is cut before the pin is added)
blade = bx(OUTLET, (0.2, 3.15, 3.55), (0, -135, 0))
tab = bx((3.8, -1.85, BLADE_Z), (1.2, 0.7, 0.28))
blade = blade + tab - bx((3.725, PIN_Y_CLOSED, BLADE_Z), (0.95, 0.22, 2.0))
printed("S1 blade and side tab", blade, moves="gate", up=(135, 45, 0))

# servo, horn and crank in its closed (+45 deg) and open (-45 deg) positions
bought("S1 servo REV-41-3334 body", bx((SERVO_O[0], SERVO_O[1], 6.85 - SERVO_H / 2 / S),
                                       (SERVO_U / S, SERVO_V / S, SERVO_H / S)), "REV-41-3334 Smart Servo V2")
bought("S1 horn REV-41-1820", bx((SERVO_O[0], SERVO_O[1], HORN_Z), (HORN_L / S, HORN_W / S, HORN_T / S)),
       "REV-41-1820 25T double arm", basis="sourced")


def crank(name, pin_y, poses):
    pin = (PIN_X, pin_y)
    ang = 135 if pin_y > SERVO_O[1] else -135
    arm_len = ((pin[0] - SERVO_O[0]) ** 2 + (pin[1] - SERVO_O[1]) ** 2) ** 0.5
    mid = ((pin[0] + SERVO_O[0]) / 2, (pin[1] + SERVO_O[1]) / 2)
    s = bx((mid[0], mid[1], CRANK_Z), (arm_len, 0.3, 0.28), (0, 0, ang))
    s = s + cy((SERVO_O[0], SERVO_O[1], 7.27), 12.7, 0.36, (0, 0, 0))
    s = s + cy((pin[0], pin[1], 7.30), 5.0, 0.36)
    printed(name, s, poses=poses, up=(45, 45, 0))


CRANK_CLOSED = [p for p in ["start", "pickup", "handover_lift_entry", "lift", "lift_min", "lift_max", "handover_ramp",
                            "handover_port", "full", "full_min", "full_max", "door_open"]]
crank("S1 crank arm (closed)", PIN_Y_CLOSED, CRANK_CLOSED)
crank("S1 crank arm (open)", PIN_Y_OPEN, ["open"])

# nose colour sensor (counts POLLEN in) and its bracket
bought("nose colour sensor REV-31-1557", bx((8.0, 6.25, 2.6), (1.634, 0.661, 0.591)), "REV-31-1557 Color Sensor V3")
printed("nose sensor bracket", bx((8.0, 6.105, 2.7), (1.9, 0.29, 0.9)))

# ---- balls (layout inches) ---------------------------------------------------------------------
# nominal stack: rests on the blade (t 0.1), against the rear wall (n -1.575 + 1.4), each ball touching the next
COLUMN_NOM = [col(1.505 + 2.8 * k, -0.17) for k in range(4)]
for i, c in enumerate(COLUMN_NOM, 1):
    ball_part(f"ball {i} (column, nominal)", ball(c), ["start", "full", "open"] if i > 1 else ["start", "full", "door_open"])
ball_part("ball on wheel (launch pocket)", ball((6.0, 0.0, 7.17)), ["open"])
ball_part("POLLEN in grip", ball((9.4711, 4.0, 1.83)), ["pickup"])
ball_part("POLLEN on grip top (hand-over 2)", ball((7.6, 4.0, 3.4)), ["handover_lift_entry"])
ball_part("POLLEN on lift (nominal)", ball((2.6167, 4.0, 9.8354)), ["lift"])
ball_part("POLLEN on transfer ramp", ball((-3.3177, 1.9739, 15.033)), ["handover_ramp"])
# hand-over 3 start: the top carry flight (flight 3) pushes the POLLEN up the carry run, same offset as on the lift
# (flight 3 + (lift ball - flight 2)); the top wrap flight that releases it is not in the layout
ball_part("POLLEN at lift top (hand-over 3)", ball((0.4325, 4.0, 13.186)), ["handover_top"])
ball_part("POLLEN at feed port", ball((-3.3546, 0.9, 14.8546)), ["handover_port"])
# ramp normal (upward face of the transfer ramp), from the ramp's own rotation
# worked out from the layout rotation (x by 153.43 deg, then y by -135 deg) applied to the plate's up axis:
RAMP_N = (0.6325, -0.4472, 0.6325)
RAMP_REST = (-3.3177, 1.9739, 15.033)     # nominal POLLEN centre, 1.4 in off the ramp face

# smallest and largest POLLEN resting on the ramp face (centre moves along the face normal by r - 1.4)
for tag, dia in (("min", BALL_MIN_D), ("max", BALL_MAX_D)):
    r = dia / 2 / S
    rc = shift(RAMP_REST, RAMP_N, r - 1.4)
    ball_part(f"POLLEN on transfer ramp ({tag})", ball(rc, dia), [f"ramp_{tag}"])

# smallest and largest POLLEN, same stacking rule: each ball rests on the one below (or the ramp floor)
for tag, dia, pose in (("min", BALL_MIN_D, "full_min"), ("max", BALL_MAX_D, "full_max")):
    r = dia / 2 / S
    for k in range(4):
        n = -(1.575 - r) + 0.005         # rests on the rear wall of the column
        t = 0.1 + r + k * 2 * r + 0.005  # on the blade for k = 0, then each on the one below
        ball_part(f"ball column {tag} {k + 1}", ball(col(t, n)[0:3], dia), [pose])
    lift_pos = shift(shift((2.6167, 4.0, 9.8354), D_VEC, r - 1.4), (0.8379, 0.0, 0.5457), r - 1.4)  # on the strand, against the flight
    ball_part(f"POLLEN on lift ({tag})", ball(lift_pos, dia), [f"lift_{tag}"])

# ---- field parts that meet the mechanism -------------------------------------------------------
G = (9.4711, 4.0)   # FLOWER axis = where the grip holds the POLLEN in the pickup pose
field("FLOWER tube (scoring volume, pickup pose)",
      cy((G[0], G[1], 12.525), 127.0, 17.95) - cy((G[0], G[1], 12.525), 101.6, 18.5), poses=["pickup"])
field("FLOWER lower ring (on tiles, hole 2.79 in)",
      cy((G[0], G[1], 0.2), 127.0, 0.4) - cy((G[0], G[1], 0.2), 70.9, 0.5), poses=["pickup"])
field("launcher motor (direct drive)", cy((6.0, -2.26, 4.0), 43.7, 3.54, (90, 0, 0)))
field("launcher grip wheel", cy((6.0, 0.0, 4.0), 90.0, 0.98, (90, 0, 0)))
field("flywheel backplate", bx((4.0, 0.0, 4.2), (0.3, 3.0, 2.2)))
field("hood half L", bx((7.5, 0.85, 6.24), (1.6, 1.5, 0.2), (0, -68, 0)))
field("hood half R", bx((7.5, -0.85, 6.24), (1.6, 1.5, 0.2), (0, -68, 0)))
field("release sensor (hood, launcher stage)", bx((8.0, 2.4, 6.6), (1.634, 0.591, 0.661)))
field("deck plate", bx((-2.375, 0.0, 3.1), (11.75, 8.4, 0.2)))
field("side rail L", bx((-2.0, 4.55, 2.95), (12.0, 0.59, 0.59)))
field("side rail R", bx((-2.0, -4.55, 2.95), (12.0, 0.59, 0.59)))
field("drive motor L", cy((0.0, 5.51, 1.77), 43.7, 4.58, (90, 0, 0)))
field("drive motor R", cy((0.0, -5.51, 1.77), 43.7, 4.58, (90, 0, 0)))
field("top sign post", bx((-7.5, 3.5, 9.9), (0.6, 0.6, 13.4)))

# ---- poses (CAD frame: the blade's travel is +91.44 mm in X, the layout's -3.6 in in y) -------------
POSES = {
    "start": {},                 # four POLLEN pre-loaded in the column, blade closed, nothing on the lift
    "pickup": {},                # grip holds one POLLEN from the FLOWER opening
    "handover_lift_entry": {},   # POLLEN on the grip top, flight coming through
    "lift": {},                  # POLLEN on a carry flight
    "lift_min": {}, "lift_max": {},
    "handover_top": {},          # POLLEN pushed by the top carry flight, at the lift top
    "handover_ramp": {},         # POLLEN on the transfer ramp, lift top to the port
    "handover_port": {},         # POLLEN going into the column's side port
    "full": {},                  # four nominal POLLEN in the column
    "full_min": {}, "full_max": {},
    "ramp_min": {}, "ramp_max": {},
    "open": {"gate": Location((91.44, 0, 0))},   # blade slid out: one POLLEN drops onto the launch wheel
    "door_open": {},             # side door open 90 deg, stopped
}

# ---- OK pairs: real contacts and press fits, each with its reason ---------------------------------
OK = [
    ("intake grip wheel", "intake shaft", "shaft runs into the wheel hub"),
    ("intake sprocket 15T", "intake shaft", "sprocket on the shaft"),
    ("intake Core Hex*", "intake shaft", "shaft leaves the motor output"),
    ("intake bearing", "intake bearing block", "press fit in the block seat"),
    ("intake bearing", "intake shaft", "bearing bore on the shaft, 0.13 mm clearance"),
    ("lift bottom sprocket*", "lift bottom shaft", "sprocket on the shaft"),
    ("lift chain 2 sprocket*", "lift bottom shaft", "sprocket on the shaft"),
    ("lift top sprocket*", "lift top shaft", "sprocket on the shaft"),
    ("lift*sprocket*", "lift*strand*", "chain wraps the sprocket"),
    ("lift*sprocket*", "chain 2*", "chain wraps the sprocket"),
    ("lift*sprocket*", "lift*flight*", "flight wraps the sprocket"),
    ("bearing lift *", "lift shaft block *", "press fit in the block seat"),
    ("bearing lift *", "lift*shaft*", "bearing bore on the shaft"),
    ("hinge pin *", "side door (closed)", "pin in the knuckle bore, 0.15 mm clearance"),
    ("hinge pin *", "side door (open 90 deg)", "pin in the knuckle bore, same axis"),
    ("nose colour sensor*", "nose sensor bracket", "sensor clipped into its bracket"),
    ("S1 horn*", "S1 servo*", "horn on the servo spline"),
    ("S1 crank arm*", "S1 horn*", "crank hub on the horn"),
    ("S1 crank arm*", "S1 blade*", "pin rides in the tab's slot"),
]
