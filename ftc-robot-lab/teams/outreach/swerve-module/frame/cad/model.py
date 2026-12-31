"""The frame for the four swerve modules, with the electronics on it.

    python3 scripts/cad.py teams/outreach/swerve-module/frame [--fast]

frame.py: sizes and printed parts. This file: bought parts, fasteners, the modules, wiring, poses.
Module 0 (front left) is the module's real CAD, as field parts, and moves: pod turned, belts at both ends of their
slide, lifted out. Modules 1 to 3 are its real deck, motor and tyre, turned to their corners. The four side parts are
one solid turned in quarter turns, so what is checked at corner 0 holds at every corner."""
import importlib.util, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build123d import Location, Plane, Pos, Rot, Solid

import frame as F
from frame import W, T, block, cylx, cyly, cylz, prism, one

_spec = importlib.util.spec_from_file_location("swerve_module", F.MODULE_CAD / "model.py")
SM = importlib.util.module_from_spec(_spec)
sys.modules["swerve_module"] = SM
_spec.loader.exec_module(SM)

PARTS, OK = [], []
WALLS, INFILL = 4, 10      # side parts: strength checked with these (cad.md)


def add(name, kind, solid, moves=None, **kw):
    PARTS.append(dict(name=name, kind=kind, solid=solid, **({"moves": moves} if moves else {}), **kw))


def bought(name, solid, part, basis="sourced", moves=None, **kw):
    add(name, "bought", one(solid, name), moves, part=part, basis=basis, **kw)


# ---------------------------------------------------------------- printed
_side, _key, _cradle, _lid = F.side(), F.corner_key(), F.cradle(), F.lid()
SIDES = ["front", "right", "back", "left"]
CORNERS = ["front left", "front right", "back right", "back left"]
for k in range(4):     # the four side files are the same shape: print any one of them four times
    add(f"side {SIDES[k]}", "printed", T(k) * _side, material="PETG", up=(0, 0, -90 * k), walls=WALLS, infill=INFILL)
# one file each, printed four times; the other three corners are drawn as field copies (same solid, checked at corner 0)
add("corner key", "printed", _key, material="PETG", up=(180, 0, 0), walls=4, infill=100, qty=4)
add("finger guard", "printed", _lid, material="PETG", up=(180, 0, 0), walls=2, infill=20, qty=4)
for k in (1, 2, 3):
    add(f"corner key copy {CORNERS[k]}", "field", T(k) * _key)
    add(f"finger guard copy {CORNERS[k]}", "field", T(k) * _lid)
# bumper: one TPU file, printed four times in red (and four more in blue)
_bumper = F.bumper()
add("corner bumper", "printed", _bumper, material="TPU", up=(0, 0, 0), walls=2, infill=15, qty=4, color="#c8102e")
for k in (1, 2, 3):
    add(f"corner bumper copy {CORNERS[k]}", "field", T(k) * _bumper, color="#c8102e")
BATTERY_OUT = ["battery finger back", "battery up 50", "battery up 100"]


# ---------------------------------------------------------------- fasteners (all M3)
def screw(seat, length, d, head_d=5.5, head_h=3.0):
    back = tuple(-v for v in d)
    return (Solid.make_cylinder(head_d / 2, head_h, Plane(origin=seat, z_dir=back)) +
            Solid.make_cylinder(1.5, length + 0.01, Plane(origin=tuple(s - 0.01 * v for s, v in zip(seat, d)), z_dir=d)))


def csk(face, length, d):
    """Countersunk: head flush with `face`, `length` overall."""
    return (Solid.make_cone(3.0, 1.5, 1.5, Plane(origin=face, z_dir=d)) +
            Solid.make_cylinder(1.5, length - 1.49, Plane(origin=tuple(s + 1.49 * v for s, v in zip(face, d)), z_dir=d)))


def insert(mouth, d):
    p = Plane(origin=mouth, z_dir=d)
    return Solid.make_cylinder(2.3, F.L.INSERT_L, p) - Solid.make_cylinder(1.5, F.L.INSERT_L, p)


def pt(loc, p):
    return tuple((loc * Pos(*p)).position)


def dr(loc, d):
    return tuple(a - b for a, b in zip(pt(loc, d), pt(loc, (0, 0, 0))))


