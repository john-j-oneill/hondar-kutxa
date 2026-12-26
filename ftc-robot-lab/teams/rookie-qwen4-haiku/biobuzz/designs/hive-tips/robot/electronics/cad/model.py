"""Electronics module of the hive-tips robot: Control Hub, battery and tray, main switch and rear panel,
sign post with two signs. Robot coordinates: mm, X right, Y forward, Z up, Z = 0 on the tiles.

Constants first. Each has its source: sourced (file), computed, or assumed.
"""
import json
from fnmatch import fnmatch
from pathlib import Path

from build123d import Box, Location, Plane, Solid
import cad as cadlib   # scripts/cad.py, for loading the intake's model

HERE = Path(__file__).resolve()

# ---- clearances and fasteners -------------------------------------------------------------
M3_THROUGH = 3.4      # sourced: REV-31-1595 mounting holes 3.4 (inventory/dimensions.csv); used for every clearance hole
M3_HEAD_D = 5.5       # assumed: M3 socket/button head, 5.5 dia
M3_HEAD_H = 2.5       # assumed: M3 head height
M3_SHANK_R = 1.5      # sourced: M3 major dia 3.0
INSERT_OD = 4.2       # sourced: M3-heat-set-insert, dimensions.csv (4.2 OD, 4.0 long)
INSERT_LEN = 4.0      # sourced: same row, 4.0 long; the 5.7 mm insert in prices.csv does not fit the 5.1 mm deck
INSERT_HOLE = 4.0     # sourced: same row, install hole 4.0
INSERT_BORE = 3.1     # assumed: bore for the M3 thread, 0.05 clearance so the screw touches the bore and does not overlap
PRINT_MAT = "PETG"    # assumed: a robust material for panels and signs (the rule asks for robust signs)

# ---- the robot's fixed positions (interfaces.md section 2) --------------------------------
DECK_TOP = 85.1       # sourced: interfaces.md section 2, deck Z 80.0 to 85.1
DECK_BOT = 80.0
HUB_X = 51.5          # sourced: REV-31-1595, 103 wide
HUB_Y = -99.1         # sourced: hub centre; holes at Y -163.1 and -35.1 (interfaces J3)
HUB_H = 29.5          # sourced: REV-31-1595 height 29.5, long side 143 along Y
HUB_HOLES = [(-44, -163.1), (44, -163.1), (-44, -35.1), (44, -35.1)]   # sourced: X +/-44, Z +/-64 about the hub centre
SWITCH_X, SWITCH_Y, SWITCH_Z = 0, -208, 292    # sourced: switch Z (interfaces); Y moved from -216 to -208 so the rocker stays behind Y -217 (coach fix)
POST_X, POST_Y = -89, -190.5                   # assumed: sign post (interfaces); J4 bolts at X -93.9 and -83.9, Y -190.5
POST_BOLTS = [(-93.9, -190.5), (-83.9, -190.5)]   # sourced: interfaces J4
TRAY_TABS = [(60, -168.0), (140, -168.0), (60, -34.7), (140, -34.7)]   # assumed: tray tab screws, outside the battery
FOOT_BOLTS = [(-60, -198.5), (60, -198.5)]          # assumed: rear-panel foot screws into the deck
LID_HOLES = [(60, -161.9), (140, -161.9), (60, -41.4), (140, -41.4)]   # assumed: lid screws into the tray end walls
SIGN_HOLES = [(-75, 190), (75, 190), (-75, 246), (75, 246)]          # assumed: rear sign screws (X, Z) into the rear panel
BATTERY = (55.5, 146.0, -158.4, -44.9, 88.1, 111.1)   # sourced: REV-31-1302 90.5 x 113.5 x 23 (dims); placed on the tray floor
TRAY = (51.6, 150.0, -164.9, -38.4)   # assumed: tray outline (X0, X1, Y0, Y1); walls 3.5 side, 6 end; tray top Z 111.1
SIGN_TOP = (-171.5, -6.5, -217.0, -141.0, 321.0, 324.0)  # assumed: 165 x 76 x 3 sign (sourced size: 6.5 x 3.0 in, robot-56/57)
SIGN_REAR = (-82.5, 82.5, 180.0, 256.0)  # assumed: rear sign 165 x 76 (X, Z); Y -219 to -216
PANEL = (-85.0, 85.0, -208.0, -202.0, 85.1, 306.0)  # assumed: rear panel plate (X0, X1, Y outer, Y inner, Z0, Z1)
FOOT_Y = -195.0       # assumed: rear panel foot reaches to Y -195 on the deck, clear of the post base (X -77 up)
POST_HALF = 10.0      # assumed: post is 20 x 20
POST_TOP = 321.0      # assumed: column top, sign sits on it


