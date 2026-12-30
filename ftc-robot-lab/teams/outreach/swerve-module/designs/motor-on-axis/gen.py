#!/usr/bin/env python3
"""Write design.json and build.json (the build order) for motor-on-axis. Run from anywhere. Positions in plan come from place.py."""
import json, math
from pathlib import Path
OUT = Path(__file__).resolve().parent
A = 37.5                       # steering axis from both outer edges: the pod sweeps 37.36
SQ = 82.5                      # plan square
D, W = 60, 25                  # wheel
P = 24.0                       # side shaft from axis
CART = 76/21
RC, RP = 17.5, 7.5             # crown / pinion pitch radius (m1.25, 28 and 12 teeth)
ZS, SF = 62.5, 4.0             # spur gears: bottom and face width
ZB = 67.0                      # upper 608s, and the bottom of the cap
ZCAP = 76.5                    # cap top (2.5 ceiling over the 608s)
Z6 = 79.5                      # lower 6003 bottom: 3 of 30 degree cone under it
Z62 = Z6 + 11.0
ZD = Z62 + 10                  # upper 6003 top
ZGT = ZD + 8                   # neck gear top
FACE = ZGT + 0.5 + 6           # motor face
PZ = FACE - 6                  # top plate bottom
TIP = ZGT - 4.2                # servo spline tip (shaft down)
ZE = TIP + 14.3                # servo ear underside
ZCH = ZGT + 1.5                # AS5600 chip face
ZPCB = ZCH + 1.75
RN, RS, M = 16.5, 18.0, 1.5    # neck gear (22T) / servo pinion (24T) pitch radius
TH_SV, PHI, TH_SN, PSI = 45, 165, -36, 45   # servo spline angle, case length direction, sensor angle, motor hex turn
def at_angle(r, t): return (A + r*math.cos(math.radians(t)), A + r*math.sin(math.radians(t)))
vx, vy = at_angle(RN+RS, TH_SV); sx, sy = at_angle(2*RN, TH_SN)
U = (math.cos(math.radians(PHI)), math.sin(math.radians(PHI))); V = (-U[1], U[0])
def uv(u, v): return (vx + u*U[0] + v*V[0], vy + u*U[1] + v*V[1])

parts = []
def add(name, group, shape, at, steers=False, ok=None, **kw):
    p = {"name": name, "group": group, "shape": shape, "at": [round(v, 3) for v in at]}
    p.update({k: ([round(x, 3) for x in v] if isinstance(v, list) else round(v, 3) if isinstance(v, float) else v) for k, v in kw.items()})
    if steers: p["steers"] = True
    p["ok_with"] = dict(ok or {})
    parts.append(p); return p
def cyl(n, g, x, y, z0, z1, d, **kw): return add(n, g, "cyl", (x, y, (z0+z1)/2), d=d, len=z1-z0, axis="z", **kw)
def tube(n, g, x, y, z0, z1, d, hole, **kw): return add(n, g, "tube", (x, y, (z0+z1)/2), d=d, hole=hole, len=z1-z0, axis="z", **kw)
def box(n, g, x0, x1, y0, y1, z0, z1, **kw): return add(n, g, "box", ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), size=[x1-x0, y1-y0, z1-z0], **kw)
def ycyl(n, g, x, y0, y1, z, d, **kw): return add(n, g, "cyl", (x, (y0+y1)/2, z), d=d, len=y1-y0, axis="y", **kw)
def ytube(n, g, x, y0, y1, z, d, hole, **kw): return add(n, g, "tube", (x, (y0+y1)/2, z), d=d, hole=hole, len=y1-y0, axis="y", **kw)

