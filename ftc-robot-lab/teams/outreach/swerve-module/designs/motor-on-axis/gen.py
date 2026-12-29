import json, math, sys
OUT = "/home/user/hondar-kutxa/ftc-robot-lab/teams/outreach/swerve-module/designs/motor-on-axis/"
A = 37.5                       # steering axis from both edges
D, W = 60, 25                  # wheel
P = 24.0                       # side shaft from axis
CART = 76/21
RC, RP = 18.75, 7.5            # crown / pinion pitch radius (m1.25, 30 and 12 teeth)
ZS = 62.5                      # bottom of spur gears (wheel top 60 + floor 1 + gap)
RN, RS, M = 18.0, 24.0, 1.5    # neck gear / servo pinion pitch radius, module
ZB = ZS + 5.5                  # bottom of upper 608s
ZCAP = ZB + 8.5                # cap top
Z6 = ZCAP + 1.0                # lower 6003 bottom
Z62 = Z6 + 11.5                # upper 6003 bottom
ZD = Z62 + 10                  # deck top
ZGT = ZD + 6.5                   # neck gear top
FACE = ZGT + 0.5 + 6           # motor face
PZ = FACE - 6                  # top plate bottom
TH_SV, TH_SN = 55.0, -20.0     # servo and sensor angle from +x
def at_angle(r, t): return (A + r*math.cos(math.radians(t)), A + r*math.sin(math.radians(t)))
SV = at_angle(RN+RS, TH_SV); SN = at_angle(2*RN, TH_SN)

parts, piece_of = [], {}
def add(name, group, shape, at, steers=False, ok=(), **kw):
    p = {"name": name, "group": group, "shape": shape, "at": [round(v, 3) for v in at]}
    p.update({k: ([round(x, 3) for x in v] if isinstance(v, list) else v) for k, v in kw.items()})
    if steers: p["steers"] = True
    p["ok_with"] = {o: "joint" for o in ok}
    parts.append(p); return p
def cyl(n, g, x, y, z0, z1, d, axis="z", **kw):
    return add(n, g, "cyl", (x, y, (z0+z1)/2), d=d, len=round(z1-z0, 3), axis=axis, **kw)
def tube(n, g, x, y, z0, z1, d, hole, **kw):
    return add(n, g, "tube", (x, y, (z0+z1)/2), d=d, hole=hole, len=round(z1-z0, 3), axis="z", **kw)
def box(n, g, x0, x1, y0, y1, z0, z1, **kw):
    return add(n, g, "box", ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), size=[x1-x0, y1-y0, z1-z0], **kw)
def ycyl(n, g, x, y0, y1, z, d, **kw):
    return add(n, g, "cyl", (x, (y0+y1)/2, z), d=d, len=round(y1-y0, 3), axis="y", **kw)
def ytube(n, g, x, y0, y1, z, d, hole, **kw):
    return add(n, g, "tube", (x, (y0+y1)/2, z), d=d, hole=hole, len=round(y1-y0, 3), axis="y", **kw)
def plate(prefix, rect, holes, z0, z1, **kw):
    """A rectangle minus rectangular holes, as boxes."""
    xs = sorted({rect[0], rect[1], *[v for h in holes for v in h[:2] if rect[0] < v < rect[1]]})
    ys = sorted({rect[2], rect[3], *[v for h in holes for v in h[2:] if rect[2] < v < rect[3]]})
    n = 0
    for j in range(len(ys)-1):
        run = None
        cells = []
        for i in range(len(xs)-1):
            cx, cy = (xs[i]+xs[i+1])/2, (ys[j]+ys[j+1])/2
            if not any(h[0] < cx < h[1] and h[2] < cy < h[3] for h in holes):
                if cells and cells[-1][1] == xs[i]: cells[-1][1] = xs[i+1]
                else: cells.append([xs[i], xs[i+1]])
        for a, b in cells:
            box(f"{prefix}:{n}", "printed", a, b, ys[j], ys[j+1], z0, z1, **kw); n += 1

