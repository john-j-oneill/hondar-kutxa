#!/usr/bin/env python3
"""Writes design.json (solids, pieces, build order) for top-belt-crown. All sizes in mm.
    python3 gen.py [output folder]     then check_design.py, build.py, sketch.py, loads.py"""
import json, math, sys, collections
from pathlib import Path
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent

# ---- main sizes
D, W = 62.0, 25.0
A = 35.75                                   # steering axis from both outer edges
zA = D / 2
mc, Zp, Zc = 1.5, 12, 24                    # crown pair
rp, Rc = mc * Zp / 2, mc * Zc / 2
ys = W / 2 + 1.25 * mc + rp                 # side shaft off the axis
T1, T2 = 20, 18                             # central and side spur teeth
ms = 2 * ys / (T1 + T2)
zp = zA + Rc
mg, Tpod, Tsrv = 2.0, 17, 19                # steering gears
Rpod, Rsrv = mg * Tpod / 2, mg * Tsrv / 2
FACE = 8                                    # steering gear face
BT = 40; CB = (200 - 2 * BT) / 2
M = A + CB / math.sqrt(2)                   # motor centre
PHI, THETA = -11.0, 213.0                   # servo shaft direction from the axis; body direction from the shaft
SX, SY = A + (Rpod + Rsrv) * math.cos(math.radians(PHI)), A + (Rpod + Rsrv) * math.sin(math.radians(PHI))
SEN = (A, A + 2 * Rpod)
RIM = 0.10                                  # gap between the lid's two side pads and the middle deck
# levels
ZL, ZDU = 88.0, 88.8                        # lid plate top, middle deck underside
ZB = (90.0, 100.0)                          # steering 6003
ZDT = 101.5                                 # middle deck top
ZG = (102.0, 102.0 + FACE)                  # steering gears
ZSF = ZG[1] + 0.5                           # servo shaft face
ZBOARD = ZG[1] + 4.0

P = []
def add(name, group, shape, at, pr=None, st=False, **k):
    d = dict(name=name, group=group, shape=shape, at=[round(float(v), 3) for v in at], **k)
    if st: d["steers"] = True
    d["_print"] = pr
    assert name not in {p["name"] for p in P}, name
    P.append(d); return d
def cyl(n, g, x, y, z0, z1, d, pr=None, st=False, hole=None, **k):
    if hole: k["hole"] = round(hole, 3)
    return add(n, g, "tube" if hole else "cyl", (x, y, (z0 + z1) / 2), pr, st, d=round(d, 3), len=round(z1 - z0, 3), **k)
def cyly(n, g, z, y0, y1, d, pr=None, hole=None):       # pod part on the axle's direction, y from the axis
    k = {"hole": hole} if hole else {}
    return add(n, g, "tube" if hole else "cyl", (A, A + (y0 + y1) / 2, z), pr, True, d=d, len=round(y1 - y0, 3), axis="y", **k)
def box(n, g, x0, x1, y0, y1, z0, z1, pr=None, st=False, **k):
    return add(n, g, "box", ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), pr, st,
               size=[round(x1 - x0, 3), round(y1 - y0, 3), round(z1 - z0, 3)], **k)
def pbox(n, x0, x1, y0, y1, z0, z1, pr):                # pod box, x and y from the axis
    return box(n, "printed", A + x0, A + x1, A + y0, A + y1, z0, z1, pr, True)
def rbox(n, g, cx, cy, ang, lx, ly, z0, z1, pr=None):
    return add(n, g, "box", (cx, cy, (z0 + z1) / 2), pr, size=[lx, ly, round(z1 - z0, 3)], rot=[0, 0, ang])
def at(cx, cy, ang, a, b):                               # a along the angle, b to its left
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return cx + a * c - b * s, cy + a * s + b * c

