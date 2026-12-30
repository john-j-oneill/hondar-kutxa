#!/usr/bin/env python3
"""Write design.json and sketch.svg for upright-motor-bevel.

Positions below are from the steering axis, x toward the motor, y toward the servo, z from the floor.
On output the axis goes to (30, 30): 30 from both outer edges of the plate. The wheel points along x.
"""
import json, math, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
A = 30.0                     # steering axis from both outer edges
R, TW = 29.0, 25.2           # wheel radius, width over the two treads
MX = 52.0                    # motor and its pulley from the axis (belt 160, 28:28)
SY = 44.5                    # servo spline from the axis
parts, piece_of = [], {}

def add(name, group, shape, at, steers=False, piece=None, **kw):
    p = {"name": name, "group": group, "shape": shape, "at": [round(at[0] + A, 3), round(at[1] + A, 3), round(at[2], 3)]}
    p.update({k: ([round(v, 3) for v in x] if isinstance(x, list) else round(x, 3) if isinstance(x, float) else x) for k, x in kw.items()})
    if steers: p["steers"] = True
    p["ok_with"] = {}
    parts.append(p)
    piece_of[name] = piece or name
    return p

def box(n, g, x0, x1, y0, y1, z0, z1, **kw):
    return add(n, g, "box", ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), size=[x1-x0, y1-y0, z1-z0], **kw)
def cyl(n, g, x, y, z0, z1, d, hole=None, **kw):
    if hole: kw["hole"] = hole
    return add(n, g, "tube" if hole else "cyl", (x, y, (z0+z1)/2), d=d, len=z1-z0, axis="z", **kw)
def ycyl(n, g, y0, y1, z, d, hole=None, x=0, **kw):
    if hole: kw["hole"] = hole
    return add(n, g, "tube" if hole else "cyl", (x, (y0+y1)/2, z), d=d, len=y1-y0, axis="y", **kw)
def xcyl(n, g, x0, x1, y, z, d, hole=None, **kw):
    if hole: kw["hole"] = hole
    return add(n, g, "tube" if hole else "cyl", ((x0+x1)/2, y, z), d=d, len=x1-x0, axis="x", **kw)