def fix(name, loc, screw_solid, length, kind_, seat_insert, d_insert, side_part, poses=None):
    kw = {} if poses is None else {"poses": poses}     # NOT_COMP is still being filled: keep the list itself
    bought(f"screw M3 x {length} {name}", loc * screw_solid, f"M3x{length}-{kind_}", **kw)
    bought(f"insert {name}", loc * insert(seat_insert, d_insert), "M3x5.7-insert", **kw)
    OK.append((f"insert {name}", side_part, "heat-set insert melted into its 4.2 hole"))


# ledge screws and inserts: the module's own four, at every corner (the module's BOM lists them)
for k in range(4):
    for i, (x, y) in enumerate(F.L.FLANGE_SCREWS):
        host = f"side {SIDES[k]}" if i < 2 else f"side {SIDES[(k - 1) % 4]}"
        fix(f"ledge {i} {CORNERS[k]}", T(k), screw((x, y, F.L.FLANGE_SEAT), 12, (0, 0, -1)), 12, "SHCS",
            (x, y, F.L.LEDGE_Z[1]), (0, 0, -1), host)
    # the corner key: one screw into each arm
    for j, (x, y) in enumerate(F.KEY_SCREWS):
        fix(f"key {j} {CORNERS[k]}", T(k), screw((x, y, F.CH1 - 3.2), 8, (0, 0, -1)), 8, "SHCS",
            (x, y, F.ZW), (0, 0, -1), f"side {SIDES[k]}" if j == 0 else f"side {SIDES[(k - 1) % 4]}")

# Control Hub on the right side, Servo Hub on the back, battery and switch on the left, the front free
FRONT, RIGHT, BACK, LEFT = T(0), T(1), T(2), T(3)
M = W / 2
Y0 = F.T_WALL                      # the wall's inner face
MOUTH = Y0 - F.RECESS


def hub(name, part, loc, poses=None):
    s = block((M - 71.5, M + 71.5), (Y0, Y0 + 29.5), (67.5 - 51.5, 67.5 + 51.5))
    for dx in (-1, 1):
        for dz in (-1, 1):
            x, z = M + dx * 64, 67.5 + dz * 44
            s -= block((min(x - dx * 6.5, x + dx * 8), max(x - dx * 6.5, x + dx * 8)), (Y0 + 9.6, Y0 + 31),
                       (min(z - dz * 6.5, z + dz * 8), max(z - dz * 6.5, z + dz * 8)))
            s -= cyly(1.7, Y0 - 1, Y0 + 31, x, z)
    bought(name, loc * s, part, **({"poses": poses} if poses is not None else {}))


hub("Control Hub", "REV-31-1595", RIGHT)
for dx in (-64, 64):
    for dz in (-44, 44):
        fix(f"control hub {dx} {dz}", RIGHT, screw((M + dx, Y0 + 9.6, 67.5 + dz), 16, (0, -1, 0)), 16, "SHCS",
            (M + dx, MOUTH, 67.5 + dz), (0, -1, 0), "side right")

# Servo Hub, REV's drawing REV-11-1855-DR: 85.7 x 47.6 x 14.5, holes 76.2 x 38.1 on 6.4 flanges, the wire
# terminals (18.2 deep, 2.2 past the end) at one short end, servo ports on the two long edges
_sh = block((M - 42.85, M + 42.85), (Y0, Y0 + 14.5), (67.5 - 23.8, 67.5 + 23.8))
for x, z in F.SH_HOLES:
    sx, sz = (1 if x > 0 else -1), (1 if z > 67.5 else -1)
    _sh -= block(sorted((M + x - sx * 4.75, M + x + sx * 6)), (Y0 + 6.4, Y0 + 20), sorted((z - sz * 4.75, z + sz * 6)))
    _sh -= cyly(2.5, Y0 - 1, Y0 + 20, M + x, z)
_sh += block((M - 45.05, M - 31.0), (Y0, Y0 + 18.2), (67.5 - 11.0, 67.5 + 11.0))
NOT_COMP = []      # every pose but "competition"; filled in once the poses are known
bought("Servo Hub", BACK * one(_sh, "sh"), "REV-11-1855")
for j, (x, z) in enumerate((F.SH_HOLES[0], F.SH_HOLES[3])):      # two diagonal screws hold its 80 g
    bought(f"washer servo hub {j}", BACK * (cyly(3.5, Y0 + 6.4, Y0 + 6.9, M + x, z) - cyly(1.6, Y0 + 6, Y0 + 7, M + x, z)),
           "M3-washer", "assumed")
    fix(f"servo hub {j}", BACK, screw((M + x, Y0 + 6.9, z), 12, (0, -1, 0)), 12, "SHCS",
        (M + x, MOUTH, z), (0, -1, 0), "side back")