def box(x0, x1, y0, y1, z0, z1):
    return Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) * Box(x1 - x0, y1 - y0, z1 - z0)


def cyl(x, y, z, direction, length, r):
    """A cylinder from point (x, y, z) going `length` along `direction`."""
    return Solid.make_cylinder(r, length, Plane(origin=(x, y, z), z_dir=direction))


def insert(x, y, z, direction):
    """An M3 heat-set insert: a tube with plastic round it in its pocket. Starts at the pocket's far end (z)."""
    return cyl(x, y, z, direction, INSERT_LEN, INSERT_OD / 2) - cyl(x, y, z, direction, INSERT_LEN, INSERT_BORE / 2)


def pocket(x, y, z, direction, depth=INSERT_LEN):
    """Hole for an insert, from the host's face z, 4.0 dia, `depth` deep, with a little air past the face."""
    return cyl(x, y, z, direction, depth, INSERT_HOLE / 2)


def clearance(x, y, z, direction, length):
    return cyl(x, y, z, direction, length, M3_THROUGH / 2)


def screw(x, y, face, direction, length):
    """Screw: head on the far side of the face (outward), shank `length` into the part along `direction`."""
    d = direction
    back = tuple(-c for c in d)
    head = cyl(x, y, face[2], back, M3_HEAD_H, M3_HEAD_D / 2)
    shank = cyl(x, y, face[2], d, length, M3_SHANK_R)
    return head + shank


# ---- the stand-in deck (drive module not written yet; outline from interfaces.md section 2) -------
DECK_OUTLINE = box(-86, 150, -209, 86, DECK_BOT, DECK_TOP) + box(-104, -86, -203, -178, DECK_BOT, DECK_TOP)
UP = (0, 0, 1)
DOWN = (0, 0, -1)
DECK_TOOLS = []
for x, y in HUB_HOLES:
    DECK_TOOLS += [("pocket", pocket(x, y, DECK_TOP - INSERT_LEN, UP, INSERT_LEN + 1)),
                   ("through", clearance(x, y, DECK_BOT - 1, UP, DECK_TOP - DECK_BOT + 2))]
for x, y in TRAY_TABS:
    DECK_TOOLS += [("pocket", pocket(x, y, DECK_TOP - INSERT_LEN, UP, INSERT_LEN + 1))]
for x, y in FOOT_BOLTS:
    DECK_TOOLS += [("pocket", pocket(x, y, DECK_TOP - INSERT_LEN, UP, INSERT_LEN + 1))]
for x, y in POST_BOLTS:
    DECK_TOOLS += [("through", clearance(x, y, DECK_BOT - 1, UP, DECK_TOP - DECK_BOT + 2))]
deck = DECK_OUTLINE
for _, t in DECK_TOOLS:
    deck = deck - t
deck = deck.solids()[0]

# Holes this module needs in the drive's deck. robot.py cuts them from the real deck when the robot is joined.
CUTS = [("drive: deck", t, "electronics: insert pocket or screw hole") for _, t in DECK_TOOLS]

# ---- the Control Hub (REV-31-1595): box 103 x 143 x 29.5, mounting holes through its full height -----
hub = box(-51.5, 51.5, -170.6, -27.6, DECK_TOP, DECK_TOP + HUB_H)
for x, y in HUB_HOLES:
    hub = hub - clearance(x, y, DECK_TOP - 1, UP, HUB_H + 2)
hub = hub.solids()[0]