def body(piece, adds, cuts, **kw):
    """One printed part as boxes: everything inside `adds` minus everything inside `cuts`."""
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
    for axis in (0, 1, 2):
        other = [v for v in range(6) if v//2 != axis]
        cells.sort(key=lambda b: ([b[v] for v in other], b[2*axis]))
        out = []
        for b in cells:
            a = out[-1] if out else None
            if a and all(a[v] == b[v] for v in other) and a[2*axis+1] == b[2*axis]: a[2*axis+1] = b[2*axis+1]
            else: out.append(b[:])
        cells = out
    for n, b in enumerate(cells):
        box(f"{piece} {n}", "printed", *b, piece=piece, **kw)

def sq(x, y, side, z0, z1, side_y=None):
    sy = side if side_y is None else side_y
    return [x-side/2, x+side/2, y-sy/2, y+sy/2, z0, z1]

S = dict(steers=True)

# ---------------- wheel (two halves, treads printed on) and axle
add("wheel", "wheel", "tube", (0, 0, R), d=2*R, hole=44, len=TW, axis="y", **S)
# -y half: side, axle tube, bevel gear, collar, journal
ycyl("half-y side", "printed", -14, -11, R, 44, 3.4, piece="wheel half -y", **S)
ycyl("half-y axle tube", "printed", -14, 9.73, R, 14, 3.4, piece="wheel half -y", **S)
ycyl("bevel gear back", "gear", -11.2, -7.5, R, 34.7, 14, piece="wheel half -y", **S)
ycyl("bevel gear teeth", "gear", -7.5, -4.82, R, 28.4, 14, piece="wheel half -y", **S)
ycyl("half-y collar", "printed", -18, -14, R, 11, 3.4, piece="wheel half -y", **S)
ycyl("half-y journal", "printed", -19.7, -18, R, 8, 3.4, piece="wheel half -y", **S)
# +y half
ycyl("half+y side", "printed", 10.83, 14, R, 44, 3.4, piece="wheel half +y", **S)
ycyl("half+y axle stub", "printed", 9.93, 14, R, 14, 3.4, piece="wheel half +y", **S)
ycyl("half+y collar", "printed", 14, 18, R, 11, 3.4, piece="wheel half +y", **S)
ycyl("half+y journal", "printed", 18, 19.7, R, 8, 3.4, piece="wheel half +y", **S)
# axle caps, bolt, insert
ycyl("cap-y barrel a", "printed", -25, -21.1, R, 7.9, 4.2, piece="axle cap -y", **S)
ycyl("cap-y barrel b", "printed", -21.1, -20, R, 7.9, 3.4, piece="axle cap -y", **S)
ycyl("cap-y flange", "printed", -26.8, -25, R, 11, 4.2, piece="axle cap -y", **S)
ycyl("cap+y barrel a", "printed", 20, 23.8, R, 7.9, 3.4, piece="axle cap +y", **S)
ycyl("cap+y barrel b", "printed", 23.8, 25, R, 7.9, 6, piece="axle cap +y", **S)
ycyl("cap+y flange", "printed", 25, 26.8, R, 11, 6, piece="axle cap +y", **S)
ycyl("axle bolt", "fastener", -26.2, 23.8, R, 3, piece="axle screw", **S)
ycyl("axle bolt head", "fastener", 23.8, 26.8, R, 5.5, piece="axle screw", **S)
ycyl("axle insert", "fastener", -26.8, -21.1, R, 4.6, 3, **S)

# ---------------- arms and fork top
for s, t in ((-1, "-y"), (1, "+y")):
    ys = lambda a, b: sorted((s*a, s*b))
    ay = s*20.25
    body("arm " + t,
         [[-13.5, 13.5, *ys(15.5, 25), R-13.5, 60], [-10.5, 10.5, *ys(15.5, 25), 59.5, 62]],
         [[-11.075, 11.075, *ys(18, 26), R-11.075, R+11.075], [-6, 6, *ys(14, 18), R-6, R+6]]
         + [sq(x, ay, 4.2, 55, 63) for x in (-6, 6)], **S)
    ycyl("axle bearing "+t, "bearing", *ys(18, 25), R, 22, 8, **S)
    for x, u in ((-6, "a"), (6, "b")):
        cyl(f"arm insert {t} {u}", "fastener", x, ay, 56.3, 62, 4.6, 3, **S)
        cyl(f"arm screw {t} {u}", "fastener", x, ay, 58.8, 66.8, 3, piece=f"arm screw {t} {u}", **S)
        cyl(f"arm screw head {t} {u}", "fastener", x, ay, 66.8, 69.8, 5.5, piece=f"arm screw {t} {u}", **S)
body("fork top",
     [[-13.5, 13.5, -25, 25, 60, 70]],
     [[-10.65, 10.65, -26, -15.35, 59, 62], [-10.65, 10.65, 15.35, 26, 59, 62],
      sq(0, 0, 22.15, 59, 67), sq(0, 0, 7.5, 66, 71)]
     + [sq(x, y, 3.4, 61, 71) for x in (-6, 6) for y in (-20.25, 20.25)]
     + [sq(x, y, 5.8, 66.8, 71) for x in (-6, 6) for y in (-20.25, 20.25)], **S)
F = dict(piece="fork top", **S)
cyl("fork ring", "printed", 0, 0, 70, 71, 21, 7.5, **F)
cyl("swivel tube", "printed", 0, 0, 70, 115.25, 17, 7.5, **F)
cyl("steer pulley hub", "printed", 0, 0, 81.3, 87.2, 20.4, 17, **F)
cyl("steer pulley flange", "printed", 0, 0, 87.2, 88.7, 26, 17, **F)
cyl("steer pulley teeth", "gear", 0, 0, 88.7, 94.7, 22.4, 17, **F)
cyl("steer pulley top", "printed", 0, 0, 94.7, 96.8, 26, 17, **F)
cyl("steer pulley collar", "printed", 0, 0, 96.8, 104.95, 20.4, 17, **F)
cyl("fork bearing", "bearing", 0, 0, 60, 67, 22, 8, **S)

# ---------------- drive: pinion part, shaft, pulleys, belt, motor
P = dict(piece="bevel pinion")
cyl("pinion teeth", "gear", 0, 0, 38.63, 44, 15.3, 5.9, **P)
cyl("pinion back", "gear", 0, 0, 44, 46, 12.3, 5.9, **P)
cyl("pinion spacer wide", "printed", 0, 0, 46, 48.75, 11, 5.9, **P)
cyl("pinion spacer thin", "printed", 0, 0, 48.75, 59.4, 8.36, 5.9, **P)
cyl("pinion lip", "printed", 0, 0, 59.4, 60, 10, 5.9, **P)
cyl("pinion sleeve", "printed", 0, 0, 60, 67, 8, 5.9, **P)
add("drive shaft", "shaft", "hex", (0, 0, (38.63+144.84)/2), flats=5, len=144.84-38.63, axis="z")
add("motor stub", "shaft", "hex", (MX, 0, (121.25+144.84)/2), flats=5, len=144.84-121.25, axis="z")
def drive_pulley(name, x, low):
    k = dict(piece=name)
    if low:
        cyl(name+" sleeve", "printed", x, 0, 117.25, 124.25, 8, 5.9, **k)
        cyl(name+" ring", "printed", x, 0, 124.25, 124.4, 11, 5.9, **k)
        cyl(name+" cone", "printed", x, 0, 124.4, 127.25, 14, 5.9, **k)
    cyl(name+" flange", "printed", x, 0, 127.25, 128.75, 20.9, 5.9, **k)
    cyl(name+" teeth", "gear", x, 0, 128.75, 135.75, 17.3, 5.9, **k)
    cyl(name+" slope", "printed", x, 0, 135.75, 137.84, 18, 5.9, **k)
    cyl(name+" clamp", "printed", x, 0, 137.84, 144.84, 20.9, 5.9, **k)
    n = name.replace("pulley", "clamp")
    ycyl(n+" screw", "fastener", -6.4, 3.6, 141.34, 3, x=x-5.83, piece=n+" screw")
    ycyl(n+" head", "fastener", 3.6, 6.6, 141.34, 5.5, x=x-5.83, piece=n+" screw")
    ycyl(n+" insert", "fastener", -8.68, -2.98, 141.34, 4.6, 3, x=x-5.83)
drive_pulley("shaft pulley", 0, True)
drive_pulley("motor pulley", MX, False)
cyl("drive bearing", "bearing", 0, 0, 117.25, 124.25, 22, 8)
for t, y0, y1 in (("-y", -9.45, -8.7), ("+y", 8.7, 9.45)):
    box("drive belt run "+t, "belt", 0, MX, y0, y1, 128.75, 134.75, piece="drive belt")
cyl("drive belt wrap a", "belt", 0, 0, 128.75, 134.75, 18.9, 17.4, piece="drive belt")
cyl("drive belt wrap b", "belt", MX, 0, 128.75, 134.75, 18.9, 17.4, piece="drive belt")
add("motor", "motor", "hex", (MX, 0, (13+121.25)/2), flats=38, len=108.25, axis="z", rot=[0, 0, 30])
cyl("motor output disc", "shaft", MX, 0, 121.25, 127.25, 22, 5.9)
box("motor power plug", "plug", MX-5, MX+5, -10, -3, -2, 13)
box("encoder plug", "plug", MX-5, MX+5, 3, 9, -2, 13)
MOTOR_SCREWS = [(MX + 16*math.cos(math.radians(60*i)), 16*math.sin(math.radians(60*i))) for i in range(6)]
for i, (x, y) in enumerate(MOTOR_SCREWS):
    cyl(f"motor screw {i}", "fastener", x, y, 118.25, 124.25, 3, piece=f"motor screw {i}")
    cyl(f"motor screw head {i}", "fastener", x, y, 124.25, 127.25, 5.5, piece=f"motor screw {i}")

# ---------------- lower plate, posts, lower and upper steering bearings
L = dict(piece="lower plate")
cyl("lower plate disc", "printed", 0, 0, 71, 81, 43.15, 35.15, **L)
cyl("lower plate lip", "printed", 0, 0, 81, 83, 43.15, 28, **L)
POSTS = [(30*math.cos(math.radians(a)), 30*math.sin(math.radians(a))) for a in (35, 138, 225, 315)]
for i, (a, (x, y)) in enumerate(zip((35, 138, 225, 315), POSTS)):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    add(f"spoke {i}", "printed", "box", (23.4*c, 23.4*s, 77), size=[3.8, 10, 12], rot=[0, 0, a], **L)
    cyl(f"post {i}", "printed", x, y, 71, 105.25, 10, **L)
    cyl(f"post top {i}", "printed", x, y, 105.25, 112.25, 10, 4.2, **L)
    cyl(f"post insert {i}", "fastener", x, y, 106.55, 112.25, 4.6, 3)
    cyl(f"post screw {i}", "fastener", x, y, 108.25, 124.25, 3, piece=f"post screw {i}")
    cyl(f"post screw head {i}", "fastener", x, y, 124.25, 127.25, 5.5, piece=f"post screw {i}")
cyl("lower steering bearing", "bearing", 0, 0, 71, 81, 35, 17)
cyl("upper steering bearing", "bearing", 0, 0, 105.25, 115.25, 35, 17)

# ---------------- top plate with its pillars, frame blocks and tails
cyl("upper bearing boss", "printed", 0, 0, 105.25, 112.25, 43.15, 35.15, piece="top plate")
PIL = [[60, 70, -30, -23, 71, 112.25], [60, 70, 43, 50, 71, 112.25], [-30, -23, 60, 70, 71, 112.25], [43, 50, 60, 70, 71, 112.25]]
BLOCKS = [[70, 76, -30, -14, 79.25, 124.25], [70, 76, 34, 50, 79.25, 124.25],
          [-30, -14, 70, 76, 79.25, 124.25], [34, 50, 70, 76, 79.25, 124.25]]
TAILS = [[76, 80, -24.75, -17.25, 79.25, 119.25], [76, 80, 37.25, 44.75, 79.25, 119.25],
         [-24.75, -17.25, 76, 80, 79.25, 119.25], [37.25, 44.75, 76, 80, 79.25, 119.25]]
cuts = [[50, 72, 50, 72, 70, 130],                                   # inner corner cut away
        sq(0, 0, 35.15, 112, 115.25), sq(0, 0, 12, 115, 117.5), sq(0, 0, 22.15, 117.25, 125),
        [MX-20.1, MX+20.1, -22.3, 22.3, 112, 121.25],                # gearbox pocket
        sq(MX, 0, 24.6, 121, 125, 23)]                               # output disc, with its slide
cuts += [sq(x, y, 5.0, 112, 125, 3.4) for x, y in MOTOR_SCREWS]
cuts += [sq(x, y, 3.4, 112, 125) for x, y in POSTS]
cuts += [sq(x, 63.64, 6.4, 112, 125, 3.4) for x in (35.9, -15.6)]    # servo bracket slots
cuts += [sq(x, 63.64, 3.4, 112, 114.05, 11) for x in (28.9, -8.6)]   # key grooves
cuts += [sq(46.1, 55, 1.8, 112, 125, 3.5), sq(55, 46.1, 3.5, 112, 125, 1.8)]   # zip-tie slots
for x, y in ((73, -21), (73, 41)):
    cuts.append([73, 81, y-2.1, y+2.1, 100.25-2.1, 100.25+2.1])
for x in (-21, 41):
    cuts.append([x-2.1, x+2.1, 73, 81, 100.25-2.1, 100.25+2.1])
body("top plate", [[-30, 70, -30, 70, 112.25, 124.25]] + PIL + BLOCKS + TAILS, cuts)
for i, y in enumerate((-21, 41)):
    xcyl(f"frame insert x{i}", "fastener", 74.3, 80, y, 100.25, 4.6, 3)
for i, x in enumerate((-21, 41)):
    ycyl(f"frame insert y{i}", "fastener", 74.3, 80, 100.25, 4.6, 3, x=x)

# ---------------- servo, horn, pulley, bracket, bearing cap, sensor
box("servo case", "servo", -10.2, 30.5, 34.65, 54.35, 38.6, 77.6)
TABS = [(x, y) for x in (-14.6, 34.9) for y in (39.5, 49.5)]
body_tab = [(-17.1, -10.2), (30.5, 37.4)]
for t, (x0, x1) in zip("ab", body_tab):
    box("servo tab "+t, "fastener", x0, x1, 34.65, 54.35, 67.3, 69.8, piece="servo")
box("servo lead plug", "plug", 30.5, 45.5, 41, 48, 40, 44)
cyl("servo spline", "shaft", 0, SY, 77.6, 86.4, 5.9, piece="servo")
cyl("servo horn", "shaft", 0, SY, 84, 86.4, 20.7, 5.9)
cyl("horn centre screw", "fastener", 0, SY, 86.4, 88.4, 6)
for i, ang in enumerate((135, 225, 315, 45)):
    x, y = 7.25*math.cos(math.radians(ang)), SY + 7.25*math.sin(math.radians(ang))
    cyl(f"horn screw {i}", "fastener", x, y, 83, 94.5, 2, piece=f"horn screw {i}")
    cyl(f"horn screw head {i}", "fastener", x, y, 94.5, 96.0, 5, piece=f"horn screw {i}")
V = dict(piece="servo pulley")
cyl("servo pulley pocket", "printed", 0, SY, 84, 86.4, 26, 21.1, **V)
cyl("servo pulley base", "printed", 0, SY, 86.4, 88.7, 26, 6.4, **V)
cyl("servo pulley teeth low", "gear", 0, SY, 88.7, 89.4, 22.4, 6.4, **V)
cyl("servo pulley teeth", "gear", 0, SY, 89.4, 94.7, 22.4, **V)
cyl("servo pulley top", "printed", 0, SY, 94.7, 96.2, 25.7, **V)
cyl("servo pulley boss", "printed", 0, SY, 96.2, 102.4, 7.9, **V)
cyl("servo pulley magnet pocket", "printed", 0, SY, 102.4, 104.6, 7.9, 4.2, **V)
cyl("servo pulley magnet skin", "printed", 0, SY, 104.6, 105.2, 7.9, **V)
cyl("magnet", "magnet", 0, SY, 102.5, 104.5, 4)
cyl("servo pulley bearing", "bearing", 0, SY, 96.7, 103.7, 22, 8)
for t, x0, x1 in (("-x", -12, -11.25), ("+x", 11.25, 12)):
    box("steering belt run "+t, "belt", x0, x1, 0, SY, 88.7, 94.7, piece="steering belt")
cyl("steering belt wrap a", "belt", 0, 0, 88.7, 94.7, 24, 22.45, piece="steering belt")
cyl("steering belt wrap b", "belt", 0, SY, 88.7, 94.7, 24, 22.45, piece="steering belt")

body("servo bracket",
     [[-20.6, 40.9, 34.35, 67.64, 63.3, 67.3], [-20.6, 40.9, 59.64, 67.64, 63.3, 112.25],
      [13.5, 21.5, 51.64, 60.14, 87.7, 96.7], [-21.5, -13.5, 51.64, 60.14, 87.7, 96.7],
      [27.4, 30.4, 60.14, 67.64, 112.25, 113.75], [-10.1, -7.1, 60.14, 67.64, 112.25, 113.75]],
     [[-10.5, 30.8, 34, 54.65, 62, 69]] + [sq(x, y, 3.4, 62, 69) for x, y in TABS]
     + [sq(x, 55.64, 4.2, 89.7, 97) for x in (-17.5, 17.5)]
     + [sq(x, 63.64, 4.2, 105.25, 113) for x in (35.9, -15.6)])
body("bearing cap", [[-21, 21, 31.93, 59.44, 96.7, 105.2]],
     [sq(0, SY, 22.15, 96, 103.7), sq(0, SY, 12, 103, 106)] + [sq(x, 55.64, 3.4, 96, 106) for x in (-17.5, 17.5)])
for i, (x, y) in enumerate([(x, SY+y) for x in (-8, 8) for y in (-8, 8)]):
    cyl(f"board pad {i}", "printed", x, y, 105.2, 107.7, 6, piece="bearing cap")
    cyl(f"board pin {i}", "printed", x, y, 107.7, 109.1, 3.2, piece="bearing cap")
for i, x in enumerate((-17.5, 17.5)):
    cyl(f"cap post {i}", "printed", x, 55.64, 105.2, 109.3, 7, 3.4, piece="bearing cap")
    cyl(f"cap insert {i}", "fastener", x, 55.64, 91.0, 96.7, 4.6, 3)
    cyl(f"cap screw {i}", "fastener", x, 55.64, 91.8, 110.0, 3, piece=f"cap screw {i}")
    cyl(f"cap screw head {i}", "fastener", x, 55.64, 110.0, 111.8, 5.8, piece=f"cap screw {i}")
body("sensor clamp plate", [[-21, 21, 31.93, 59.44, 109.3, 111.8]],
     [sq(x, 55.64, 3.4, 109, 112) for x in (-17.5, 17.5)] + [sq(x, 55.64, 6.0, 110.0, 112) for x in (-17.5, 17.5)])
box("sensor board", "sensor", -11.5, 11.5, SY-11.75, SY+11.75, 107.7, 109.3, piece="sensor")
box("sensor chip", "sensor", -2.5, 2.5, SY-2, SY+2, 106.2, 107.7, piece="sensor")
box("sensor plug", "plug", 11.5, 26.5, SY-5, SY+5, 105.3, 107.7)

# bracket and tab fasteners
for i, x in enumerate((35.9, -15.6)):
    cyl(f"bracket insert {i}", "fastener", x, 63.64, 106.55, 112.25, 4.6, 3)
    cyl(f"bracket screw {i}", "fastener", x, 63.64, 108.25, 124.25, 3, piece=f"bracket screw {i}")
    cyl(f"bracket screw head {i}", "fastener", x, 63.64, 124.25, 127.25, 5.5, piece=f"bracket screw {i}")
for i, (x, y) in enumerate(TABS):
    cyl(f"tab screw {i}", "fastener", x, y, 57.8, 69.8, 3, piece=f"tab screw {i}")
    cyl(f"tab screw head {i}", "fastener", x, y, 69.8, 72.8, 5.5, piece=f"tab screw {i}")
    add(f"tab nut {i}", "fastener", "hex", (x, y, 61.3), flats=5.5, len=4, axis="z")

# ---------------- real joints
def names(prefix):
    got = [p for p in parts if p["name"] == prefix or piece_of[p["name"]] == prefix]
    if not got: sys.exit("no part " + prefix)
    return got
def ok(a, b, why):
    for p in names(a):
        for q in names(b):
            if p is not q: p["ok_with"][q["name"]] = why
for piece in set(piece_of.values()):
    if len(names(piece)) > 1: ok(piece, piece, "one and the same part")

gap = "the two treads are 9.2 apart and this passes through the gap (8.4 across); the one wheel solid fills the gap"
for n in ("bevel pinion", "drive shaft"): ok("wheel", n, gap)
ok("wheel half -y", "bevel pinion", "bevel teeth in mesh")
ok("axle screw", "axle insert", "screw threads into its heat-set insert")
ok("axle insert", "axle cap -y", "heat-set insert melted into the cap")
for t in ("-y", "+y"):
    for u in "ab":
        ok(f"arm screw {t} {u}", f"arm insert {t} {u}", "screw threads into its heat-set insert")
        ok(f"arm insert {t} {u}", "arm "+t, "heat-set insert melted into the arm's tongue")
for n in ("shaft", "motor"):
    ok(n+" clamp screw", n+" pulley", "clamp screw passes through the hub")
    ok(n+" clamp insert", n+" pulley", "heat-set insert melted into the hub")
    ok(n+" clamp screw", n+" clamp insert", "screw threads into its heat-set insert")
    ok("drive belt", n+" pulley", "belt teeth in the pulley's grooves")
ok("steering belt", "servo pulley", "belt teeth in the pulley's grooves")
ok("steering belt", "fork top", "belt teeth in the pulley's grooves")
for i in range(6):
    ok(f"motor screw {i}", "motor", "screws into the gearbox's tapped face")
for i in range(4):
    ok(f"post screw {i}", f"post insert {i}", "screw threads into its heat-set insert")
    ok(f"post insert {i}", "lower plate", "heat-set insert melted into the post")
    ok(f"horn screw {i}", "servo pulley", "self-tapper passes through its hole and sunk head seat in the pulley")
    ok(f"horn screw {i}", "servo horn", "self-tapper through the horn's hole")
    ok(f"tab screw {i}", "servo", "bolt through the tab's hole")
    ok(f"tab screw {i}", f"tab nut {i}", "bolt through its nylock")
ok("horn centre screw", "servo", "screw into the spline")
for i in range(2):
    ok(f"cap screw {i}", f"cap insert {i}", "screw threads into its heat-set insert")
    ok(f"cap insert {i}", "servo bracket", "heat-set insert melted into the shelf")
    ok(f"bracket screw {i}", f"bracket insert {i}", "screw threads into its heat-set insert")
    ok(f"bracket insert {i}", "servo bracket", "heat-set insert melted into the back wall")
    ok(f"frame insert x{i}", "top plate", "heat-set insert melted into the dovetail tail")
    ok(f"frame insert y{i}", "top plate", "heat-set insert melted into the dovetail tail")
ok("sensor", "bearing cap", "the cap's four pins locate the board's holes")
ok("sensor plug", "sensor", "the lead leaves the board here")

# ---------------- pieces
pieces = []
def piece(what, kind, qty, grams=None, part=None):
    d = {"what": what, "kind": kind, "qty": qty}
    if grams is not None: d["grams"] = grams
    if part: d["part"] = part
    pieces.append(d)
for what, qty, g in (("fork top with swivel tube and steering pulley", 1, 40), ("fork arm", 2, 14),
                     ("wheel half with its TPU tread printed on (-y one has the bevel gear)", 2, 35), ("axle cap", 2, 1),
                     ("bevel pinion with spacer and sleeve", 1, 4), ("lower plate with posts", 1, 30),
                     ("top plate with pillars and frame dovetails", 1, 85), ("servo bracket", 1, 30), ("servo bearing cap", 1, 10),
                     ("sensor clamp plate", 1, 4), ("servo pulley", 1, 6), ("drive pulley on the shaft", 1, 5), ("drive pulley on the motor", 1, 5)):
    piece(what, "printed", qty, g)
for what, qty, part in (("608 bearing", 5, "608-2RS"), ("6003 bearing", 2, "6003-2RS"),
                        ("drive motor with one 5:1 cartridge", 1, "REV-41-1600"), ("steering servo", 1, "MG995-360"),
                        ("round servo horn (in the servo bag)", 1, "MG995-360"), ("angle sensor board", 1, "AS5600-board-23x23"),
                        ("magnet 4 x 2", 1, "magnet-4x2"), ("GT2 belt 160", 2, "GT2-160-6"), ("drive shaft, cut 106", 1, "REV-41-1349"),
                        ("motor stub, cut 24 from the kit's shaft", 1, "REV-41-1600"), ("sensor cable", 1, "REV-cables"),
                        ("motor power cable", 1, "REV-cables"), ("encoder cable", 1, "REV-cables")):
    piece(what, "bought", qty, part=part)
for part, qty in (("M3x6-SHCS", 6), ("M3x8-SHCS", 4), ("M3x10-SHCS", 6), ("M3x12-SHCS", 4), ("M3x16-SHCS", 6), ("M3x50-SHCS", 1),
                  ("M3x20-CSK", 2), ("M3-nylock", 4)):
    piece(part, "fastener", qty, part=part)
piece("servo horn centre screw (in the servo bag)", "fastener", 1, part="MG995-360")
piece("servo horn self-tapper (in the servo bag)", "fastener", 4, part="MG995-360")
piece("M3 insert", "insert", 19, part="M3x5.7-insert")

# ---------------- steps
steps = ["cut the drive shaft to 106 from a 135 hex and deburr", "cut the 24 motor stub from the kit's hex shaft and deburr",
         "solder a cut REV cable to the sensor board"]
steps += ["print pause in the fork top for the lower bearing", "drop a 6003 over the swivel tube and resume: the steering pulley prints above it",
          "print pause in the servo pulley for the magnet", "press the magnet into its pocket (check it is diametric) and resume"]
steps += [f"set insert in fork arm {t}, {u}" for t in ("-y", "+y") for u in "ab"]
steps += [f"set insert in post {i}" for i in range(4)]
steps += [f"set insert in the bracket's back wall, {i}" for i in range(2)] + [f"set insert in the bracket's cap shelf, {i}" for i in range(2)]
steps += ["set insert in the shaft pulley's clamp", "set insert in the motor pulley's clamp"]
steps += [f"set insert in frame dovetail {i}" for i in range(4)]
steps += ["set insert in axle cap -y, flush",
          "press a 608 into the fork top from below", "push the pinion's sleeve up into that 608",
          "put wheel half -y's journal through arm -y", "press a 608 into arm -y over the journal",
          "put wheel half +y's journal through arm +y", "press a 608 into arm +y over the journal",
          "slide arm -y and its half into the fork top, gear into mesh", "drive M3x8: arm -y a", "drive M3x8: arm -y b",
          "slide arm +y and its half in, dog tabs into notches", "drive M3x8: arm +y a", "drive M3x8: arm +y b",
          "push axle cap -y into its 608", "push axle cap +y into its 608",
          "drive the M3x50 axle bolt with threadlocker into cap -y's insert, snug",
          "lower the lower plate over the fork onto the 6003", "loop the steering belt over the fork's pulley",
          "put the gearbox up into the top plate's pocket"]
steps += [f"drive M3x6 into the gearbox, finger tight, {i}" for i in range(6)]
steps += ["press the upper 6003 into the top plate's boss from below", "press a 608 into the top of the top plate",
          "put the round horn on the servo", "drive the horn's centre screw", "put the servo pulley over the horn"]
steps += [f"drive horn self-tapper {i}" for i in range(4)]
steps += ["put the servo into the bracket"]
steps += [s for i in range(4) for s in (f"drive M3x12 through servo tab {i}", f"fit a nylock under the mount, {i}")]
steps += ["press a 608 up into the bearing cap", "lower the cap over the pulley's boss onto the shelves",
          "lay the sensor board chip down on the cap's pins", "lay the clamp plate on the board",
          "drive M3x20 countersunk into the cap shelf, a", "drive M3x20 countersunk into the cap shelf, b",
          "hang the bracket under the top plate, keys in grooves",
          "drive M3x16 through the slot into the bracket, a, finger tight", "drive M3x16 through the slot into the bracket, b, finger tight",
          "lower the top plate onto the posts: tube into the upper 6003, belt onto the servo pulley"]
steps += [f"drive M3x16 into post {i}" for i in range(4)]
steps += ["loop the drive belt over both drive pulleys", "set the shaft pulley's sleeve into the top 608",
          "set the motor pulley on the gearbox output", "push the motor stub down through the motor pulley into the output socket",
          "slide the drive shaft down through pulley and tube into the pinion, flush with the clamp",
          "drive M3x10 in the shaft pulley's clamp", "drive M3x10 in the motor pulley's clamp",
          "adjust: slide the servo bracket out until the steering belt is snug and tighten its two screws",
          "adjust: slide the motor out until the drive belt is snug and tighten its six screws",
          "plug in the motor power lead", "plug in the encoder lead", "plug in the sensor lead", "plug in the servo lead"]
steps += [f"fit frame screw M3x10 from the frame side into dovetail insert {i}" for i in range(4)]
steps += ["adjust: set the sensor zero in software"]

stage = {"what": "GT2 160 belt, 36T to 36T", "ratio": 1, "radius": 11.46, "play": 0.2}
design = {"layout": "upright-motor-bevel", "wheel": {"d": 2*R, "width": TW}, "axis": [A, A], "cartridges": [5.23],
          "drive": [{"what": "GT2 160 belt, 28T to 28T", "ratio": 1, "side": "before"},
                    {"what": "bevel pinion 12 on gear 24, m1.25", "ratio": 2, "side": "after"}],
          "steer": [stage], "sensor": {"wheel_turns": 1, "centring": 0.25, "stages": [dict(stage)]},
          "belts": [{"length": 160, "teeth": [28, 28], "centre": MX}, {"length": 160, "teeth": [36, 36], "centre": SY}],
          "parts": parts, "pieces": pieces, "steps": steps}
(OUT / "design.json").write_text(json.dumps(design, indent=1) + "\n")

# ================ sketch: two side cuts through the steering axis and a top view, one scale
sys.path.insert(0, str(OUT.parents[4] / "games" / "swerve-module"))
from check_design import solid
from build123d import Box, Location

COL = {"motor": "#8a8f99", "servo": "#4a6fb0", "sensor": "#2e8b57", "magnet": "#c0392b", "wheel": "#333333", "bearing": "#b9c3cc",
       "shaft": "#d9a520", "gear": "#e07b39", "belt": "#111111", "printed": "#9ecbdc", "plug": "#b05fb0", "fastener": "#666666"}
K = 3.0
H0, H1 = -5, 150          # heights drawn

def cut(axis):
    """Faces of every part on the plane through the steering axis: axis 1 cuts at y=A (x across), 0 at x=A (y across)."""
    slab = Location((A, A, 70)) * (Box(400, 0.02, 400) if axis == 1 else Box(0.02, 400, 400))
    out = []
    for p in parts:
        r = solid(p) & slab
        if not r: continue
        for so in r.solids():
            fs = [f for f in so.faces() if abs(tuple(f.normal_at())[axis]) > 0.99]
            if not fs: continue
            f = min(fs, key=lambda f: tuple(f.center())[axis])
            d = ""
            for w in [f.outer_wire()] + list(f.inner_wires()):
                pts, edges = [], list(w.order_edges())
                for e in edges:
                    n = 2 if str(e.geom_type).endswith("LINE") else 24
                    for i in range(n):
                        v = tuple(e.position_at(i / (n - 1)))
                        pts.append((v[1 - axis], v[2]))
                d += "M" + " L".join(f"{u*K:.1f},{(H1-z)*K:.1f}" for u, z in pts) + "Z "
            out.append(f'<path d="{d}" fill="{COL[p["group"]]}" fill-rule="evenodd" stroke="#222" stroke-width="0.6"/>')
    return out

def top():
    out = []
    for p in sorted(parts, key=lambda p: solid(p).bounding_box().max.Z):
        x, y, z = p["at"]
        edge = 'stroke="none"' if p["group"] == "printed" and p["shape"] == "box" else 'stroke="#222" stroke-width="0.6"'
        fill = f'fill="{COL[p["group"]]}" fill-opacity="0.55" {edge}'
        Y = lambda v: (115 - v) * K
        if p["shape"] in ("cyl", "tube") and p.get("axis", "z") == "z":
            r = p["d"] / 2
            d = f"M{(x-r)*K:.1f},{Y(y):.1f} a{r*K:.1f},{r*K:.1f} 0 1,0 {2*r*K:.1f},0 a{r*K:.1f},{r*K:.1f} 0 1,0 {-2*r*K:.1f},0Z"
            if p["shape"] == "tube":
                h = p["hole"] / 2
                d += f" M{(x-h)*K:.1f},{Y(y):.1f} a{h*K:.1f},{h*K:.1f} 0 1,0 {2*h*K:.1f},0 a{h*K:.1f},{h*K:.1f} 0 1,0 {-2*h*K:.1f},0Z"
            out.append(f'<path d="{d}" fill-rule="evenodd" {fill}/>')
        elif p["shape"] == "hex":
            turn = p.get("rot", [0, 0, 0])[2]
            rc = p["flats"] / math.sqrt(3)
            pts = " ".join(f"{(x+rc*math.cos(math.radians(60*i+turn)))*K:.1f},{Y(y+rc*math.sin(math.radians(60*i+turn))):.1f}" for i in range(6))
            out.append(f'<polygon points="{pts}" {fill}/>')
        elif p["shape"] == "box" and p.get("rot"):
            w, h = p["size"][0], p["size"][1]
            out.append(f'<rect x="{(x-w/2)*K:.1f}" y="{Y(y+h/2):.1f}" width="{w*K:.1f}" height="{h*K:.1f}" transform="rotate({-p["rot"][2]} {x*K:.1f} {Y(y):.1f})" {fill}/>')
        else:
            b = solid(p).bounding_box()
            out.append(f'<rect x="{b.min.X*K:.1f}" y="{Y(b.max.Y):.1f}" width="{(b.max.X-b.min.X)*K:.1f}" height="{(b.max.Y-b.min.Y)*K:.1f}" {fill}/>')
    return out

PW, PH = 125 * K, (H1 - H0) * K
W, Ht = 3 * PW + 80, max(PH, 125 * K) + 70
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{Ht:.0f}" font-family="sans-serif" font-size="14">',
       f'<rect width="{W:.0f}" height="{Ht:.0f}" fill="white"/>']