hub("Expansion Hub (competition)", "REV-31-1153", FRONT, ["competition"])

# ---------------------------------------------------------------- battery cradle, battery, switch
add("battery cradle", "printed", LEFT * _cradle, material="PETG", up=(0, 0, -270), walls=3, infill=15,
    poses=[])
add("battery cradle finger held back", "field", LEFT * F.cradle(open_finger=True), poses=BATTERY_OUT)
for j, (x, z) in enumerate(F.CR_SCREWS):
    fix(f"cradle {j}", LEFT, csk((x, F.CR_BACK[1], z), 8, (0, -1, 0)), 8, "CSK", (x, MOUTH, z), (0, -1, 0), "side left")

_b = block(F.BAT_X, F.BAT_Y, F.BAT_Z) + block((F.BAT_X[0] - 6, F.BAT_X[0] + 0.01), (24.0, 28.0), (101.0, 105.0))
bought("REV battery and its lead's root", LEFT * _b, "REV-31-1302", moves="battery")
# the battery's own 150 lead ends in an XT30 and carries the fuse holder: both sit in the bay beside the switch
bought("fuse holder", LEFT * block((150.0, 162.0), (19.0, 37.0), (17.0, 62.0)), "REV-31-1302 fuse holder", "assumed")
bought("XT30 pair, battery to switch", LEFT * block((150.0, 158.0), (20.0, 29.0), (98.0, 136.0)),
       "REV-31-1302 lead", "assumed")
bought("battery lead to the fuse", LEFT * block((154.0, 158.0), (24.0, 28.0), (62.0, 98.0)), "REV-31-1302 lead", "assumed")
bought("battery lead to the XT30", LEFT * block((158.0, F.BAT_X[0] - 6.0), (24.0, 28.0), (101.0, 105.0)),
       "REV-31-1302 lead", "assumed", poses=(PLUGGED := []))

_sw = block((-15.1, 15.1), (0, 2), (-6.8, 6.8))                  # bezel; built facing +y, then leaned with the panel
_sw += block((-12.4, 12.4), (1.9, 8.5), (-4.1, 4.1))             # rocker
_sw += block((-12.9, 12.9), (-19.4, 0.01), (-5.15, 5.15))
for dx in (-10.95, -0.15):
    _sw += block((dx - 3.15, dx + 3.15), (-29.6, -19.39), (-0.4, 0.4))
bought("switch", LEFT * Pos(*F.SW_C) * Rot(F.SW_TILT, 0, 0) * _sw, "REV-31-1387")
OK += [("switch", "battery cradle", "the switch snaps into its cut-out"), ("switch", "battery cradle finger*", "as above")]

# XT30 lead from the switch to the Control Hub: out of the bay's back-end cheek, up to the wiring on the walls
bought("lead switch to hub, in the bay", LEFT * one(
    block((119.0, 123.0), (17.0, 24.0), (83.0, 87.0)) + block((119.0, 123.0), (17.0, 21.0), (83.0, 123.0)) +
    block((119.0, 123.0), (8.0, 21.0), (119.0, 123.0)), "lead"), "REV-31-1387 lead", "assumed")

# ---------------------------------------------------------------- team number: white vinyl digits on the bumper's face
if F.TEAM_NUMBER:       # one number a side, on the half left of the seam as you look at it
    from build123d import Text, extrude
    text = Pos(100.0, -F.BU_T, 100.0) * Rot(90, 0, 0) * extrude(Text(F.TEAM_NUMBER, font_size=44), 0.1)
    for k in range(4):
        for i, digit in enumerate(text.solids()):
            bought(f"number sticker {SIDES[k]} {i}", T(k) * digit, "white vinyl digit", "assumed")

# ---------------------------------------------------------------- the room the plugs need
def room(name, loc, x, y, z):
    bought(f"room for plugs: {name}", loc * block(x, y, z), "REV-cables", "assumed")