# ---------------- pod (turns with the wheel; wheel points along x)
S = dict(steers=True)
ax = A
add("wheel", "wheel", "cyl", (A, A, D/2), d=D, len=W, axis="y", **S)
ytube("crown gear", "gear", A, A+12.5, A+17.75, D/2, 40, 16, ok=["wheel", "crown pinion", "wheel bearing +y"], **S)
for tag, y0 in (("-y", -12.5), ("+y", 8.5)):
    ytube("wheel bearing "+tag, "bearing", A, A+y0, A+y0+7, D/2, 22, 8, ok=["wheel", "crown gear"], **S)
ytube("axle bushing -y", "printed", A, A-13.5, A-5.5, D/2, 8, 5.9, ok=["wheel bearing -y", "wheel", "axle"], **S)
ytube("axle bushing +y", "printed", A, A+8.5, A+18.5, D/2, 8, 5.9, ok=["wheel bearing +y", "wheel", "crown gear", "axle"], **S)
add("axle", "shaft", "hex", (A, A+6.5, D/2), flats=5, len=45, axis="y", ok=["wheel", "crown gear", "leg -y", "leg+y:boss"], **S)
# legs
box("leg -y", "printed", A-20, A+20, A-17, A-13.5, 22, ZB, ok=["axle", "leg -y tongue l", "leg -y tongue r"], **S)
for s, t in ((-1, "l"), (1, "r")):
    box("leg -y tongue "+t, "printed", *sorted((A+s*14, A+s*19)), A-13.5, A-11, 61, 63, ok=["leg -y"], **S)
ycyl("leg+y:boss", "printed", A, A+18.5, A+31, D/2, 14, ok=["axle"], **S)
box("leg+y:foot", "printed", A-17, A+17, A+27, A+31, 22, 40, ok=["leg+y:boss", "axle"], **S)
for s, t in ((-1, "l"), (1, "r")):
    box("leg+y:strut "+t, "printed", *sorted((A+s*13, A+s*17.5)), A+27, A+31, 40, 61, ok=["leg+y:foot"], **S)
# body: floor, side walls, lower side bearing seat
box("body:floor", "printed", A-14, A+14, A-11, A+11, 61, 62, **S)
for s, t in ((-1, "l"), (1, "r")):
    x0, x1 = sorted((A+s*14, A+s*19))
    box("body:wall "+t, "printed", x0, x1, A-11, A+31, 61, ZB, ok=["body:floor", "body:boss "+t, "body:wall top "+t, "body:ridge "+t], **S)
    box("body:wall top "+t, "printed", x0, x1, A-13.5, A-11, 63, ZB, **S)
    box("body:ridge "+t, "printed", *sorted((A+s*14.5, A+s*18)), A+15, A+27, ZB, ZB+1.5, ok=["cap:wall "+t, "cap:seat side", "cap:lid side"], **S)
    x0, x1 = sorted((A+s*11, A+s*19.5))
    box("body:boss "+t, "printed", x0, x1, A+13, A+27, 51.75, 61, ok=["body:wall "+t, "body:back"], **S)
    x0, x1 = sorted((A+s*8.5, A+s*11))
    box("body:lip "+t, "printed", x0, x1, A+17, A+27, 51.75, 53, ok=["body:boss "+t, "side bearing low"], **S)
box("body:back", "printed", A-10.7, A+10.7, A+35, A+35.9, 51.75, 61, ok=["side bearing low"], **S)
box("body:back bridge l", "printed", A-12.3, A-10.7, A+27, A+35.4, 51.75, 61, ok=["body:boss l","body:back"], **S)
box("body:back bridge r", "printed", A+10.7, A+12.3, A+27, A+35.4, 51.75, 61, ok=["body:boss r","body:back"], **S)
tube("side bearing low", "bearing", A, A+P, 53, 60, 22, 8, ok=["body:boss l","body:boss r"], **S)
for s, t in ((-1, "l"), (1, "r")):
    box("body:pad cap "+t, "printed", *sorted((A+s*14, A+s*21.5)), A+2, A+12, 61, ZB, ok=["body:wall "+t], **S)
    box("body:pad leg "+t, "printed", *sorted((A+s*14, A+s*21)), A-13.5, A-7.8, 63, ZB, ok=["body:wall "+t, "body:wall top "+t], **S)