def body(prefix, adds, cuts, **kw):
    """One printed piece as boxes: everything inside `adds` minus everything inside `cuts`."""
    edges = [sorted({round(v, 3) for b in adds + cuts for v in b[2*i:2*i+2]}) for i in range(3)]
    inside = lambda c, bs: any(all(b[2*i] < c[i] < b[2*i+1] for i in range(3)) for b in bs)
    xs, ys, zs = edges
    cells = []
    for k in range(len(zs)-1):
        for j in range(len(ys)-1):
            for i in range(len(xs)-1):
                c = ((xs[i]+xs[i+1])/2, (ys[j]+ys[j+1])/2, (zs[k]+zs[k+1])/2)
                if inside(c, adds) and not inside(c, cuts):
                    cells.append([xs[i], xs[i+1], ys[j], ys[j+1], zs[k], zs[k+1]])
    for axis in (0, 1, 2):     # join neighbours that share a whole face
        other = [v for v in range(6) if v//2 != axis]
        cells.sort(key=lambda b: ([b[v] for v in other], b[2*axis]))
        out = []
        for b in cells:
            a = out[-1] if out else None
            if a and all(a[v] == b[v] for v in other) and a[2*axis+1] == b[2*axis]: a[2*axis+1] = b[2*axis+1]
            else: out.append(b)
        cells = out
    for n, b in enumerate(cells):
        box(f"{prefix}:{n}", "printed", *b, **kw)

screws = {}   # name -> head seat, outward direction of the driver
def joint(name, at_head, d, length, why_insert=None, insert_from=None, csk=False, steers=False, ok=None, insert_ok=None):
    """M3 screw going along d (+x, -z...) from the underside of its head. ok: {part: reason}."""
    ax = d[1]; sg = 1 if d[0] == "+" else -1; i = "xyz".index(ax)
    def seg(n, a, b, dia, hole=None, okd=None):
        lo, hi = sorted((a, b)); at = list(at_head); at[i] = (lo+hi)/2
        kw = dict(d=dia, len=hi-lo, axis=ax)
        if hole: kw["hole"] = hole
        add(n, "fastener", "tube" if hole else "cyl", at, steers=steers, ok=okd, **kw)
    h = at_head[i]; ok = dict(ok or {})
    if insert_from is not None: ok[name+" insert"] = "screw threads into its heat-set insert"
    seg(name+" screw", h, h+sg*length, 3, okd=ok)
    if csk: seg(name+" head", h, h+sg*1.8, 5.8, okd={**ok, name+" screw": "head and shank are one screw"})
    else: seg(name+" head", h-sg*3, h, 5.5, okd={name+" screw": "head and shank are one screw"})
    if insert_from is not None:
        seg(name+" insert", insert_from, insert_from+sg*5.7, 4.6, hole=3,
            okd={**{k: "heat-set insert melted into this printed part" for k in (why_insert or [])}, **(insert_ok or {})})
    screws[name] = {"at": list(at_head), "dir": d, "head": [name+" screw", name+" head"]}

def cube(x, y, z, r, z0=None, z1=None):
    return [x-r, x+r, y-r, y+r, z if z0 is None else z0, z if z1 is None else z1]
def rbox(n, g, u0, u1, v0, v1, z0, z1, **kw):
    """A box turned with the servo case, given along (u) and across (v) it from the spline."""
    x, y = uv((u0+u1)/2, (v0+v1)/2)
    return add(n, g, "box", (x, y, (z0+z1)/2), size=[u1-u0, v1-v0, z1-z0], rot=[0, 0, PHI], **kw)

# ============ pod: turns with the wheel, wheel points along x
S = dict(steers=True)
ONE = "printed in one piece with the wheel"
add("wheel", "wheel", "cyl", (A, A, D/2), d=D, len=W, axis="y", ok={"crown gear": ONE, "wheel bearing -y": "bearing pressed into its seat in the wheel", "wheel bearing +y": "bearing pressed into its seat in the wheel"}, **S)
ytube("crown gear", "gear", A, A+12.5, A+17.75, D/2, 40, 22, ok={"crown pinion": "gear teeth in mesh", "wheel bearing +y": "bearing sits inside the crown's 22 bore"}, **S)
for tag, y0 in (("-y", -12.5), ("+y", 10.5)):
    ytube("wheel bearing "+tag, "bearing", A, A+y0, A+y0+7, D/2, 22, 8, **S)
for tag, a0, a1, f0, f1 in (("-y", -12.5, -5.5, -13, -12.5), ("+y", 10.5, 17.5, 17.5, 18)):
    ytube("axle bushing "+tag, "printed", A, A+a0, A+a1, D/2, 8, 5.9, ok={"wheel": "runs inside the wheel's hollow hub", "axle": "hex bore on the hex axle", "axle flange "+tag: ONE}, **S)
    ytube("axle flange "+tag, "printed", A, A+f0, A+f1, D/2, 11, 5.9, ok={"axle": "hex bore on the hex axle", "crown gear": "inside the crown's bore"}, **S)
add("axle", "shaft", "hex", (A, A+2.5, D/2), flats=5, len=39, axis="y", ok={"wheel": "passes through the wheel's hollow hub", "crown gear": "passes through the crown's bore"}, **S)

PINZ0, PINZ1 = D/2+RC-2.75, D/2+RC+2.75        # 44.75 to 50.25
BOLTS = [(-17, 72), (-17, 42), (28, 27), (28, 41)]   # (y, z) of the four screws that close the fork
RAILS = [(-12, -2), (20, 30)]                  # y spans of the cap's rails
for side, sg in (("-", -1), ("+", 1)):
    xr = lambda a, b: sorted((sg*a, sg*b))
    adds = [[*xr(0, 19), -20, 31, 61, ZCAP], [*xr(0, 10), 31, 36, 61, ZB],
            [*xr(0, 17), 13, 33, 51.75, 61], [*xr(0, 10), 33, 36, 51.75, 61],
            [*xr(9.25, 15.5), 22, 34, 22, 51.75], [*xr(0, 15.5), 18, 34, 22, 38], [*xr(0, 9.25), 19, 34, 38, 44.25],
            [*xr(0, 18), -20, -13, 22, 61]]
    cuts = [[-2.95, 2.95, -17, -13, 27.05, 32.95], [-2.95, 2.95, 18, 22, 27.05, 32.95],   # axle sockets
            [-9.25, 9.25, 14.5, 33.5, 44.25, 51.75], [-5.75, 5.75, 18.25, 29.75, 51.75, 54.75],  # pinion and its shoulder
            [-11, 11, 13, 35, 54.75, 61.75],                                             # lower side 608
            [-13.5, 13.5, 10.5, 37.5, 61.75, ZB], [-13.5, 13.5, -13.5, 13.5, 62, ZB],    # spur gears
            [-5.75, 5.75, -5.75, 5.75, 61, 62],
            [-13, 13, -13, 31, ZB, ZCAP], [-10, 10, 31, 36, ZB, ZCAP]]                   # the cap
    cuts += [[-16, 16, y0, y1, 69, 73] for y0, y1 in RAILS]
    for by, bz in BOLTS:
        if sg > 0:
            cuts += [[5, 30, by-3.1, by+3.1, bz-3.1, bz+3.1], [0, 5, by-1.7, by+1.7, bz-1.7, bz+1.7]]
        else:
            cuts += [[-5.7, 0, by-2.3, by+2.3, bz-2.3, bz+2.3]]
    shift = lambda bs: [[b[0]+A, b[1]+A, b[2]+A, b[3]+A, b[4], b[5]] for b in bs]
    body("fork"+side, shift(adds), shift(cuts), **S)
for n, (by, bz) in enumerate(BOLTS):
    joint(f"fork {n}", (A+5, A+by, bz), "-x", 10, ["fork-"], A, steers=True)
# the cap and neck: one print, held between the halves by its rails
shift = lambda bs: [[b[0]+A, b[1]+A, b[2]+A, b[3]+A, b[4], b[5]] for b in bs]
cap_add = [[-13, 13, -13, 31, ZB, ZCAP], [-10, 10, 31, 36, ZB, ZCAP]] + [[-16, 16, y0, y1, 69, 73] for y0, y1 in RAILS]
cap_cut = [[-11, 11, -11, 11, ZB, ZB+7], [-11, 11, 13, 35, ZB, ZB+7], [-3.4, 3.4, -3.4, 3.4, ZB, ZCAP]]
body("cap", shift(cap_add), shift(cap_cut), **S)
NECK = "one print with the cap"
# the neck's root flares from 17 to 23 (45 degrees, blended) inside a loose collar that carries the inner ring: no step at the bearing face
tube("neck root a", "printed", A, A, ZCAP, ZCAP+1.5, 23, 6.8, ok={"neck": NECK, "neck root b": NECK}, **S)
tube("neck root b", "printed", A, A, ZCAP+1.5, Z6, 20, 6.8, ok={"neck": NECK}, **S)
COL = "collar sits on the root flare"
tube("neck collar a", "printed", A, A, ZCAP, ZCAP+1.5, 29, 23, ok={"neck collar b": "one piece", "neck root a": COL}, **S)
tube("neck collar b", "printed", A, A, ZCAP+1.5, Z6, 24, 20, ok={"neck root b": COL, "bearing 6003 low": "carries the inner ring"}, **S)
tube("neck", "printed", A, A, ZCAP, ZGT, 17, 6.8, ok={"neck root a": NECK, "neck root b": NECK, "wedge screw": "the cone head presses into a flat with a chamfer on the neck: this is the clamp", "wedge head": "the cone head presses into a flat with a chamfer on the neck: this is the clamp"}, **S)

# drive inside the pod
cyl("crown pinion", "gear", A, A+P, PINZ0, PINZ1, 2*RP+2.5, ok={"crown gear": "gear teeth in mesh", "side shaft": "shaft in the pinion's blind hex bore", "crown pinion shoulder": ONE}, **S)
tube("crown pinion shoulder", "gear", A, A+P, PINZ1, 54.75, 11, 5.9, ok={"side shaft": "hex bore on the hex shaft", "crown pinion sleeve": ONE}, **S)
tube("crown pinion sleeve", "gear", A, A+P, 54.75, 61.75, 8, 5.9, ok={"side shaft": "hex bore on the hex shaft"}, **S)
add("side shaft", "shaft", "hex", (A, A+P, (45.5+74)/2), flats=5, len=28.5, **S,
    ok={"side spur": "shaft in the spur's hex bore", "side spur boss": "shaft in the spur's hex bore", "side spur sleeve": "shaft in the spur's hex bore"})
SP = "gear teeth in mesh"
for tag, y, st_ in (("side", A+P, S), ("axis", A, {})):
    tube(tag+" spur boss", "gear", A, y, 61.75, ZS, 11, 5.9, ok={tag+" spur": ONE, "side shaft": "hex bore on the hex shaft", "drive shaft": "hex bore on the hex shaft"}, **st_)
    cyl(tag+" spur", "gear", A, y, ZS, ZS+SF, 26, ok={"side spur": SP, "axis spur": SP, "drive shaft": "hex bore on the hex shaft", tag+" spur sleeve": ONE}, **st_)
    tube(tag+" spur sleeve", "gear", A, y, ZS+SF, ZB+7, 8, 5.9, ok={"drive shaft": "hex bore on the hex shaft", tag+" bearing top" if tag == "side" else "axis bearing": "sleeve pressed into the bearing bore"}, **st_)
tube("side bearing low", "bearing", A, A+P, 54.75, 61.75, 22, 8, **S)
tube("side bearing top", "bearing", A, A+P, ZB, ZB+7, 22, 8, **S)
tube("axis bearing", "bearing", A, A, ZB, ZB+7, 22, 8, **S)
add("drive shaft", "shaft", "hex", (A, A, (ZS+FACE+4)/2), flats=5, len=FACE+4-ZS,
    ok={"motor": "shaft in the motor's female hex socket", "motor boss": "shaft in the motor's female hex socket"})

# steering bearings, spacer, neck gear and its wedge screw
tube("bearing 6003 low", "bearing", A, A, Z6, Z6+10, 35, 17)
tube("bearing 6003 high", "bearing", A, A, Z62, ZD, 35, 17)
tube("inner spacer", "printed", A, A, Z6+10, Z62, 21, 17, **S)
tube("neck gear:hub", "gear", A, A, ZD, ZD+.5, 21, 17, ok={"neck gear": ONE}, **S)
tube("neck gear", "gear", A, A, ZD+.5, ZGT, 2*RN+2*M, 17, **S,
     ok={"sensor gear": SP, "servo pinion": SP, "wedge screw": "countersunk screw through the gear beside its bore", "wedge head": "countersunk screw head sunk into the gear"})
joint("wedge", (A-10.2, A, ZGT), "-z", 8, ["neck gear"], ZGT-1.8, csk=True, steers=True,
      insert_ok={"neck": "insert sits beside the neck's flat (r 7.5), which is not drawn on the round neck"},
      ok={"neck gear": "countersunk screw through the gear", "neck": "cone head bears on the neck's chamfered flat"})

# ============ deck (fixed): a floor with everything standing on it, so it prints without supports
ZF = Z6 + 6
tube("deck:ring", "printed", A, A, Z6, ZD, 43, 35.05, ok={"deck:lip": ONE})
tube("deck:lip", "printed", A, A, Z6+10, Z62, 36, 31)
tube("deck:sensor post", "printed", sx, sy, ZF, ZD-8.5, 27, 19, ok={"deck:sensor lip": ONE, "deck:ring": ONE})
tube("deck:sensor lip", "printed", sx, sy, ZD-8.5, ZD-7.5, 27, 19, ok={"deck:ring": ONE})
tube("deck:sensor seat", "printed", sx, sy, ZD-7.5, ZD-.5, 27, 22.05, ok={"deck:sensor lip": ONE, "deck:ring": ONE, "sensor bearing": "bearing in its seat"})
deck_add = [[0, SQ, 0, SQ, Z6, ZF], [SQ-7, SQ, 0, SQ, Z6, ZD], [0, SQ, SQ-7, SQ, Z6, ZD]]
deck_cut = [[A-19.5, A+19.5, A-19.5, A+19.5, 0, 200],
            [SQ-3, SQ+1, -1, SQ+1, 82, 85], [-1, SQ+1, SQ-3, SQ+1, 82, 85]]            # grooves for the frame's tongue
FRX, FRY = [30, 62], [20, 60]      # frame inserts along the two outer faces
deck_cut += [[SQ-5.7, SQ, v-2.3, v+2.3, 87.7, 92.3] for v in FRX] + [[v-2.3, v+2.3, SQ-5.7, SQ, 87.7, 92.3] for v in FRY]
body("deck", deck_add, deck_cut, ok={"deck:ring": ONE, "deck:sensor post": ONE, "deck:sensor lip": ONE, "deck:sensor seat": ONE})
for k, (w, v) in enumerate(zip(FRX, FRY)):
    add(f"frame insert x{k}", "fastener", "tube", (SQ-2.85, w, 90), d=4.6, hole=3, len=5.7, axis="x")
    add(f"frame insert y{k}", "fastener", "tube", (v, SQ-2.85, 90), d=4.6, hole=3, len=5.7, axis="y")
STAND = [(7.5, 7.5), (7.5, 75), (77, 42)]
for k, (x, y) in enumerate(STAND):
    cyl(f"deck:standoff {k}", "printed", x, y, ZF, PZ+1.5, 9, ok={**{f"deck:{i}": ONE for i in range(60)}})

# ============ sensor: its gear can only rise 0.5, to the top plate
cyl("sensor gear", "gear", sx, sy, ZD+.5, ZGT, 2*RN+2*M, ok={"magnet": "magnet pressed into the gear's pocket", "sensor stub": ONE, "neck gear": SP})
cyl("sensor stub", "gear", sx, sy, ZD-7.5, ZD+.5, 8, ok={"sensor bearing": "stub pressed into the bearing"})
tube("sensor bearing", "bearing", sx, sy, ZD-7.5, ZD-.5, 22, 8)
cyl("magnet", "magnet", sx, sy, ZGT-2.5, ZGT, 6)
box("as5600 chip", "sensor", sx-2.5, sx+2.5, sy-3, sy+3, ZCH, ZPCB, ok={"as5600 board": "chip soldered on its board"})
box("as5600 board", "sensor", sx-11.5, sx+11.5, sy-11.5, sy+11.5, ZPCB, ZPCB+1.6, ok={"sensor plug": "the lead is soldered to the board's pads"})
box("sensor plug", "plug", sx-5, sx+5, sy+11.5, sy+26.5, ZPCB-3, ZPCB+1.6)

# ============ top plate: motor, servo, sensor
top_add = [[2, SQ, 2, SQ, PZ, FACE], [sx+3.5, sx+9.5, sy-11.65, sy-5.7, FACE, ZPCB+8.5]]
top_cut = [cube(A, A, 0, 11.2, 0, 200),
           [sx-11.65, sx+11.65, -1, sy+11.65, 0, ZPCB+1.6], [sx-5.3, sx+5.3, sy+11.5, sy+27, 0, ZPCB+1.6],
           [A-1.6, A+1.6, 0, A-11, FACE-1.7-1.6, FACE-1.7+1.6]]                          # key to the motor's set screw
# the servo's window: its turned outline, in 2 mm strips
win = [uv(u, v) for u, v in ((-10.3, -10.3), (30.3, -10.3), (30.3, 10.3), (-10.3, 10.3))]
def chord(y):
    out = []
    for (x1, y1), (x2, y2) in zip(win, win[1:]+win[:1]):
        if min(y1, y2) <= y <= max(y1, y2) and y1 != y2: out.append(x1 + (x2-x1)*(y-y1)/(y2-y1))
    return out
ylo, yhi = min(p[1] for p in win), max(p[1] for p in win)
y = ylo
while y < yhi:
    y1 = min(y+2, yhi)
    xs = chord(y+1e-6) + chord(y1-1e-6) + [p[0] for p in win if y <= p[1] <= y1]
    top_cut.append([min(xs), max(xs), y, y1, 0, 200])
    y = y1
MOTOR_XY = [at_angle(16, t) for t in (75, 255, 315)]
for x, y in MOTOR_XY:
    top_cut += [cube(x, y, 0, 3.1, PZ, PZ+3), cube(x, y, 0, 1.7, PZ+3, FACE)]
for x, y in STAND:
    top_cut += [cube(x, y, 0, 1.7, PZ+1.5, FACE), cube(x, y, 0, 4.6, PZ, PZ+1.5)]
SERVO_XY = [uv(-14.7, v) for v in (-5, 5)]
for x, y in SERVO_XY:
    top_cut.append(cube(x, y, 0, 2.3, ZE-5.7, FACE))
BOARD_XY = [(sx+6.5, sy-8.7)]
for x, y in BOARD_XY:
    top_cut.append(cube(x, y, 0, 2.3, ZPCB+1.6, ZPCB+7.3))
body("top", top_add, top_cut)
for tag, a0, a1 in (("l", -11.65, -10.2), ("r", 10.2, 11.65)):
    box("top:lip "+tag, "printed", sx+a0, sx+a1, max(0, sy-11.65), sy+11.65, ZPCB-1, ZPCB, ok={"top": ONE})
rbox("top:servo boss a", "printed", -18.5, -10.5, -10, 10, FACE, ZE, ok={"top": ONE})
rbox("top:servo boss b", "printed", 30.5, 37, -8, 8, FACE, ZE, ok={"top": ONE})
for n, (x, y) in enumerate(BOARD_XY):
    joint(f"board {n}", (x, y, ZPCB), "+z", 6, [], ZPCB+1.6, ok={"as5600 board": "through the board's mounting hole"})
for n, (x, y) in enumerate(STAND):
    joint(f"top {n}", (x, y, FACE), "-z", 10, [f"deck:standoff {n}"], PZ+1.5, ok={f"deck:standoff {n}": "screw hole in the standoff under the insert"})
cyl("motor boss", "shaft", A, A, FACE-6, FACE, 22, ok={"motor": "the boss is part of the motor"})
parts[-1].update(shape="tube", hole=5.06)
add("motor", "motor", "hex", (A, A, FACE+50), flats=38, len=100, rot=[0, 0, PSI])
box("motor plug", "plug", A-7, A+7, A-6, A+6, FACE+100, FACE+115)
for n, (x, y) in enumerate(MOTOR_XY):
    joint(f"motor {n}", (x, y, PZ+3), "+z", 8, ok={"motor": "M3 into the motor's tapped face"})
cyl("servo spline", "shaft", vx, vy, TIP, TIP+4.2, 6, ok={"servo pinion": "spline passes up into the horn", "servo horn": "horn pressed on the spline", "servo boss": "part of the servo"})
cyl("servo boss", "shaft", vx, vy, TIP+4.2, TIP+5.7, 12, ok={"servo case": "part of the servo"})
rbox("servo case", "servo", -10, 30, -10, 10, TIP+5.7, TIP+43.7)
cyl("servo pinion", "gear", vx, vy, ZD+.5, ZGT, 2*RS+2*M, ok={"servo horn": "horn sits in a pocket in the pinion's top face", "neck gear": SP})
cyl("servo horn", "shaft", vx, vy, ZGT-2.5, ZGT, 20)
joint("horn", (vx, vy, ZD+.5), "+z", 8, csk=True, ok={"servo pinion": "countersunk into the pinion", "servo horn": "through the horn's centre hole", "servo spline": "screws into the output shaft's tapped hole", "servo boss": "screws into the output shaft's tapped hole"})
for tag, u0, u1 in (("a", -17, -10), ("b", 30, 37)):
    rbox("servo ear "+tag, "fastener", u0, u1, -10, 10, ZE, ZE+2.8, ok={"servo case": "ears are part of the servo"})
for n, v in enumerate((-5, 5)):
    x, y = uv(34.8, v)
    cyl(f"top:ear pin {n}", "printed", x, y, ZE, ZE+2.8, 4, ok={"top:servo boss b": ONE, "servo ear b": "printed pin up through the ear's screw slot, in place of a screw"})
for n, (x, y) in enumerate(SERVO_XY):
    joint(f"servo {n}", (x, y, ZE+2.8), "-z", 8, [], ZE, insert_ok={"top:servo boss a": "insert melted into the boss"}, ok={"servo ear a": "through the ear's slot", "top:servo boss a": "screw hole in the boss under the insert"})
x, y = uv(37.5, 0)
add("servo plug", "plug", "box", (x, y, TIP+38), size=[15, 10, 6], rot=[0, 0, PHI], ok={"servo case": "lead leaves the case"})

# ============ pieces and steps
def pr(w, q, g): return {"what": w, "kind": "printed", "qty": q, "grams": g}
def bt(w, part, q, kind="bought"): return {"what": w, "kind": kind, "part": part, "qty": q}
pieces = [pr("wheel with crown gear", 1, 45), pr("tyre tread (TPU)", 1, 12), pr("axle bushing -y", 1, 0.5), pr("axle bushing +y", 1, 0.6),
    pr("fork half -x (legs, gear housing)", 1, 25), pr("fork half +x", 1, 24), pr("cap with neck", 1, 14), pr("crown pinion with sleeve", 1, 2),
    pr("spur gear with boss and sleeve", 2, 3), pr("6003 inner spacer", 1, 0.5), pr("neck collar", 1, 1), pr("neck gear", 1, 7), pr("deck", 1, 70),
    pr("sensor gear with stub", 1, 8), pr("top plate", 1, 35), pr("servo pinion", 1, 11),
    bt("servo horn (in the servo bag)", "MG995-360", 1), bt("drive motor with one 4:1 cartridge", "REV-41-1600", 1), bt("steering servo", "MG995-360", 1),
    bt("angle sensor board", "AS5600-board-23x23", 1), bt("magnet", "magnet-6x2.5", 1), bt("608 bearing", "608-2RS", 6), bt("6003 bearing", "6003-2RS", 2),
    bt("drive shaft, cut 57", "REV-41-1349", 1), bt("axle, cut 39", "REV-41-1349", 1), bt("side shaft, cut 28.5", "REV-41-1349", 1),
    bt("sensor cable", "REV-cables", 1), bt("motor power cable", "REV-cables", 1), bt("encoder cable", "REV-cables", 1)]
count = {"M3x8-SHCS": 2+3+4, "M3x10-SHCS": 4+3, "M3x6-SHCS": 1, "M3x8-CSK": 1+1}   # servo, motor, frame; fork, top; board; horn, wedge
pieces += [bt(k, k, q, "fastener") for k, q in count.items()]
pieces.append(bt("M3 insert", "M3x5.7-insert", 4+1+1+3+2+4, "insert"))   # fork, wedge, board, standoffs, servo, frame

# build order: [what the step says, parts that move, direction they come FROM, travel, assembly they join]
build, steps = [], []
def st(text, moves=(), frm=None, dist=40, into=None, drive=None):
    steps.append(text)
    build.append({"step": text, "moves": list(moves), "from": frm, "dist": dist, "into": into, "screw": drive})
def inserts(names, where, frm, into):
    for n in names: st(f"set insert in {where}: {n}", [n+" insert"], frm, 10, into)
def screw(name, frm, into, text): st(f"{text}: {name}", [name+" screw", name+" head"], frm, 25, into, name)
for n in ("drive shaft", "axle", "side shaft"): st(f"cut {n} from the 135 hex and deburr")
st("cut a REV sensor cable and solder it to the AS5600 board")
st("pull the tread on the wheel")
st("press 608 into the wheel, -y side", ["wheel bearing -y"], "-y", 20, "wheel")
st("press 608 into the wheel, +y side (crown bore 22)", ["wheel bearing +y"], "+y", 20, "wheel")
st("push bushing into the -y 608", ["axle bushing -y", "axle flange -y"], "-y", 20, "wheel")
st("push bushing into the +y 608", ["axle bushing +y", "axle flange +y"], "+y", 20, "wheel")
st("push the axle through both bushings", ["axle"], "+y", 45, "wheel")
st("push the side shaft into the crown pinion's blind bore", ["side shaft"], "+z", 35, "side")
st("slide a 608 down onto the pinion shoulder", ["side bearing low"], "+z", 40, "side")
st("push a spur gear onto the side shaft", ["side spur", "side spur boss", "side spur sleeve"], "+z", 25, "side")
st("press a 608 up into the cap, over the side shaft's place", ["side bearing top"], "-z", 25, "cap")
st("press a 608 up into the cap, on the neck's axis", ["axis bearing"], "-z", 25, "cap")
st("lower the cap onto the side stack: spur sleeve into its 608", ["@cap"], "+z", 30, "side")
st("push the second spur gear up into the cap's middle 608", ["axis spur", "axis spur boss", "axis spur sleeve"], "-z", 25, "side")
st("set fork half -x on the bench, split face up")
inserts([f"fork {n}" for n in range(4)], "fork half -x", "+x", "fork")
st("lay wheel and axle into half -x", ["@wheel"], "+x", 45, "fork")
st("lay the cap with its gear stacks into half -x, rails in their slots, rolling the crown to mesh", ["@side"], "+x", 45, "fork")
st("close with half +x", ["fork+"], "+x", 45, "fork")
for n in range(4): screw(f"fork {n}", "+x", "fork", "drive M3x10")
inserts([f"top {n}" for n in range(3)], "a deck standoff", "+z", "deck")
for n in ("x0", "x1"): st(f"set insert in deck face {n}", [f"frame insert {n}"], "+x", 10, "deck")
for n in ("y0", "y1"): st(f"set insert in deck face {n}", [f"frame insert {n}"], "+y", 10, "deck")
st("press the lower 6003 into the deck from below", ["bearing 6003 low"], "-z", 25, "deck")
st("lay the inner spacer on it", ["inner spacer"], "+z", 25, "deck")
st("press the upper 6003 into the deck from above", ["bearing 6003 high"], "+z", 25, "deck")
st("drop a 608 into the sensor seat", ["sensor bearing"], "+z", 25, "deck")
st("press the magnet into the sensor gear (check it is diametric)", ["magnet"], "+z", 15, "sgear")
st("push the sensor gear stub into that 608", ["sensor gear", "sensor stub", "magnet"], "+z", 25, "deck")
st("slide the collar down the neck onto its root", ["neck collar a", "neck collar b"], "+z", 45, "fork")
st("slide deck and bearings down over the neck", ["@deck"], "+z", 45, "fork")
st("set insert in the neck gear", ["wedge insert"], "+z", 10, "ngear")
st("slide the neck gear onto the neck, flat to flat, meshing the sensor gear", ["neck gear", "neck gear:hub", "wedge insert"], "+z", 25, "fork")
screw("wedge", "+z", "fork", "push the pod up and drive M3x8 countersunk until its cone takes up the play")
inserts([f"servo {n}" for n in range(2)], "the servo boss", "+z", "top")
inserts(["board 0"], "the sensor boss", "-z", "top")
st("seat the motor boss in the top plate, set screw toward the key hole", ["motor", "motor boss"], "+z", 25, "top")
for n in range(3): screw(f"motor {n}", "-z", "top", "drive M3x8 from below")
st("lower the servo, shaft down, through its window, ear over the two pins", ["servo case", "servo boss", "servo spline", "servo ear a", "servo ear b"], "+z", 60, "top")
for n in range(2): screw(f"servo {n}", "+z", "top", "drive M3x8 through the ear")
st("push the servo's horn onto the spline", ["servo horn"], "-z", 20, "top")
st("push the pinion onto the horn", ["servo pinion"], "-z", 20, "top")
screw("horn", "-z", "top", "drive M3x8 countersunk")
st("slide the AS5600 board into its rails", ["as5600 board", "as5600 chip", "sensor plug"], "-y", 45, "top")
screw("board 0", "-z", "top", "drive M3x6 from below")
st("slide the drive shaft down the neck into the axis spur", ["drive shaft"], "+z", 70, "fork")
st("lower the top plate onto the standoffs: shaft into the motor, gears meshing", ["@top"], "+z", 45, "fork")
for n in range(3): screw(f"top {n}", "+z", "fork", "drive M3x10")
st("adjust: tighten the motor's shaft set screw through the key hole")
for n in ("motor power", "encoder", "sensor", "servo"): st(f"plug in the {n} lead")
for k in ("x0", "x1", "y0", "y1"): st(f"fit frame screw M3x8 from the frame side into insert {k}")
st("adjust: set the sensor zero in software")

c = {"layout": "motor-on-axis", "wheel": {"d": D, "width": W}, "axis": [A, A], "cartridges": [3.62],
 "drive": [{"what": "spur gears 24:24, m1", "ratio": 1, "side": "after"}, {"what": "pinion 12 on crown 28, m1.25", "ratio": round(RC/RP, 4), "side": "after"}],
 "steer": [{"what": "servo pinion 24 on neck gear 22, m1.5", "ratio": round(RS/RN, 4), "radius": RN, "play": 0.2}],
 "sensor": {"wheel_turns": 1, "centring": 0.25, "stages": [{"what": "neck gear 22 to sensor gear 22, m1.5", "ratio": 1, "radius": RN, "play": 0.2}]},
 "belts": [], "parts": parts, "pieces": pieces, "steps": steps}
json.dump(c, open(OUT/"design.json", "w"), indent=0)
json.dump({"build": build, "screws": screws}, open(OUT/"build.json", "w"), indent=0)
print("FACE", FACE, "top", FACE+115, "parts", len(parts), "steps", len(steps))