# ---- the battery (REV-31-1302) on the tray floor, and the tray --------------------------------------
bx0, bx1, by0, by1, bz0, bz1 = BATTERY
battery = box(bx0, bx1, by0, by1, bz0, bz1)
tx0, tx1, ty0, ty1 = TRAY
TZ0, TZ1 = DECK_TOP, 111.1
floor_top = bz0            # battery sits on the floor, Z 88.1
tray = box(tx0, tx1, ty0, ty1, TZ0, floor_top)                             # floor
tray = tray + box(tx0, tx1, ty0, ty0 + 6, TZ0, TZ1)                         # front end wall, 6 thick
tray = tray + box(tx0, tx1, ty1 - 6, ty1, TZ0, TZ1)                         # back end wall, 6 thick
tray = tray + box(tx0, 55.1, ty0, ty1, TZ0, TZ1)                            # left side wall, 3.5 thick
tray = tray + box(146.5, tx1, ty0, ty1, TZ0, TZ1)                           # right side wall, 3.5 thick
for x, y in TRAY_TABS:                                                          # tabs on the deck, outside the battery
    yy0, yy1 = (ty0 - 6.1, ty0) if y < -100 else (ty1, ty1 + 7.4)
    tray = tray + box(x - 4, x + 4, yy0, yy1, TZ0, floor_top)
tray = tray - box(50, 56, -158, -150, 96, 103)                             # battery lead exit in the left wall
for x, y in TRAY_TABS:
    tray = tray - clearance(x, y, TZ0 - 1, UP, 4)
for x, y in LID_HOLES:
    tray = tray - pocket(x, y, TZ1, DOWN, INSERT_LEN + 1)
tray = tray.solids()[0]
lid = box(52.0, 150.0, ty0, ty1, TZ1, TZ1 + 3.0)
for x, y in LID_HOLES:
    lid = lid - clearance(x, y, TZ1 + 4, DOWN, 6)
lid = lid.solids()[0]

# ---- the main switch (REV-31-1387, snap in a 27.5 x 10.6 hole in the rear panel) -----------------
sw_bezel = box(-15.1, 15.1, SWITCH_Y - 2, SWITCH_Y, SWITCH_Z - 6.8, SWITCH_Z + 6.8)
sw_rocker = box(-12.4, 12.4, SWITCH_Y - 8.5, SWITCH_Y, SWITCH_Z - 4.1, SWITCH_Z + 4.1)
sw_body = box(-12.9, 12.9, SWITCH_Y, SWITCH_Y + 19.4, SWITCH_Z - 5.15, SWITCH_Z + 5.15)
switch = (sw_bezel + sw_rocker + sw_body).solids()[0]

# ---- the rear panel with the switch hole and the sign's inserts ---------------------------------------
px0, px1, py0, py1, pz0, pz1 = PANEL
panel = box(px0, px1, py0, py1, pz0, pz1) + box(-77.0, px1, py1, FOOT_Y, pz0, pz0 + 6.0)
panel = panel - box(-13.75, 13.75, py0 - 1, py1 + 1, SWITCH_Z - 5.3, SWITCH_Z + 5.3)
for x, z in SIGN_HOLES:
    panel = panel - pocket(x, py0, z, (0, 1, 0), INSERT_LEN + 0.5)
for x, y in FOOT_BOLTS:
    panel = panel - clearance(x, y, pz0 - 1, UP, 8)
panel = panel.solids()[0]

sign_rear = box(SIGN_REAR[0], SIGN_REAR[1], py0 - 3, py0, SIGN_REAR[2], SIGN_REAR[3])
for x, z in SIGN_HOLES:
    sign_rear = sign_rear - clearance(x, py0 - 4, z, (0, 1, 0), 6)
sign_rear = sign_rear.solids()[0]

# ---- the sign post (20 x 20 column on the deck, bolted up from below) and the top sign -------------
post = box(POST_X - POST_HALF, POST_X + POST_HALF, POST_Y - POST_HALF, POST_Y + POST_HALF, DECK_TOP, POST_TOP)
for x, y in POST_BOLTS:
    post = post - pocket(x, y, DECK_TOP, UP, INSERT_LEN + 0.5)
    post = post - pocket(x, y, POST_TOP, DOWN, INSERT_LEN + 0.5)
post = post.solids()[0]

sign_top = box(SIGN_TOP[0], SIGN_TOP[1], SIGN_TOP[2], SIGN_TOP[3], SIGN_TOP[4], SIGN_TOP[5])
for x, y in POST_BOLTS:
    sign_top = sign_top - clearance(x, y, SIGN_TOP[5] + 1, DOWN, 6)
sign_top = sign_top.solids()[0]