# cap: two 608 seats, neck
for s, t in ((-1, "l"), (1, "r")):
    x0, x1 = sorted((A+s*12, A+s*19))
    box("cap:wall "+t, "printed", x0, x1, A-13.5, A+31, ZB, ZCAP, ok=["cap:seat axis", "cap:seat side", "cap:lid axis", "cap:lid side"], **S)
for tag, y in (("axis", A), ("side", A+P)):
    tube("cap:seat "+tag, "printed", A, y, ZB, ZB+7, 25, 22, ok=["cap:seat axis", "cap:seat side", "cap:lid axis", "cap:lid side", tag+" bearing top"], **S)
    tube("cap:lid "+tag, "printed", A, y, ZB+7, ZCAP, 25, 17, ok=["cap:lid axis", "cap:lid side", "cap:neck boss"], **S)
    tube(tag+" bearing top", "bearing", A, y, ZB, ZB+7, 22, 8, **S)
tube("cap:neck boss", "printed", A, A, ZCAP-.2, Z6, 20, 7.8, ok=["cap:neck","bearing 6003 low"], **S)
tube("cap:neck", "printed", A, A, ZCAP, ZGT, 17, 7.8, ok=["neck gear", "bearing 6003 low", "bearing 6003 high", "inner spacer", "cap:lid axis"], **S)
# drive inside pod
cyl("crown pinion", "gear", A, A+P, D/2+RC-2.5, D/2+RC+2.5, 2*RP+2.5, ok=["crown gear", "side shaft"], **S)
tube("crown pinion sleeve", "gear", A, A+P, D/2+RC+2.5, ZS, 8, 5.9, ok=["side bearing low", "side shaft", "crown pinion", "side spur"], **S)
add("side shaft", "shaft", "hex", (A, A+P, (47+ZB+7)/2), flats=5, len=ZB+7-47, ok=["side spur", "side spur sleeve", "side bearing low"], **S)
tube("crown pinion collar", "gear", A, A+P, D/2+RC+2.5, 53, 11, 5.9, ok=["crown pinion", "crown pinion sleeve", "side shaft", "side bearing low", "body:lip l", "body:lip r"], **S)
tube("side spur collar", "gear", A, A+P, 60, ZS, 11, 5.9, ok=["side spur", "crown pinion sleeve", "side shaft", "side bearing low", "body:boss l", "body:boss r"], **S)
cyl("side spur", "gear", A, A+P, ZS, ZS+5, 26, ok=["axis spur"], **S)
tube("side spur sleeve", "gear", A, A+P, ZS+5, ZB+7, 8, 5.9, ok=["side bearing top", "side spur"], **S)
cyl("axis spur", "gear", A, A, ZS, ZS+5, 26, ok=["drive shaft"])
tube("axis spur sleeve", "gear", A, A, ZS+5, ZB+7, 8, 5.9, ok=["axis bearing top", "drive shaft", "axis spur"])
add("drive shaft", "shaft", "hex", (A, A, (ZS+FACE+4)/2), flats=5, len=FACE+4-ZS, ok=["axis spur", "motor", "motor boss"])
# steering bearings, spacer, neck gear with clamp bolt
tube("bearing 6003 low", "bearing", A, A, Z6, Z6+10, 35, 17, ok=["deck:ring"])
tube("bearing 6003 high", "bearing", A, A, Z62, ZD, 35, 17, ok=["deck:ring"])
tube("inner spacer", "printed", A, A, Z6+10, Z62, 21, 17, ok=["bearing 6003 low", "bearing 6003 high"], **S)
tube("neck gear:hub", "gear", A, A, ZD, ZD+.5, 21, 17, ok=["neck gear", "bearing 6003 high"], **S)
tube("neck gear", "gear", A, A, ZD+.5, ZGT, 2*RN+2*M, 17, ok=["sensor gear", "servo pinion", "clamp bolt", "clamp nut", "clamp head"], **S)
ycyl("clamp bolt", "fastener", A+11, A-5, A+7, ZD+3.6, 3, ok=["neck gear", "clamp nut", "clamp head"], **S)
ycyl("clamp head", "fastener", A+11, A-8, A-5, ZD+3.6, 5.5, ok=["neck gear"], **S)
ycyl("clamp nut", "fastener", A+11, A+3, A+7, ZD+3.6, 5.8, ok=["neck gear"], **S)