# ---- wheel (crown and both bearing seats in one print)
cyly("wheel", "wheel", zA, -W / 2, W / 2, D, "wheel", hole=22); P[-1]["group"] = "wheel"
cyly("wheel mid lip", "printed", zA, -5.5, 9, 22, "wheel", hole=19)
cyly("wheel crown-side hub", "printed", zA, 12.5, 16, 25, "wheel", hole=22)
cyly("crown teeth", "gear", zA, W / 2, W / 2 + 2.25 * mc, 2 * (Rc + 3), "wheel", hole=2 * (Rc - 3))
cyly("wheel 608 -y", "bearing", zA, -12.5, -5.5, 22, hole=8)
cyly("wheel 608 +y", "bearing", zA, 9, 16, 22, hole=8)
cyly("axle sleeve", "printed", zA, -12.5, 16, 8, "sleeve", hole=5.8)
add("axle", "shaft", "hex", (A, A + 2.5, zA), st=True, flats=5, len=39, axis="y")
# ---- fork
pbox("fork -y cheek", -18, 18, -22, -13, 22, 63, "fork")
cyly("fork -y boss", "printed", zA, -13, -12.6, 11, "fork", hole=5.8)
pbox("fork +y cheek", -17.5, 17.5, 17, 24.5, 22, 45.8, "fork")
cyly("fork +y boss", "printed", zA, 16.1, 17, 11, "fork", hole=5.8)
pbox("fork pinion shelf", -11.5, 11.5, 24.5, 27, 43.3, 45.8, "fork")
for s, g in (("l", -1), ("r", 1)):
    pbox(f"fork leg {s}", *sorted((g * 11.5, g * 17.5)), 17, 31, 45.8, 63, "fork")
    pbox(f"fork leg low {s}", *sorted((g * 11.5, g * 17.5)), 24.5, 31, 43.3, 45.8, "fork")
    pbox(f"fork leg top {s}", *sorted((g * 11.5, g * 17.5)), 12.5, 31, 63, 71, "fork")
    pbox(f"fork boss {s}", *sorted((g * 12.5, g * 21)), -12, 12.5, 63, 71, "fork")
pbox("fork -y deck", -21, 21, -23, -12, 63, 71, "fork")
cyl("fork centre seat", "printed", A, A, 64, 71, 25, "fork", True, hole=22)
cyl("fork centre floor", "printed", A, A, 63, 64, 25, "fork", True)
cyl("fork side seat", "printed", A, A + ys, 64, 71, 24.4, "fork", True, hole=22)
cyl("fork side floor", "printed", A, A + ys, 63, 64, 24.4, "fork", True, hole=10.5)
cyl("central 608 lower", "bearing", A, A, 64, 71, 22, st=True, hole=8)
cyl("side 608 lower", "bearing", A, A + ys, 64, 71, 22, st=True, hole=8)
# ---- side shaft, pinion, spurs
add("side shaft", "shaft", "hex", (A, A + ys, 66.25), st=True, flats=5, len=40)
cyl("crown pinion", "gear", A, A + ys, zp - 3, zp + 3, 2 * rp + 2 * mc, "pinion", True, hole=5.8)
cyl("pinion hub", "gear", A, A + ys, zp + 3, 62.8, 10, "pinion", True, hole=5.8)
cyl("side spur lower journal", "gear", A, A + ys, 64, 71, 8, "side spur", True, hole=5.8)
cyl("side spur hub", "gear", A, A + ys, 71, 72, 10.5, "side spur", True, hole=5.8)
cyl("side spur", "gear", A, A + ys, 72, 79, ms * T2 + 2 * ms, "side spur", True, hole=5.8)
cyl("side spur boss", "gear", A, A + ys, 79, 80, 10.5, "side spur", True, hole=5.8)
cyl("side spur journal", "gear", A, A + ys, 80, 87, 8, "side spur", True, hole=5.8)
cyl("side 608 upper", "bearing", A, A + ys, 80, 87, 22, st=True, hole=8)
cyl("central journal", "gear", A, A, 64, 71, 8, "central spur", hole=5.8)
cyl("central spur hub", "gear", A, A, 71, 72, 10.5, "central spur", hole=5.8)
cyl("central spur", "gear", A, A, 72, 79, ms * T1 + 2 * ms, "central spur", hole=5.8)
# ---- lid: plate, four posts, two side pads that stop a sideways hit
cyl("lid side seat", "printed", A, A + ys, 80, 87, 24.4, "lid", True, hole=22)
cyl("lid side roof", "printed", A, A + ys, 87, ZL, 24.4, "lid", True)
cyl("lid centre", "printed", A, A, 80, ZB[0], 21, "lid", True, hole=7)
pbox("lid plate -y", -21, 21, -23, -10.5, 80, ZL, "lid")
PAD = 30.5
pbox("lid -y pad", -18.5, 18.5, -PAD, -23, 80, ZDU - RIM, "lid")
for s, g in (("l", -1), ("r", 1)):
    pbox(f"lid +y pad {s}", *sorted((g * 11.6, g * 18.5)), 26, PAD, 80, ZDU - RIM, "lid")