# ---- the parts: bought, printed, fasteners ---------------------------------------------------------------
PARTS = [
    {"name": "control hub", "kind": "bought", "solid": hub, "part": "REV-31-1595", "basis": "sourced"},
    {"name": "battery", "kind": "bought", "solid": battery, "part": "REV-31-1302", "basis": "sourced"},
    {"name": "main switch", "kind": "bought", "solid": switch, "part": "REV-31-1387", "basis": "sourced"},
    {"name": "battery tray", "kind": "printed", "solid": tray, "material": PRINT_MAT, "walls": 4, "infill": 30, "qty": 1},
    {"name": "battery lid", "kind": "printed", "solid": lid, "material": PRINT_MAT, "walls": 3, "infill": 20, "qty": 1},
    {"name": "rear panel", "kind": "printed", "solid": panel, "material": PRINT_MAT, "walls": 4, "infill": 30, "qty": 1,
     "up": (90, 0, 0)},
    {"name": "rear sign", "kind": "printed", "solid": sign_rear, "material": PRINT_MAT, "walls": 3, "infill": 20, "qty": 1,
     "up": (90, 0, 0)},
    {"name": "sign post", "kind": "printed", "solid": post, "material": PRINT_MAT, "walls": 4, "infill": 30, "qty": 1,
     "up": (90, 0, 0)},
    {"name": "top sign", "kind": "printed", "solid": sign_top, "material": PRINT_MAT, "walls": 3, "infill": 20, "qty": 1},
    {"name": "drive: deck", "kind": "field", "solid": deck, "stand_in": True},
    # the drive's path from the deck to the floor, so the deck is held by the intake's group (section 2, J2b):
    {"name": "drive: side rail right", "kind": "field", "solid": box(108, 123, -203, 102, 64.5, DECK_BOT), "stand_in": True},
    {"name": "drive: post right", "kind": "field", "solid": box(111, 120, 94.5, 103.5, 16.15, 64.5), "stand_in": True},
    {"name": "drive: floor", "kind": "field", "solid": box(-180, 160, 94, 196, 4.15, 16.15) - box(-120, -84, 90, 160, 0, 20),
     "stand_in": True},
]

for i, (x, y) in enumerate(HUB_HOLES, 1):
    PARTS.append({"name": f"insert M3 hub {i}", "kind": "bought", "solid": insert(x, y, DECK_TOP - INSERT_LEN, UP),
                  "part": "M3-heat-set-insert", "basis": "sourced"})
    PARTS.append({"name": f"screw M3 x 35 hub {i}", "kind": "bought", "solid": screw(x, y, (x, y, HUB_H + DECK_TOP), DOWN, 35),
                  "part": "G5346327", "basis": "sourced"})
for i, (x, y) in enumerate(TRAY_TABS, 1):
    PARTS.append({"name": f"insert M3 tray {i}", "kind": "bought", "solid": insert(x, y, DECK_TOP - INSERT_LEN, UP),
                  "part": "M3-heat-set-insert", "basis": "sourced"})
    PARTS.append({"name": f"screw M3 x 8 tray {i}", "kind": "bought", "solid": screw(x, y, (x, y, DECK_TOP + 3.0), DOWN, 7),
                  "part": "M3 x 8 screw", "basis": "assumed"})
for i, (x, y) in enumerate(LID_HOLES, 1):
    PARTS.append({"name": f"insert M3 lid {i}", "kind": "bought", "solid": insert(x, y, TZ1 - INSERT_LEN, UP),
                  "part": "M3-heat-set-insert", "basis": "sourced"})
    PARTS.append({"name": f"screw M3 x 8 lid {i}", "kind": "bought", "solid": screw(x, y, (x, y, TZ1 + 3.0), DOWN, 7),
                  "part": "M3 x 8 screw", "basis": "assumed"})
for i, (x, y) in enumerate(FOOT_BOLTS, 1):
    PARTS.append({"name": f"insert M3 foot {i}", "kind": "bought", "solid": insert(x, y, DECK_TOP - INSERT_LEN, UP),
                  "part": "M3-heat-set-insert", "basis": "sourced"})
    PARTS.append({"name": f"screw M3 x 10 foot {i}", "kind": "bought", "solid": screw(x, y, (x, y, pz0 + 6.0), DOWN, 10),
                  "part": "M3 x 10 screw", "basis": "assumed"})
for i, (x, z) in enumerate(SIGN_HOLES, 1):
    PARTS.append({"name": f"insert M3 sign {i}", "kind": "bought", "solid": insert(x, py0, z, (0, 1, 0)),
                  "part": "M3-heat-set-insert", "basis": "sourced"})
    PARTS.append({"name": f"screw M3 x 8 sign {i}", "kind": "bought", "solid": screw(x, py0 - 3, (x, py0 - 3, z), (0, 1, 0), 7),
                  "part": "M3 x 8 screw", "basis": "assumed"})