def joint(name, at_head, d_axis, length, host, insert_from, through=(), csk=False, steers=False):
    """M3 screw along d_axis (+/-x,y,z) from the underside of its head, with its insert."""
    ax_ = d_axis[1]; sg = 1 if d_axis[0] == "+" else -1; i = "xyz".index(ax_)
    def seg(n, a, b, dia, hole=None, ok=()):
        lo, hi = sorted((a, b)); at = list(at_head); at[i] = (lo+hi)/2
        kw = dict(d=dia, len=round(hi-lo, 3), axis=ax_)
        if hole: kw["hole"] = hole
        add(n, "fastener", "tube" if hole else "cyl", at, steers=steers, ok=ok, **kw)
    h = at_head[i]
    oks = [name+" insert", *host, *through]
    seg(name+" screw", h, h+sg*length, 3, ok=oks)
    if csk: seg(name+" head", h, h+sg*1.8, 5.8, ok=[*through, name+" screw", *host])
    else: seg(name+" head", h-sg*3, h, 5.5, ok=[name+" screw", *through])
    if insert_from is not None:
        seg(name+" insert", insert_from, insert_from+sg*5.7, 4.6, hole=3, ok=[name+" screw", *host])

# pod screws
for s, t in ((-1, "l"), (1, "r")):
    joint("leg-y "+t, (A+s*16.5, A-17, 65), "+y", 8, ["body:wall "+t, "body:wall top "+t, "body:pad leg "+t], A-13.5, through=["leg -y"], steers=True)
    joint("leg+y "+t, (A+s*15, A+30, 56), "-y", 8, ["body:boss "+t], A+27, through=["leg+y:strut "+t], steers=True)
    joint("cap "+t, (A+s*16, A+7, ZCAP-3), "-z", 10, ["body:wall "+t, "body:pad cap "+t], ZB, through=["cap:wall "+t], steers=True)

# ---------------- deck (fixed)
tube("deck:ring", "printed", A, A, Z6, ZD, 41, 35.05, ok=["deck:lip"])
tube("deck:lip", "printed", A, A, Z6+10, Z62, 36, 31)
sx, sy = SN
tube("deck:sensor seat", "printed", sx, sy, ZD-7.5, ZD-.5, 27, 22.05, ok=["sensor bearing"])
tube("deck:sensor lip", "printed", sx, sy, ZD-8.5, ZD-7.5, 27, 19, ok=["deck:sensor seat"])
plate("deck:slab", (0, 100, 0, 100), [(A-19.5, A+19.5, A-19.5, A+19.5), (sx-12.5, sx+12.5, sy-12.5, sy+12.5)], ZD-7, ZD,
      ok=["deck:ring", "deck:sensor seat", "deck:sensor lip", *[f"deck:slab:{i}" for i in range(20)]])