for s, g in (("l", -1), ("r", 1)):
    pbox(f"lid ear {s}", *sorted((g * 10.5, g * 21)), -10.5, 10.5, 80, ZL, "lid")
    pbox(f"lid plate +y {s}", *sorted((g * 11.5, g * 21)), 10.5, 26, 80, ZL, "lid")
    for t, h in (("-y", -1), ("+y", 1)):
        pbox(f"lid post {s}{t}", *sorted((g * 13.3, g * 20)), *sorted((h * 13, h * 23)), 69.5, 80, "lid")
# ---- neck with the pod gear
cyl("neck tube", "printed", A, A, 87, ZG[0], 17, "neck", True, hole=7)
cyl("neck collar", "printed", A, A, ZB[1], ZG[0], 21, "neck", True, hole=17)
cyl("pod gear", "gear", A, A, *ZG, 2 * Rpod + 2 * mg, "neck", True, hole=7)
cyl("steering 6003", "bearing", A, A, *ZB, 35, hole=17)
# ---- middle deck: 6003 captured by a lip each side (dropped in at a print pause)
MD = "middle deck"
cyl("deck bearing ring", "printed", A, A, *ZB, 42, MD, hole=35)
cyl("deck lip low", "printed", A, A, ZDU, ZB[0], 42, MD, hole=32)
cyl("deck lip top", "printed", A, A, ZB[1], ZDT, 42, MD, hole=32)
sx, sy = SEN
cyl("deck sensor floor", "printed", sx, sy, ZDU, 92.5, 27, MD)
cyl("deck sensor lip", "printed", sx, sy, 92.5, 93.5, 27, MD, hole=19)
cyl("deck sensor ring", "printed", sx, sy, 93.5, ZDT, 27, MD, hole=22)
h, H = A - 18.5, A + 18.5
for n, b in (("outer x", (0, h, 0, 96)), ("outer y", (h, 96, 0, h)), ("inner y", (55.5, 96, h, 55.5)), ("inner x", (H, 55.5, h, 96)),
             ("mid", (h, H, H, sy - 13.5)), ("far", (h, H, sy + 13.5, 96))):
    box("deck " + n, "printed", *b, ZDU, ZDT, MD)
for n, z0, z1, t in (("low", ZDU, 103, 4), ("groove web", 103, 107, 2), ("high", 107, 125, 4)):
    box(f"wall x {n}", "printed", 96, 96 + t, 0, 56, z0, z1, MD)
    box(f"wall y {n}", "printed", 0, 56, 96, 96 + t, z0, z1, MD)
box("deck edge x", "printed", 96, 100, 56, 57, ZDU, ZDT, MD)
for i, (a, b) in enumerate(((2, 20), (38, 56))): box(f"wall boss x{i}", "printed", 93, 96, a, b, 111, 125, MD)
for i, (a, b) in enumerate(((2, 20), (40, 56))): box(f"wall boss y{i}", "printed", a, b, 93, 96, 111, 125, MD)
# ---- sensor gear, magnet (board hangs from the top deck)
cyl("sensor journal", "gear", sx, sy, 93.5, 100.5, 8, "sensor gear")
cyl("sensor gear collar", "gear", sx, sy, 100.5, ZG[0], 11, "sensor gear")
cyl("sensor gear floor", "gear", sx, sy, ZG[0], ZG[1] - 2.5, 6, "sensor gear")
cyl("sensor gear", "gear", sx, sy, *ZG, 2 * Rpod + 2 * mg, "sensor gear", hole=6)
cyl("sensor 608", "bearing", sx, sy, 93.5, 100.5, 22, hole=8)
cyl("magnet", "magnet", sx, sy, ZG[1] - 2.5, ZG[1], 6)
cyl("AS5600 chip", "sensor", sx, sy, ZG[1] + 1.5, ZBOARD, 6)
box("AS5600 board", "sensor", sx - 11.5, sx + 11.5, sy - 11.5, sy + 11.5, ZBOARD, ZBOARD + 1.6)
box("sensor plug", "plug", sx - 26.5, sx - 11.5, sy - 5, sy + 5, ZBOARD + 1.6, ZBOARD + 6)
# ---- motor
add("motor", "motor", "hex", (M, M, 75), flats=38, len=100, rot=[0, 0, 15])
cyl("motor boss", "shaft", M, M, 125, 131, 22)
for s, o in (("power", -1), ("encoder", 1)):
    cx, cy = M + o * 13.5 / math.sqrt(2), M - o * 13.5 / math.sqrt(2)
    box(f"motor {s} plug", "plug", cx - 5, cx + 5, cy - 5, cy + 5, 10, 25)