FACE = Y0 + 29.5
room("Control Hub motor, encoder, XT30", RIGHT, (M + 53, M + 68), (FACE, FACE + 25), (67.5 - 31, 67.5 + 33))
room("Control Hub sensors", RIGHT, (M - 61, M - 51), (FACE, FACE + 25), (67.5 - 37, 67.5 + 37))
room("Control Hub 3 pin row", RIGHT, (M - 39, M + 43), (FACE, FACE + 25), (67.5 - 47, 67.5 - 39))
room("Control Hub USB, from above", RIGHT, (M - 39, M - 5), (Y0 + 14, Y0 + 24), (119.0, 149.0))
room("Servo Hub servo ports, top", BACK, (M - 7, M + 27), (Y0 + 2, Y0 + 11), (91.3, 106.3))
room("Servo Hub servo ports, bottom", BACK, (M - 7, M + 27), (Y0 + 2, Y0 + 11), (28.7, 43.7))
room("Servo Hub power, RS485, USB", BACK, (M - 70, M - 45.05), (Y0, Y0 + 18), (52.0, 83.0))
OK += [("room for plugs: *", "Control Hub", "plugged in"), ("room for plugs: *", "Servo Hub", "plugged in")]

# ---------------------------------------------------------------- where the wiring runs: on the walls, over the arms
ZB = (F.ZW, 126.0)
for k in range(4):
    w = block((108.8, W - 108.8), (6.4, 11.8), (F.ZW, 127.0))       # behind the bumper's pegs
    if k == 3:
        for x in F.LIPS:
            w -= block((x - 3, x + 3), (6.0, 12.0), (F.ZW - 1, F.ZW + 7.2))
    bought(f"wiring on the {SIDES[k]} wall", T(k) * one(w, "w"), "REV-cables", "assumed")
    _a = block((100.4, 108.8), (4.4, 108.8), (F.CH1, 131.0)) + block((4.0, 108.8), (100.4, 108.8), (F.CH1, 131.0))
    bought(f"wiring over the {CORNERS[k]} arms", T(k) * one(_a.clean(), "w"), "REV-cables", "assumed")
    # a REV 4 pin joiner board at the module face, so a module comes off without pulling the soldered sensor cable
    bought(f"sensor joiner {CORNERS[k]}", T(k) * block((100.6, 108.6), (14.0, 34.0), (F.CH1, 131.0)), "REV-31-1388",
           "assumed")
    OK += [(f"wiring over the {CORNERS[k]} arms", f"wiring on the {SIDES[j]} wall", "the same bundle") for j in (k, (k - 1) % 4)]
    OK += [(f"sensor joiner {CORNERS[k]}", f"wiring over the {CORNERS[k]} arms", "in the bundle")]
OK += [("wiring on the left wall", "lead switch to hub, in the bay", "joins the bundle"),
       ("wiring over the *", "M0: cable *", "the module's cables join here")]
# spare cable: flat loops against the empty front wall, tied up through the fin's windows
bought("spare cable coils", FRONT * block((132.0, 268.0), (Y0, Y0 + 12), (40.0, 112.0)), "REV-cables", "assumed",
       poses=NOT_COMP)

# ---------------------------------------------------------------- the modules (field: finished elsewhere, not edited)
OWN = ("frame ledge", "insert frame", "screw M3 x 12 frame")
LIFT = [20, 60, 130]
M0 = [p for p in SM.PARTS if not p["name"].startswith(OWN)]
for p in M0:
    sp = p.get("poses")
    if sp is None:
        poses = None
    elif sp == ["belts short"] or sp == ["belts long"]:
        poses = sp
    else:
        poses = "nominal"
    add(f"M0: {p['name']}", "field", p["solid"], "m0 " + (p.get("moves") or "fixed"), module="swerve", _poses=poses)
for k in (1, 2, 3):
    for n in ("fixed deck", "HD Hex with 4:1 cartridge", "TPU tyre"):
        s = next(p["solid"] for p in SM.PARTS if p["name"] == n)
        add(f"M{k}: {n}", "field", T(k) * s, module=f"swerve {k}")

GROUPS = sorted({p["moves"] for p in PARTS if p.get("module") == "swerve"})


def pose(theta=0.0, slide=None, lift=0.0, drive=0.0, battery=0.0):
    base = SM.pose(theta=theta, slide=slide, drive=drive)
    up = Location((0, 0, lift))
    out = {g: up * base.get(g[3:], Location()) for g in GROUPS}
    out["battery"] = Location((0, 0, battery))
    return out


POSES = {"home": pose()}
for a in range(45, 360, 45):
    POSES[f"wheel turned {a:03d}"] = pose(theta=a)