box("deck:flange x", "printed", 92, 97, 0, 100, Z6, ZD-7, ok=["deck:flange y", "deck:flange y lo", "deck:flange y hi"])
box("deck:flange x lo", "printed", 97, 100, 0, 100, Z6, 79, ok=["deck:flange y", "deck:flange y lo", "deck:flange x"])
box("deck:flange x hi", "printed", 97, 100, 0, 100, 82, ZD-7, ok=["deck:flange y", "deck:flange y hi", "deck:flange x"])
box("deck:flange y", "printed", 0, 92, 92, 97, Z6, ZD-7)
box("deck:flange y lo", "printed", 0, 97, 97, 100, Z6, 79, ok=["deck:flange y"])
box("deck:flange y hi", "printed", 0, 97, 97, 100, 82, ZD-7, ok=["deck:flange y"])
for k, (x, y) in enumerate([(94, 25), (94, 75)]):
    add(f"frame insert x{k}", "fastener", "tube", (97.15, y, 86), d=4.6, hole=3, len=5.7, axis="x", ok=["deck:flange x", "deck:flange x hi"])
for k, x in enumerate([25, 75]):
    add(f"frame insert y{k}", "fastener", "tube", (x, 97.15, 86), d=4.6, hole=3, len=5.7, axis="y", ok=["deck:flange y", "deck:flange y hi"])
STAND = [(12, 12), (12, 62), (90, 46)]
for k, (x, y) in enumerate(STAND):
    cyl(f"deck:standoff {k}", "printed", x, y, ZD, PZ+1.5, 9, ok=[*[f"deck:slab:{i}" for i in range(20)], *[f"top:plate:{i}" for i in range(30)]])

# ---------------- sensor
cyl("sensor gear", "gear", sx, sy, ZD+.5, ZGT, 2*RN+2*M, ok=["neck gear", "magnet", "sensor stub"])
cyl("sensor stub", "gear", sx, sy, ZD-7.5, ZD+.5, 8, ok=["sensor bearing", "sensor gear"])
tube("sensor bearing", "bearing", sx, sy, ZD-7.5, ZD-.5, 22, 8)
tube("sensor washer", "printed", sx, sy, ZD-8.5, ZD-7.5, 11, 3.4, ok=["sensor bearing"])
joint("sensor axle", (sx, sy, ZD-8.5), "+z", 6, ["sensor stub", "sensor gear"], ZD-7.5, through=["sensor washer"])
cyl("magnet", "magnet", sx, sy, ZGT-2.5, ZGT, 6)
zc = ZGT+1.5
box("as5600 chip", "sensor", sx-2.5, sx+2.5, sy-3, sy+3, zc, zc+1.75, ok=["as5600 board"])
zb = zc+1.75
box("as5600 board", "sensor", sx-11.5, sx+11.5, sy-11.5, sy+11.5, zb, zb+1.6)
box("sensor plug", "plug", sx+11.5, sx+26.5, sy-5, sy+5, zb-3, zb+1.6, ok=["as5600 board"])

# ---------------- top plate: motor, servo, sensor
vx, vy = SV
case = (vx-30, vx+10, vy-10, vy+10)
tube("top:motor ring", "printed", A, A, PZ, FACE, 44, 23, ok=["motor boss"])
holes = [(A-20, A+20, A-20, A+20), (case[0]-.3, case[1]+.3, case[2]-.3, case[3]+.3),
         (sx-11.7, sx+11.7, sy-11.7, sy+11.7), (sx+11.5, sx+27, sy-5.3, sy+5.3)]
plate("top:plate", (6, 96, 6, 92), holes, PZ, FACE, ok=["top:motor ring"])
box("top:sensor roof", "printed", sx-11.7, sx+11.7, sy-11.7, sy+11.7, zb+1.6, FACE, ok=["as5600 board", *[f"top:plate:{i}" for i in range(30)], "top:motor ring"])
for k, dy in enumerate((-9, 9)):
    box(f"top:sensor boss {k}", "printed", sx+5.5, sx+13, sy+dy-3, sy+dy+3, FACE, zb+8.5, ok=["top:sensor roof", *[f"top:plate:{i}" for i in range(30)]])
    joint(f"board {k}", (sx+8.7, sy+dy, zb), "+z", 6, ["top:sensor boss %d" % k, "top:sensor roof"], zb+1.6, through=["as5600 board", "sensor plug"])