add("motor stub shaft", "shaft", "hex", (M, M, 130.75), flats=5, len=19.5)
# ---- servo, shaft down, above the pod gear
L, WS, OFF = 40.7, 20.0, 10.0
C = at(SX, SY, THETA, L / 2 - OFF, 0)
def srv(n, g, a, b, z0, z1, la, wb, pr=None):
    x, y = at(*C, THETA, a, b); return rbox(n, g, x, y, THETA, la, wb, z0, z1, pr)
srv("servo", "servo", 0, 0, ZSF, ZSF + 43, L, WS)
for s, g in (("far", 1), ("near", -1)):
    srv(f"servo ear {s}", "shaft", g * (L / 2 + 3.4), 0, ZSF + 10, ZSF + 12.5, 6.8, WS)
srv("servo lead plug", "plug", L / 2 + 7.5, 0, ZSF + 34, ZSF + 40, 15, 8)
cyl("servo spline", "shaft", SX, SY, ZG[1] - 2.5, ZSF, 6)
cyl("servo horn", "shaft", SX, SY, ZG[1] - 2.5, ZG[1], 20)
cyl("servo gear", "gear", SX, SY, *ZG, 2 * Rsrv + 2 * mg, "servo gear")
# ---- top deck: motor, top bearing, servo, sensor board
TD = "top deck"
cyl("top bearing ring", "printed", A, A, 124, 132, 27, TD, hole=22)
cyl("top bearing lip", "printed", A, A, 123, 124, 27, TD, hole=19)
cyl("central 608 top", "bearing", A, A, 124, 131, 22, hole=8)
for n, b in (("corner", (0, A - 13, 0, A - 13)), ("west", (0, A - 13, A - 13, 96)), ("north", (A - 13, 56, 63, 96)),
             ("sensor tab", (A - 13, 36, 54, 63)), ("south link", (A - 13, 38, 0, 14)), ("near link", (84, 96, 29, 44)),
             ("east rim", (96, 100, 0, 56)), ("north rim", (0, 56, 96, 100))):
    box("top " + n, "printed", *b, 125, 132, TD)
box("motor mount", "printed", 56, 100, 56, 100, 125, 132, TD)
srv("top servo side strip", "printed", -11, -14, 125, 132, 34, 7, TD)
box("top strip to ring", "printed", 47, 53, 31, 40, 125, 132, TD)
for s, g in (("far", 1), ("near", -1)):
    srv(f"top servo land {s}", "printed", g * (L / 2 + 4.9), -3, 125, 132, 8.4, 23, TD)
    srv(f"top servo pad {s}", "printed", g * (L / 2 + 4.4), 0, ZSF + 12.5, 125, 7, WS - 2, TD)
for n, dx, dy in (("low", -9, -9), ("high", 9, 9)):
    box(f"board boss {n}", "printed", sx + dx - 3.5, sx + dx + 3.5, sy + dy - 3.5, sy + dy + 3.5, ZBOARD + 1.6, 125, TD)
box("sensor stop +x", "printed", sx + 12.5, sx + 16, sy - 3, sy + 3, ZG[1] + .4, 125, TD)
box("sensor stop +y", "printed", sx - 3, sx + 3, sy + 12.5, sy + 16, ZG[1] + .4, 125, TD)
box("top tongue x", "printed", 97, 99, 22, 36, 123, 125, TD)
box("top tongue y", "printed", 24, 38, 97, 99, 123, 125, TD)
# ---- pulleys, central shaft, belt, guard
add("central shaft", "shaft", "hex", (A, A, 102.25), flats=5, len=76.5)
for n, c, pr, z0 in (("central", (A, A), "shaft pulley", 131.2), ("motor", (M, M), "motor pulley", 132.2)):
    cyl(f"{n} pulley hub", "printed", *c, z0, 133, 11, pr, hole=5.8)
    cyl(f"{n} pulley", "gear", *c, 133, 141, 28, pr, hole=5.8)
    cyl(f"{n} pulley cap", "printed", *c, 141, 143, 20, pr)
cyl("central pulley journal", "printed", A, A, 124, 131.2, 8, "shaft pulley", hole=5.8)
for s, o in (("a", -1), ("b", 1)):
    x, y = (A + M) / 2 + o * 13.4 / math.sqrt(2), (A + M) / 2 - o * 13.4 / math.sqrt(2)
    rbox(f"belt run {s}", "belt", x, y, 45, CB, 1.3, 134, 140)