def line(x0, y0, x1, y1, col="#c00", dash="4 4"):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="1" stroke-dasharray="{dash}"/>'
for n, (title, axis) in enumerate((("cut at y = 30: motor side (x across)", 1), ("cut at x = 30: servo side (y across)", 0))):
    svg.append(f'<text x="{20+n*(PW+20):.0f}" y="24">{title}</text><g transform="translate({20+n*(PW+20):.0f},40)">')
    svg += cut(axis)
    for p in parts:
        if p["group"] == "plug":      # plugs off the cut plane, outlined
            b = solid(p).bounding_box()
            u0, u1 = (b.min.X, b.max.X) if axis == 1 else (b.min.Y, b.max.Y)
            svg.append(f'<rect x="{u0*K:.1f}" y="{(H1-b.max.Z)*K:.1f}" width="{(u1-u0)*K:.1f}" height="{(b.max.Z-b.min.Z)*K:.1f}" fill="none" stroke="{COL["plug"]}" stroke-width="1.5" stroke-dasharray="4 2"/>')
    svg += [line(0, (H1)*K, PW, H1*K, "#000", "none"), line(0, (H1-10)*K, PW, (H1-10)*K, "#888"),
            line(0, 0, 0, PH), line(100*K, 0, 100*K, PH), line(A*K, 0, A*K, PH, "#090", "8 3 2 3")]
    for z in (-2, 10, 29, 71, 112.25, 124.25, 144.85):
        svg.append(f'<text x="{PW-44:.0f}" y="{(H1-z)*K-2:.0f}" font-size="11">{z:g}</text>')
    svg.append("</g>")
ox = 20 + 2 * (PW + 20)
svg.append(f'<text x="{ox:.0f}" y="24">top view: outer corner at lower left, red lines 0 and 100</text><g transform="translate({ox:.0f},40)">')
svg += top()
Y = lambda v: (115 - v) * K
for v in (0, 100):
    svg += [line(v*K, Y(-8), v*K, Y(115)), line(-8*K, Y(v), 118*K, Y(v))]
svg.append(f'<circle cx="{A*K}" cy="{Y(A)}" r="{math.hypot(2*R, TW)/2*K:.1f}" fill="none" stroke="#090" stroke-dasharray="6 4"/>')
svg.append(f'<text x="{105*K:.0f}" y="{Y(-4):.0f}" font-size="11">x</text><text x="{-6*K:.0f}" y="{Y(105):.0f}" font-size="11">y</text></g>')
svg.append(f'<text x="20" y="{Ht-10:.0f}">Scale: {K:g} px = 1 mm. Orange gears, black belts and tyre, blue-grey bearings, gold shafts, purple plugs (dashed: off the cut), pale blue printed.</text></svg>')
(OUT / "sketch.svg").write_text("\n".join(svg) + "\n")
print(len(parts), "solids,", len(steps), "steps")