for i, (x, y) in enumerate(POST_BOLTS, 1):
    PARTS.append({"name": f"insert M3 post {i}", "kind": "bought", "solid": insert(x, y, DECK_TOP, UP),
                  "part": "M3-heat-set-insert", "basis": "sourced"})
    PARTS.append({"name": f"screw M3 x 10 post {i}", "kind": "bought", "solid": screw(x, y, (x, y, DECK_BOT), UP, 9.1),
                  "part": "M3 x 10 screw", "basis": "assumed"})
    PARTS.append({"name": f"insert M3 top sign {i}", "kind": "bought", "solid": insert(x, y, POST_TOP - INSERT_LEN, UP),
                  "part": "M3-heat-set-insert", "basis": "sourced"})
    PARTS.append({"name": f"screw M3 x 8 top sign {i}", "kind": "bought", "solid": screw(x, y, (x, y, SIGN_TOP[5]), DOWN, 7),
                  "part": "M3 x 8 screw", "basis": "assumed"})

# ---- the finished intake, in every one of its poses (interfaces.md section 2: no overlap in any pose) ----
# neighbours() only places the rest pose, so the intake's parts are copied here with their groups and poses.
# Only parts that come near this module's space are kept; the intake's drop list (robot.json) is applied.
INTAKE_FILE = HERE.parents[3] / "cad" / "model.py"
INTAKE_DROP = json.loads((HERE.parents[2] / "robot.json").read_text())["modules"]["intake"].get("drop", [])
ENVELOPE = (-115, 160, -240, -20, 75, 335)   # X0, X1, Y0, Y1, Z0, Z1: every electronics part lies inside, with a margin
intake = cadlib.load(INTAKE_FILE)
INTAKE_POSES = intake.POSES


def near(b):
    x0, x1, y0, y1, z0, z1 = ENVELOPE
    return b.max.X > x0 and b.min.X < x1 and b.max.Y > y0 and b.min.Y < y1 and b.max.Z > z0 and b.min.Z < z1


stand = []
for p in intake.PARTS:
    if p["kind"] == "field" or p.get("stand_in") or any(fnmatch(p["name"], d) for d in INTAKE_DROP):   # field: other modules' placeholders
        continue
    allowed = p.get("poses", list(INTAKE_POSES))
    hits = []
    for P in allowed:
        loc = INTAKE_POSES[P].get(p["moves"]) if p.get("moves") else None
        s = loc * p["solid"] if loc else p["solid"]
        if near(s.bounding_box()):
            hits.append(P)
    if not hits:
        continue
    d = {"name": f"intake: {p['name']}", "kind": "ball" if p["kind"] == "ball" else "field", "solid": p["solid"], "stand_in": True,
         "poses": [f"at {P}" for P in hits] + (["idle"] if "start" in hits else [])}
    if p.get("moves"):
        d["moves"] = f"intake: {p['moves']}"
    stand.append(d)
PARTS += stand

USED = {d["moves"] for d in stand if "moves" in d}
POSES = {f"at {P}": {f"intake: {g}": loc for g, loc in pose.items() if f"intake: {g}" in USED}
         for P, pose in INTAKE_POSES.items()}
POSES["idle"] = POSES["at start"]     # the robot's rest pose for this module: the intake at its start

# Pairs that touch or overlap on purpose. Press-fit inserts are 0.1 mm bigger than their holes.
OK = [
    ("insert M3 hub *", "drive: deck", "heat-set insert pressed into its 4.0 pocket, 0.1 mm interference"),
    ("insert M3 tray *", "drive: deck", "heat-set insert pressed into its 4.0 pocket, 0.1 mm interference"),
    ("insert M3 foot *", "drive: deck", "heat-set insert pressed into its 4.0 pocket, 0.1 mm interference"),
    ("insert M3 post *", "sign post", "heat-set insert pressed into the post base, 0.1 mm interference"),
    ("insert M3 top sign *", "sign post", "heat-set insert pressed into the column top, 0.1 mm interference"),
    ("insert M3 lid *", "battery tray", "heat-set insert pressed into the tray end wall, 0.1 mm interference"),
    ("insert M3 sign *", "rear panel", "heat-set insert pressed into the rear panel, 0.1 mm interference"),
]