G = "guard"
mid = (24 + 84) / 2
rbox("guard plate", "printed", mid, mid, 45, (84 - 24) * math.sqrt(2), 28.4, 143.5, 146.5, G)
rbox("guard tail", "printed", 88, 88, 45, 17, 9, 143.5, 146.5, G)
GP = [(22, 22), (93.5, 93.5)]
for i, (x, y) in enumerate(GP):
    cyl(f"guard post {i}", "printed", x, y, 132, 146.5, 9, G)

byname = {p["name"]: p for p in P}
def ok(a, b, why): byname[a].setdefault("ok_with", {})[b] = why
def of(pr): return [p["name"] for p in P if p["_print"] == pr]
for p in P:
    for q in P:
        if p is not q and p["_print"] and p["_print"] == q["_print"]: ok(p["name"], q["name"], "one printed part")
def J(a, b, why):
    for i in a:
        for j in b: ok(i, j, why)
J(["crown teeth"], ["crown pinion"], "gear mesh")
J(["central spur"], ["side spur"], "gear mesh")
J(["pod gear"], ["servo gear", "sensor gear"], "gear mesh")
J(["axle"], of("fork"), "axle in the hex holes of the fork cheeks")
J(["axle sleeve"], ["wheel 608 -y", "wheel 608 +y"], "sleeve in the bearing bores")
J(["side shaft"], of("pinion") + of("side spur"), "hex shaft in hex bore")
J(["central shaft"], of("central spur") + of("shaft pulley"), "hex shaft in hex bore")
J(["motor stub shaft"], of("motor pulley"), "hex shaft in hex bore")
J(["motor stub shaft"], ["motor boss", "motor", "motor mount"], "stub in the motor's socket, through the mount's hole")
J(["motor boss"], ["motor mount", "motor"], "boss in the mount's hole")
J(["neck tube"], ["lid centre"], "neck's flats 3 deep in the lid")
J(["neck tube", "lid centre", "neck collar"], ["steering 6003"], "neck in the bore, inner ring clamped")
J(["central journal", "central shaft"], ["fork centre floor"], "rests on the floor")
J(["central journal", "central spur hub"], ["central 608 lower"], "journal in bore, hub on the inner ring")
J(["side spur lower journal"], ["side 608 lower"], "journal in bore")
J(["side spur journal"], ["side 608 upper"], "journal in bore")
J(["central pulley journal"], ["central 608 top"], "journal in bore")
J(["sensor journal"], ["sensor 608"], "journal in bore")
J([n for n in of("lid") if n.startswith("lid post")], ["fork boss l", "fork boss r", "fork -y deck", "fork leg top l", "fork leg top r"], "post foot 1.5 deep in a pocket")
J(["servo gear"], ["servo horn", "servo spline"], "horn let into the gear")
J(["servo spline"], ["servo", "servo horn"], "servo's own parts")
J(["servo"], ["servo ear far", "servo ear near"], "servo's own ears")
J(["belt run a", "belt run b"], of("shaft pulley") + of("motor pulley"), "belt on pulley")
J(["magnet"], of("sensor gear"), "magnet glued in its pocket")
J(["top tongue x"], ["wall x high"], "tongue in its slot"); J(["top tongue y"], ["wall y high"], "tongue in its slot")

# ---- screws and inserts
SCREWS, INSERTS = {}, {}
AX = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}
def insert(label, where, axis, sgn, through, st=False):
    """where = the face the insert goes in from; sgn = the way it goes in"""
    n = f"insert {label}"
    c = [w + u * sgn * 2.85 for w, u in zip(where, AX[axis])]
    d = add(n, "fastener", "tube", c, st=st, d=4.6, len=5.7, hole=3, **({} if axis == "z" else {"axis": axis}))
    byname[n] = d; INSERTS[n] = dict(axis=[u * sgn for u in AX[axis]])
    for t in through: ok(n, t, "heat-set insert")
    return n