POSES["belts short"] = pose(slide="short")
POSES["belts long"] = pose(slide="long")
for z in LIFT:
    POSES[f"module up {z}"] = pose(lift=z)
POSES["module up 60, wheel at 135"] = pose(theta=135, lift=60)
POSES["battery finger back"] = pose()
POSES["battery up 50"] = pose(battery=50)
POSES["battery up 100"] = pose(battery=100)
POSES["competition"] = pose()

NOT_COMP += [n for n in POSES if n != "competition"]
PLUGGED += [n for n in POSES if n not in BATTERY_OUT]
_cr = next(p for p in PARTS if p["name"] == "battery cradle")
_cr["poses"] = [n for n in POSES if n not in BATTERY_OUT]
for p in PARTS:      # the finger guards come off before a module does
    if p["name"].startswith("finger guard"):
        p["poses"] = [n for n in POSES if not n.startswith("module up")]
for p in PARTS:
    mark = p.pop("_poses", None)
    if mark == "nominal":
        p["poses"] = [n for n in POSES if not n.startswith("belts")]
    elif mark:
        p["poses"] = mark


# ---------------------------------------------------------------- cable list: route lengths, python3 model.py
def cables():
    """Lengths along the wiring ring (on the walls, over the arms), shortest way round. INSIDE: what runs within the
    module before it reaches the module's x face (from the module's model); SLACK assumed."""
    SLACK = 50.0
    ring = []
    for k in range(4):
        for p in ((106, 8), (W - 106, 8)):
            ring.append(pt(T(k), (*p, 0))[:2])
        ring.append(pt(T((k + 1) % 4), (105, 105, 0))[:2])
    seg = [math.dist(a, b) for a, b in zip(ring, ring[1:] + ring[:1])]
    total = sum(seg)

    def along(p):
        best = None
        s0 = 0.0
        for a, b, n in zip(ring, ring[1:] + ring[:1], seg):
            t = max(0, min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / n ** 2))
            d = math.dist(p, (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            best = min(best or (1e9, 0), (d, s0 + t * n))
            s0 += n
        return best[1], best[0]

    def run(a, b, extra):
        (sa, da), (sb, db) = along(a), along(b)
        d = abs(sa - sb)
        return min(d, total - d) + da + db + extra + SLACK

    def exit_(k):
        return pt(T(k), (99, 45, 0))[:2]

    def port(side, x, z, out=FACE + 25):
        """A hub's port, side frame: the point on the wall under the bundle, and the drop and reach to the plug."""
        return pt(T(side), (x, 5, 0))[:2], abs(122 - z) + (out - 5)

    rows = []
    for name, inside, hub_name, side, x, z, pname in (
            ("motor power", 160, "Control Hub", 1, M + 64, 67.5, "motor port"),
            ("motor encoder", 140, "Control Hub", 1, M + 64, 60, "encoder port"),
            ("servo lead", 90, "Servo Hub", 2, M + 10, 67.5, "servo port"),
            ("sensor (AS5600)", 80, "Control Hub", 1, M - 56, 67.5, "I2C bus")):
        for k in range(4):
            where, more = port(side, x, z, FACE + 25 if side == 1 else Y0 + 20)
            rows.append((f"{name}, {CORNERS[k]}", f"{hub_name} {pname} {k}", run(exit_(k), where, inside + more)))
    for k in range(4):      # the same run from the joiner at the module face: the part you buy
        r = rows[-4 + k]
        rows.append((f"sensor, joiner to hub, {CORNERS[k]}", r[1], r[2] - 80))
    sw = pt(LEFT, (110, 5, 0))[:2]
    a, m1 = port(1, M + 60, 75)
    rows.append(("switch lead (XT30)", "Control Hub XT30 in", run(sw, a, 45 + m1)))
    b, m2 = port(2, M - 50, 67.5, Y0 + 30)
    a, m1 = port(1, M + 60, 85)
    rows.append(("Servo Hub power (XT30)", "Control Hub XT30 out to Servo Hub", run(a, b, m1 + m2)))
    a, m1 = port(1, M - 56, 45)
    rows.append(("Servo Hub data", "Control Hub RS485 to Servo Hub", run(a, b, m1 + m2)))
    rows.append(("battery lead, 150 (sourced)", "battery to switch XT30, in the holder's bay", 120.0))
    return rows


if __name__ == "__main__":
    for r in cables():
        print(f"{r[0]:32s} {r[1]:44s} {r[2]:5.0f} mm")