for k, (x, y) in enumerate(STAND):
    joint(f"top {k}", (x, y, FACE), "-z", 10, [f"deck:standoff {k}", *[f"top:plate:{i}" for i in range(30)]], PZ+1.5, through=[f"top:plate:{i}" for i in range(30)])
# motor
cyl("motor boss", "shaft", A, A, FACE-6, FACE, 22, ok=["motor"])
parts[-1].update(shape="tube", hole=5.06)
add("motor", "motor", "hex", (A, A, FACE+50), flats=38, len=100)
box("motor plug", "plug", A-7, A+7, A-6, A+6, FACE+100, FACE+115)
for k, t in enumerate((90, 210, 330)):
    x, y = at_angle(16, t)
    joint(f"motor {k}", (x, y, PZ+3), "+z", 8, ["motor", "top:motor ring"], None, through=["top:motor ring"])
# servo, shaft down
TIP = ZD + 3
cyl("servo spline", "shaft", vx, vy, TIP, TIP+4.2, 6, ok=["servo pinion", "servo boss"])
cyl("servo boss", "shaft", vx, vy, TIP+4.2, TIP+5.7, 12, ok=["servo case", "servo pinion"])
box("servo case", "servo", *case, TIP+5.7, TIP+43.7)
cyl("servo pinion", "gear", vx, vy, ZD+.5, ZGT, 2*RS+2*M, ok=["neck gear"])
joint("horn", (vx, vy, ZD+.5), "+z", 8, ["servo pinion", "servo spline", "servo boss"], None, csk=True)
ze = TIP+14.3
for tag, x0, x1, sxs in (("a", vx-37, vx-30, vx-34.8), ("b", vx+10, vx+17, vx+14.7)):
    box("servo ear "+tag, "fastener", x0, x1, vy-10, vy+10, ze, ze+2.8, ok=["servo case"])
    box("top:servo boss "+tag, "printed", x0-(1.5 if tag == "a" else 0), x1+(1.5 if tag == "b" else 0), vy-10, vy+10, FACE, ze, ok=[f"top:plate:{i}" for i in range(30)])
    for k, dy in enumerate((-5, 5)):
        joint(f"servo {tag}{k}", (sxs, vy+dy, ze+2.8), "-z", 8, ["top:servo boss "+tag, *[f"top:plate:{i}" for i in range(30)]], ze, through=["servo ear "+tag, *[f"top:plate:{i}" for i in range(30)]])
box("servo plug", "plug", vx-45, vx-30, vy-5, vy+5, TIP+35, TIP+41)

# ---------------- pieces and steps
def pr(w, q, g): return {"what": w, "kind": "printed", "qty": q, "grams": g}
def bt(w, part, q, kind="bought", **kw): return {"what": w, "kind": kind, "part": part, "qty": q, **kw}
pieces = [pr("wheel with crown gear", 1, 45), pr("tyre tread (TPU)", 1, 12), pr("axle bushing -y", 1, 0.5), pr("axle bushing +y", 1, 0.7),
    pr("leg -y", 1, 8), pr("leg +y", 1, 11), pr("pod body", 1, 13), pr("pod cap with neck", 1, 17), pr("crown pinion with sleeve", 1, 2),
    pr("spur gear with sleeve", 2, 3), pr("6003 inner spacer", 1, 0.5), pr("neck gear clamp", 1, 7), pr("deck", 1, 95),
    pr("sensor gear with stub", 1, 8), pr("sensor washer", 1, 0.2), pr("top plate", 1, 35), pr("servo pinion", 1, 12),
    bt("drive motor with one 4:1 cartridge", "REV-41-1600", 1), bt("steering servo", "MG995-360", 1), bt("angle sensor board", "AS5600-board-23x23", 1),
    bt("magnet", "magnet-6x2.5", 1), bt("608 bearing", "608-2RS", 6), bt("6003 bearing", "6003-2RS", 2),
    bt("hex shaft 135, cut in three", "REV-41-1349", 1),
    bt("sensor lead (cut REV cable)", "REV-cables", 1), bt("motor power and encoder leads", "REV-cables", 2)]