def screw(label, kind, length, seat, axis, sgn, through, into=None, st=False):
    """seat = point under the head; sgn = the way the tip points along the axis"""
    u = [v * sgn for v in AX[axis]]
    k = {} if axis == "z" else {"axis": axis}
    a, b = f"screw {label}", f"head {label}"
    for n, c, d, l in ((a, [s + v * length / 2 for s, v in zip(seat, u)], 3, length), (b, [s - v * 1.5 for s, v in zip(seat, u)], 5.5, 3)):
        byname[n] = add(n, "fastener", "cyl", c, st=st, d=d, len=l, **k)
    ok(a, b, "one screw")
    for t in through:
        ok(a, t, "screw passes through or threads in"); ok(b, t, "head in its counterbore")
    SCREWS[a] = dict(kind=kind, head=b, axis=u, through=through, seat=list(seat))
    if into:
        ins = insert(label, into, axis, sgn, through + [a], st)
        SCREWS[a]["insert"] = ins
fork, lid, neck = of("fork"), of("lid"), of("neck")
for i, ang in enumerate((90, 210, 330)):
    x, y = A + 6.1 * math.cos(math.radians(ang)), A + 6.1 * math.sin(math.radians(ang))
    screw(f"neck {i+1}", "M3x20-SHCS", 20, (x, y, ZG[1] - 4), "z", -1, neck + lid, (x, y, ZB[0]), True)
for i, (g, h_) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
    x, y = A + g * 16.5, A + h_ * 18
    screw(f"lid {i+1}", "M3x18-SHCS", 18, (x, y, 84), "z", -1, lid + fork, (x, y, 69.5), True)
screw("axle set", "M3x8-SHCS", 8, (A + 10.5, A + 19.5, zA), "x", -1, fork + ["axle"], (A + 9, A + 19.5, zA), True)
# motor: two screws in line with the belt, into the motor's own thread
for i, deg in enumerate((45, 225)):
    x, y = M + 16 * math.cos(math.radians(deg)), M + 16 * math.sin(math.radians(deg))
    screw(f"motor {i+1}", "M3x8-SHCS", 8, (x, y, 128), "z", -1, ["motor mount", "motor", "motor boss"])
for i, (x, y) in enumerate(((96.5, 14), (96.5, 44), (14, 96.5), (46, 96.5))):
    screw(f"top deck {i+1}", "M3x8-SHCS", 8, (x, y, 129), "z", -1, of(TD) + of(MD), (x, y, 125))
for i, (s, g, b) in enumerate((("far", 1, -5), ("near", -1, 5))):
    x, y = at(*C, THETA, g * (L / 2 + 3.4), b)
    screw(f"servo {i+1}", "M3x8-SHCS", 8, (x, y, ZSF + 10), "z", 1, of(TD) + [f"servo ear {s}"], (x, y, ZSF + 12.5))
for i, (dx, dy) in enumerate(((-9, -9), (9, 9))):
    screw(f"board {i+1}", "M3x6-SHCS", 6, (sx + dx, sy + dy, ZBOARD), "z", 1, of(TD) + ["AS5600 board"], (sx + dx, sy + dy, ZBOARD + 1.6))
for i, (x, y) in enumerate(GP):
    screw(f"guard {i+1}", "M3x20-SHCS", 20, (x, y, 146.5), "z", -1, of(G) + of(TD), (x, y, 132))
FRAME = [(6, 93), (50, 93), (6, 119), (50, 119)]
i = 0
for face in "xy":
    for along, z in FRAME:
        i += 1
        along_ = along if face == "x" else (along if along < 20 else 52)
        where = (100, along_, z) if face == "x" else (along_, 100, z)
        insert(f"frame {i}", where, face, -1, of(MD))          # the screw lives in the frame

# ---- build order: each entry is (step, {sub, add, from, screws, inserts})
B = []
def step(text, sub=None, add_=(), path=None, screws=(), note=None):
    B.append(dict(step=text, sub=sub, add=list(add_), path=path, screws=list(screws)))
for t in ("cut hex bar 1 to 76.5 (central shaft)", "cut 40 from hex bar 2 (side shaft)", "cut 39 from hex bar 2 (axle)",
          "cut 19.5 from the motor kit's hex shaft (motor stub)", "solder the cut REV cable to the AS5600 board",
          "glue the magnet into the sensor gear (check by compass)", "stretch the TPU tread onto the wheel"):
    step(t)
def inserts_in(sub, names):
    for n in names: step(f"set {n} (threadlocker when its screw goes in)", sub, [n], [-v * 12 for v in INSERTS[n]["axis"]])
def drive(sub, *labels):
    for l in labels:
        s = SCREWS["screw " + l]
        step(f"drive {s['kind']}: {l}", sub, ["screw " + l, s["head"]], [-v * 30 for v in s["axis"]], ["screw " + l])