screws = {"M3x8-SHCS": 2+2+4+3, "M3x10-SHCS": 2+3, "M3x6-SHCS": 1+2, "M3x8-CSK": 1, "M3x12-SHCS": 1}
for k, q in screws.items(): pieces.append(bt(k, k, q, "fastener"))
pieces += [bt("M3 insert", "M3x5.7-insert", 20, "insert"), bt("M3 nylock", "M3-nylock", 1, "fastener")]

st = []
def many(t, n): st.extend(f"{t} ({i+1} of {n})" if n > 1 else t for i in range(n))
many("set insert in body (legs 4, cap 2)", 6); many("set insert in deck (standoffs 3, frame 4)", 7)
many("set insert in top plate (servo 4, board 2)", 6); many("set insert in sensor stub", 1)
many("cut hex shaft: drive 53, axle 45, side 28; deburr", 3)
many("solder the cut REV cable to the AS5600 board", 1)
for t in ["glue or pull on the tread over the wheel", "press 608 into wheel, -y side", "press 608 into wheel, +y side", "push axle into leg -y pocket",
 "slide bushing -y on the axle", "slide the wheel on the axle", "slide bushing +y on the axle", "fit leg +y over the axle end",
 "press lower side 608 into body", "put crown pinion with sleeve up through the lower 608", "push side shaft down into the pinion",
 "hang body between the legs, crown pinion meshing the crown"]: st.append(t)
many("screw leg -y to body, M3x8", 2); many("screw leg +y to body, M3x8", 2)
st += ["slide spur gear on the side shaft", "set the second spur gear on the body floor", "press 608 into cap, axis seat", "press 608 into cap, side seat", "lower the cap over both gear sleeves"]
many("screw cap to body, M3x10", 2)
st += ["press lower 6003 into deck from below", "lay the inner spacer on it", "press upper 6003 into deck from above", "slide deck and bearings onto the neck", "push neck gear onto the neck flat", "place nylock in the clamp", "tighten clamp bolt M3x12",
 "drop sensor 608 into its seat", "drop sensor gear stub into the 608, meshing the neck gear", "add washer under the stub", "screw washer to stub, M3x6",
 "press magnet into sensor gear (check it is diametric)",
 "seat motor boss in the top plate"]
many("screw motor to plate from below, M3x8 (head counterbored)", 3)
st += ["drop servo, shaft down, through the plate"]
many("screw servo ear, M3x8", 4)
st += ["push servo pinion on the spline", "screw pinion to spline, M3x8 countersunk", "hold AS5600 board in its pocket"]
many("screw board, M3x6", 2)
st += ["slide drive shaft down through the neck into the axis spur", "lower the top plate onto the standoffs, shaft entering the motor socket, gears meshing"]
many("screw top plate to deck, M3x10", 3)
st += ["tighten the motor's shaft set screw through the plate slot", "plug motor power lead", "plug encoder lead", "plug servo lead", "plug sensor lead",
 "set sensor zero in software"]

c = {"layout": "motor-on-axis", "wheel": {"d": D, "width": W}, "axis": [A, A], "cartridges": [3.62],
 "drive": [{"what": "spur gears 24:24, m1", "ratio": 1, "side": "after"}, {"what": "pinion 12 on crown 30, m1.25", "ratio": RC/RP, "side": "after"}],
 "steer": [{"what": "servo pinion 32 on neck gear 24, m1.5", "ratio": round(RS/RN, 4), "radius": RN, "play": 0.2}],
 "sensor": {"wheel_turns": 1, "centring": 0.25, "stages": [{"what": "neck gear 24 to sensor gear 24, m1.5", "ratio": 1, "radius": RN, "play": 0.2}]},
 "belts": [], "parts": parts, "pieces": pieces, "steps": st}
json.dump(c, open(OUT+"design.json", "w"), indent=0)
print("FACE", FACE, "top", FACE+115, "SV", SV, "SN", SN, "ZD", ZD)