def put(sub, text, names, path): step(text, sub, names, path)
# wheel and fork
put("wheel", "printed wheel on the bench", of("wheel"), None)
put("wheel", "press the -y 608 into the wheel", ["wheel 608 -y"], (0, -20, 0))
put("wheel", "press the +y 608 into the wheel", ["wheel 608 +y"], (0, 20, 0))
put("wheel", "push the sleeve through both 608s", ["axle sleeve"], (0, 40, 0))
put("pod", "printed fork on the bench", of("fork"), None)
inserts_in("pod", [f"insert lid {i}" for i in (1, 2, 3, 4)] + ["insert axle set"])
put("pod", "press the centre 608 into the fork", ["central 608 lower"], (0, 0, 20))
put("pod", "press the side 608 into the fork", ["side 608 lower"], (0, 0, 20))
step("lift the wheel into the fork from below", "pod", ["+wheel"], (0, 0, -70))
put("pod", "push the axle in from the crown side", ["axle"], (0, 50, 0))
drive("pod", "axle set")
put("pod", "slide the pinion in along the shelf, into the crown teeth", of("pinion"), (0, 30, 0))
put("pod", "set the side spur, lower journal into its 608", of("side spur"), (0, 0, 30))
put("pod", "drop the side shaft through spur and pinion", ["side shaft"], (0, 0, 50))
put("pod", "set the central spur, journal into its 608", of("central spur"), (0, 0, 30))
put("lid", "printed lid on the bench", of("lid"), None)
put("lid", "press the upper side 608 into the lid", ["side 608 upper"], (0, 0, -15))
inserts_in("lid", [f"insert neck {i}" for i in (1, 2, 3)])
step("lower the lid onto the fork", "pod", ["+lid"], (0, 0, 40))
drive("pod", "lid 1", "lid 2", "lid 3", "lid 4")
# middle deck
step("print the middle deck and pause it at 11.2 mm", "deck", of(MD), None)
step("drop the 6003 into the paused print and resume", "deck", ["steering 6003"], None)
inserts_in("deck", [f"insert top deck {i}" for i in (1, 2, 3, 4)] + [f"insert frame {i}" for i in range(1, 9)])
put("deck", "press the sensor 608 into the middle deck", ["sensor 608"], (0, 0, 20))
put("deck", "drop the sensor gear into the 608", of("sensor gear") + ["magnet"], (0, 0, 30))
step("bring the pod up under the deck, neck recess under the 6003", "deck", ["+pod"], (0, 0, -40))
put("deck", "put the neck down through the 6003 into the lid, meshing the sensor gear", of("neck"), (0, 0, 40))
drive("deck", "neck 1", "neck 2", "neck 3")
# top deck on the bench
put("top", "printed top deck on the bench", of(TD), None)
inserts_in("top", [f"insert servo {i}" for i in (1, 2)] + [f"insert board {i}" for i in (1, 2)] + [f"insert guard {i}" for i in (1, 2)])
put("top", "hang the AS5600 board under the top deck", ["AS5600 chip", "AS5600 board"], (0, 0, -20))
drive("top", "board 1", "board 2")
put("top", "press the top 608 into the top deck", ["central 608 top"], (0, 0, 20))
put("top", "push the servo up through the top deck's opening until its ears meet the pads",
    ["servo", "servo ear far", "servo ear near", "servo spline"], (0, 0, -55))
drive("top", "servo 1", "servo 2")
put("horn", "horn on the bench", ["servo horn"], None)
put("horn", "lay the servo gear over the horn", of("servo gear"), (0, 0, -10))
step("screw the horn to the gear: servo's screw 1", "horn")
step("screw the horn to the gear: servo's screw 2", "horn")
step("push horn and gear up onto the spline", "top", ["+horn"], (0, 0, -25))
step("drive the servo's centre screw from below", "top")
step("push the motor stub into the motor", "motorsub", ["motor", "motor boss", "motor stub shaft"], None)
step("tighten the motor's own set screw on the stub", "motorsub")
step("hang the motor under the top deck", "top", ["+motorsub"], (0, 0, -120))
drive("top", "motor 1", "motor 2")
# join
step("stand the central shaft down through the neck into the central spur", "deck", ["central shaft"], (0, 0, 80))
step("lower the top deck onto the walls, servo gear meshing the pod gear", "deck", ["+top"], (0, 0, 50))
drive("deck", "top deck 1", "top deck 2", "top deck 3", "top deck 4")
step("loop the belt over both pulleys and push them on together: shaft pulley", "deck", of("shaft pulley"), (0, 0, 40))
step("push on the motor pulley", "deck", of("motor pulley"), (0, 0, 40))
step("seat the 200 belt on both pulleys", "deck", ["belt run a", "belt run b"], None)
step("adjust: push the motor outward in its slots to tension the belt, tighten both motor screws", "deck")
put("deck", "set the guard over the belt", of("guard"), (0, 0, 30))
drive("deck", "guard 1", "guard 2")
for n, m in (("motor power cable", "motor power plug"), ("encoder cable", "motor encoder plug"), ("servo lead", "servo lead plug"), ("sensor cable", "sensor plug")):
    put("deck", f"plug in the {n}", [m], None)
step("adjust: turn the pod by hand; file a lid pad if it drags, tape it if it has more than a paper's gap", "deck")
for i in range(1, 9): step(f"drive frame screw {i}: M3x10 from the frame into the module", "deck")
step("adjust: with the wheel straight, store the sensor's zero in code", "deck")

# ---- pieces
def vol(p):
    if p["shape"] == "box": return math.prod(p["size"])
    if p["shape"] == "hex": return 0.866 * p["flats"] ** 2 * p["len"]
    return math.pi / 4 * (p["d"] ** 2 - p.get("hole", 0) ** 2) * p["len"]
pieces = []
for pr in ["wheel", "sleeve", "fork", "lid", "neck", "pinion", "side spur", "central spur", MD, TD, "sensor gear", "servo gear", "shaft pulley", "motor pulley", "guard"]:
    v = sum(vol(p) for p in P if p["_print"] == pr)
    pieces.append(dict(what=pr + " (PETG)", kind="printed", qty=1, grams=max(1, round(v / 1000 * 1.27 * (0.75 if v < 30000 else 0.5)))))
pieces.append(dict(what="tread (TPU)", kind="printed", qty=1, grams=round(math.pi * D * 2.5 * W / 1000 * 1.2)))
def bought(what, part, qty, kind="bought"): pieces.append(dict(what=what, kind=kind, part=part, qty=qty))
bought("drive motor with one 5:1 cartridge", "REV-41-1600", 1)
bought("steering servo with its horn and screws", "MG995-360", 1)
bought("angle sensor board", "AS5600-board-23x23", 1)
bought("magnet 6 x 2.5 diametric", "magnet-6x2.5", 1)
bought("608 bearing", "608-2RS", 7); bought("6003 bearing", "6003-2RS", 1); bought("GT2 200 belt", "GT2-200-6", 1)
for n in ("central shaft 76.5", "side shaft 40", "axle 39"): bought(f"cut shaft: {n} (from two 90 bars)", "REV-41-1348", 1)
bought("cut shaft: motor stub 19.5 (motor kit's shaft)", "REV-41-1600", 1)
for n in ("sensor cable (cut REV cable, soldered)", "motor power cable", "encoder cable"): bought(n, "REV-cables", 1)
kinds = collections.Counter(s["kind"] for s in SCREWS.values()); kinds["M3x10-SHCS"] += 8
for k, n in sorted(kinds.items()): bought(k, k, n, "fastener")
bought("M3 heat-set insert", "M3x5.7-insert", len(INSERTS), "insert")

for p in P: p.pop("_print")
design = dict(layout="top-belt-crown", wheel=dict(d=D, width=W), axis=[A, A], cartridges=[5.23],
    drive=[dict(what="200 GT2 belt 40:40", ratio=1, side="before"),
           dict(what=f"spur gears {T1}:{T2} module {ms:.3f}", ratio=T2 / T1, side="after"),
           dict(what=f"crown {Zc} and pinion {Zp} module {mc}", ratio=Zc / Zp, side="after")],
    steer=[dict(what=f"servo gear {Tsrv}T to pod gear {Tpod}T module {mg}", ratio=Tsrv / Tpod, radius=Rpod, play=0.2)],
    sensor=dict(wheel_turns=1, centring=0.25, stages=[dict(what="pod gear to sensor gear 1:1", ratio=1, radius=Rpod, play=0.2)]),
    belts=[dict(length=200, teeth=[BT, BT], centre=CB)], parts=P, pieces=pieces, steps=[b["step"] for b in B], build=B)
(OUT / "design.json").write_text(json.dumps(design, indent=1) + "\n")
print(f"servo at {SX:.2f},{SY:.2f}; screws {len(SCREWS)}+8, inserts {len(INSERTS)}, steps {len(B)}")
