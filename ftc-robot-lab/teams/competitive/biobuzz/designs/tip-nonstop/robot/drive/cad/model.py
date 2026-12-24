"""Drive base and electronics of tip-nonstop. Millimetres. X right, Y forward, Z up, Z = 0 on the TILES.

Rails, side plates, four mecanum wheels, front chains, both hubs, battery, switch, camera, signs, cable holes and ties.
Positions are those of ../../interfaces.md. |X| is used for mirrored parts: s = +1 right, -1 left.
"""
import sys
from math import sin, cos, radians, pi, hypot
from pathlib import Path
from build123d import Solid, Face, Wire, Vector, Plane, Location, Text, extrude

sys.path.insert(0, str(Path(__file__).resolve().parents[8] / "scripts"))
from robot import neighbours

TEAM_NUMBER = "00000"          # placeholder: change here only, then re-run and reprint the sign panels

# ---------------------------------------------------------------- clearances (assumed, H2D PETG; test with the launcher's fit coupon)
BRG_SEAT = 9.10                # bearing barrel 9.0
BRG_REC, BRG_REC_T = 13.20, 2.10      # flange recess
SHAFT_HOLE = 6.5               # round hole past a bearing (5 hex is 5.8 across corners)
CLEAR, CBORE_D, CBORE_H = 3.40, 6.40, 3.20     # M3
INS_D, INS_L = 4.00, 4.0       # M3 heat-set insert
TIP = 0.5                      # an insert hole reaches this far past its screw's tip
HEX_HOLE = 5.20
BOSS_POCKET = 22.40            # motor boss 22 x 6

# ---------------------------------------------------------------- layout (interfaces.md)
AXLE_Z = 48.0
Y_F, Y_R, Y_MF = 165.0, -167.0, 34.8          # front axle, rear axle and rear motor, front motor
XW = 203.4                                    # wheel mid plane
PI0, PI1 = 149.0, 161.0                       # inner plates
PO0, PO1 = 177.0, 183.0                       # outer plates
BOSS_X = 196.0                                # outer bearing boss tip, inside the wheel's inner recess
LONG_F = 185.0                                # outer long bearing: flange 185..187, barrel 187..196
HUB_X = XW + 14.0                             # wheel hub's outer face: it sits on the OUTER side of the wheel's web
AXLE_X0, AXLE_X1 = 145.2, XW + 13.8           # all four axles the same: 72 long
RAILS_Y = (-207.5, -99.2, -12.8)
RZ0, RZ1 = 76.2, 91.2                         # cross rails
MOTOR_L = 110.0                               # sourced REV-41-1600 drawing, two cartridges
HUB_SCREWS = [(y, z) for y in (-197.5, -69.5) for z in (115.0, 203.0)]
SIDE_RAIL_Y = (-200.0, -125.0, -60.0, 30.0, 70.0, 95.0)
SIDE_RAIL_END = 103.0                          # as far forward as the cheeks (105) allow
SIGN_LEGS = (-174.0, -60.0)           # the rear one just ahead of the XT30 space

# chain: REV-41-1339 15T, #25 (sourced); chain width and height assumed
PITCH = 6.35
SPR_PD = 30.54
CHAIN_W, CHAIN_H = 7.8, 5.8
CHAIN_X = 169.0
LINKS = 56
CENTRES = Y_F - Y_MF
assert abs(2 * CENTRES + 15 * PITCH - LINKS * PITCH) < 0.2

PARTS, OK = [], []

# ================================================================ helpers
def cyl(p, d, r, h):
    return Solid.make_cylinder(r, h, Plane(origin=p, z_dir=d))
def xcyl(x0, x1, y, z, r):
    x0, x1 = sorted((x0, x1)); return cyl((x0, y, z), (1, 0, 0), r, x1 - x0)
def ycyl(y0, y1, x, z, r):
    y0, y1 = sorted((y0, y1)); return cyl((x, y0, z), (0, 1, 0), r, y1 - y0)
def zcyl(z0, z1, x, y, r):
    z0, z1 = sorted((z0, z1)); return cyl((x, y, z0), (0, 0, 1), r, z1 - z0)
def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane((x0, y0, z0)))
def prism(pts, x0, x1):
    "Polygon in (y, z), extruded along X."
    x0, x1 = sorted((x0, x1))
    w = Wire.make_polygon([Vector(x0, y, z) for y, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(x1 - x0, 0, 0))
def prism_xz(pts, y0, y1):
    w = Wire.make_polygon([Vector(x, y0, z) for x, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(0, y1 - y0, 0))
def prism_xy(pts, z0, z1):
    w = Wire.make_polygon([Vector(x, y, z0) for x, y in pts], close=True)
    return Solid.extrude(Face(w), Vector(0, 0, z1 - z0))
def rrect(y0, y1, z0, z1, x0, x1, r):
    "Rounded rectangle in (y, z), extruded along X."
    s = [box(x0, x1, y0 + r, y1 - r, z0, z1), box(x0, x1, y0, y1, z0 + r, z1 - r)]
    s += [xcyl(x0, x1, y, z, r) for y in (y0 + r, y1 - r) for z in (z0 + r, z1 - r)]
    return fuse(*s)
def hexpts(c, af):
    r = af / 2 / cos(pi / 6)
    return [(c[0] + r * cos(i * pi / 3), c[1] + r * sin(i * pi / 3)) for i in range(6)]
def hexbar(x0, x1, y, z, af=5.0):
    return prism(hexpts((y, z), af), x0, x1)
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
    return half(pts)[:-1] + half(pts[::-1])[:-1]
def fuse(*s):
    out = s[0].fuse(*s[1:]).clean() if len(s) > 1 else s[0]
    sols = out.solids()
    keep = max(sols, key=lambda q: q.volume)
    lost = sum(q.volume for q in sols) - keep.volume
    assert lost < 1.0, f"fuse would drop {lost:.0f} mm3 that does not touch the rest"
    return keep
def cut(s, *tools):
    out = s.cut(*tools) if tools else s
    sols = out.solids()
    keep = max(sols, key=lambda q: q.volume)
    lost = sum(q.volume for q in sols) - keep.volume
    assert lost < 5.0, f"cut leaves a loose piece of {lost:.0f} mm3"
    return keep

def printed(name, solid, up, material="PETG", walls=4, infill=30, **kw):
    PARTS.append({"name": name, "kind": "printed", "solid": solid, "material": material, "up": up,
                  "walls": walls, "infill": infill, "qty": 1, **kw})
def bought(name, solid, part, basis="assumed", **kw):
    if not part.startswith(("REV-", "Adafruit-", "1309-", "3213-", "960-")):
        part += " (to choose)"
    PARTS.append({"name": name, "kind": "bought", "solid": solid, "part": part, "basis": basis, **kw})

def screw(name, seat, d, length, dia=3.0):
    "Socket head. seat = point under the head, d = unit direction the screw goes in."
    d = Vector(*d); seat = Vector(*seat)
    hd, hh = (5.5, 3.0) if dia == 3.0 else (7.0, 4.0)
    head = cyl(seat - d * hh, d, hd / 2, hh)
    head = cut(head, cyl(seat - d * hh, d, 1.25 if dia == 3.0 else 1.5, hh * 0.6))
    bought(f"screw {name}", fuse(head, cyl(seat, d, dia / 2, length)), f"M{dia:.0f}x{length} socket head")
def insert(name, face, d):
    "face = point on the face it is pressed into, d = unit direction into the plastic."
    bought(f"insert {name}", cut(cyl(face, d, INS_D / 2, INS_L), cyl(face, d, 1.5, INS_L)), "M3 heat-set insert, 4 long", mass_g=0.3)
def ins_hole(face, d, depth):
    d = Vector(*d); face = Vector(*face)
    return cyl(face - d * 0.1, d, INS_D / 2, depth + 0.1)
def nut(name, x, y, z, axis):
    "Square M3 extrusion nut, 5.5 x 5.5 x 2.4, centred at (x, y, z), thickness along axis."
    s = (2.4 if axis == 0 else 5.5, 2.4 if axis == 1 else 5.5, 2.4 if axis == 2 else 5.5)
    b = box(x - s[0] / 2, x + s[0] / 2, y - s[1] / 2, y + s[1] / 2, z - s[2] / 2, z + s[2] / 2)
    d = [0, 0, 0]; d[axis] = 1
    b = cut(b, cyl((x - 2 * d[0], y - 2 * d[1], z - 2 * d[2]), d, 1.5, 4))
    bought(f"nut {name}", b, "M3 extrusion nut", mass_g=0.4)

# ================================================================ extrusions
def slot_cuts(a0, a1, c, along):
    "Four T slots of a 15 x 15 extrusion (sourced section) running along axis 'along' (0 = X, 1 = Y)."
    u, v = c
    out = []
    for du, dv in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        for w, d0, d1 in ((1.75, -0.5, 1.2), (2.85, 1.2, 4.0)):
            if dv:
                uu, vv = (u - w, u + w), sorted((v + dv * (7.5 - d0), v + dv * (7.5 - d1)))
            else:
                vv, uu = (v - w, v + w), sorted((u + du * (7.5 - d0), u + du * (7.5 - d1)))
            out.append(box(a0 - 1, a1 + 1, *uu, *vv) if along == 0 else box(*uu, a0 - 1, a1 + 1, *vv))
    for du, dv in ((0, 0), (5, 5), (5, -5), (-5, 5), (-5, -5)):
        out.append(xcyl(a0 - 1, a1 + 1, u + du, v + dv, 1.25) if along == 0 else ycyl(a0 - 1, a1 + 1, u + du, v + dv, 1.25))
    return out
def extrusion(name, a0, a1, c, along):
    u, v = c
    b = box(a0, a1, u - 7.5, u + 7.5, v - 7.5, v + 7.5) if along == 0 else box(u - 7.5, u + 7.5, a0, a1, v - 7.5, v + 7.5)
    b = cut(b, *slot_cuts(a0, a1, c, along))
    bought(name, b, f"REV-41-1432 15 mm extrusion, cut to {a1 - a0:.0f}", "sourced", uses=(a1 - a0) / 420, mass_g=round(b.volume * 2.7e-3, 1))

for y, lab in zip(RAILS_Y, ("rear", "flywheel", "middle")):
    extrusion(f"cross rail {lab}", -PI0, PI0, (y, (RZ0 + RZ1) / 2), 0)
for s, lab in ((1, "right"), (-1, "left")):
    extrusion(f"side rail {lab}", -215.0, SIDE_RAIL_END, (s * 168.5, 95.5), 1)

for i, p in enumerate([q for q in PARTS if q["name"].startswith("side rail")]):
    s_ = 1 if p["name"].endswith("right") else -1
    p["solid"] = cut(p["solid"], xcyl(s_ * 150, s_ * 190, SIDE_RAIL_Y[5], 95.5, CLEAR / 2))      # the drilled hole

# ================================================================ wheels, hubs, shafts
def wheel(name, s, y, hand):
    "goBILDA 3213-3606-0002, simplified: tyre ring open to 37.2 dia, 12 web with 14 bore and the hub holes."
    w = fuse(cut(xcyl(s * (XW - 18.6), s * (XW + 18.6), y, AXLE_Z, 48.0), xcyl(s * (XW - 20), s * (XW + 20), y, AXLE_Z, 18.6)),
             xcyl(s * (XW - 6), s * (XW + 6), y, AXLE_Z, 18.7))
    holes = [xcyl(s * (XW - 7), s * (XW + 7), y, AXLE_Z, 7.0)]
    holes += [xcyl(s * (XW - 7), s * (XW + 7), y + a, AXLE_Z + b, 2.0) for a in (-8, 8) for b in (-8, 8)]
    bought(name, cut(w, *holes), f"3213-3606-0002 mecanum wheel, file {hand}", "sourced", mass_g=207)

def wheel_hub(name, s, y):
    "goBILDA 1309-0016-2005: body 25.4 x 32 x 8, boss 14 x 2, two pinch screws 6.4 off the axis, 4 from the back face."
    x0 = HUB_X               # back face 217.4, boss toward the web
    body = xcyl(s * x0, s * (x0 - 8), y, AXLE_Z, 16.0) & box(s * x0, s * (x0 - 8), y - 16, y + 16, AXLE_Z - 12.7, AXLE_Z + 12.7)
    body = fuse(body.solids()[0], xcyl(s * (x0 - 8), s * (x0 - 10), y, AXLE_Z, 7.0))
    k = 0.7071
    tools = [hexbar(s * (x0 + 1), s * (x0 - 11), y, AXLE_Z, 5.05)]
    tools += [xcyl(s * (x0 + 1), s * (x0 - 11), y + a, AXLE_Z + b, 2.0) for a in (-8, 8) for b in (-8, 8)]
    for e in (1, -1):        # pinch screw bores (the screws come with the hub)
        c = (s * (x0 - 4), y - e * 6.4 * k, AXLE_Z + e * 6.4 * k)
        d = (0, e * k, e * k)
        tools += [cyl((c[0], c[1] - d[1] * 16, c[2] - d[2] * 16), d, 2.0, 32), cyl((c[0], c[1] + d[1] * 6, c[2] + d[2] * 6), d, 3.5, 12)]
    bought(name, cut(body, *tools), "1309-0016-2005 goBILDA Sonic Hub 5 hex", "sourced", mass_g=14)

def shaft(name, s, x0, x1, y):
    # axles are cut from 90 mm stock, one each; the two front motor shafts from one more
    bought(f"shaft {name}", hexbar(s * x0, s * x1, y, AXLE_Z), f"REV-41-1348 5 mm hex shaft 90 mm, cut to {x1 - x0:.0f}", "computed",
           uses=0.5 if "motor" in name else 1)

def bearing(name, s, face, y, long=False):
    "Flange 2 thick from |X| = face toward the barrel: inner plate bearings face inward, outer ones outward."
    out = 1 if face in (PO0, LONG_F) else -1
    bl = 9.0 if long else 3.0
    b = fuse(xcyl(s * face, s * (face + out * 2.0), y, AXLE_Z, 6.5), xcyl(s * (face + out * 2.0), s * (face + out * (2 + bl)), y, AXLE_Z, 4.5))
    bought(f"bearing {name}", cut(b, hexbar(-250, 250, y, AXLE_Z)),
           "REV-41-1329 through bore bearing long" if long else "REV-41-1326 through bore bearing short", "sourced", mass_g=1.0)

def collar(name, s, x0, x1, y, up):
    c = cut(xcyl(s * x0, s * x1, y, AXLE_Z, 6.5), xcyl(s * x0, s * x1, y, AXLE_Z, 3.0),
            cyl((s * (x0 + x1) / 2, y, AXLE_Z), (0, 0, up), 1.23, 7))
    bought(f"collar {name}", c, "REV-41-1327 shaft collar", "sourced")

HANDS = {("front", 1): "3606-0100", ("front", -1): "3606-0000", ("rear", 1): "3606-0000", ("rear", -1): "3606-0100"}
for end, y in (("front", Y_F), ("rear", Y_R)):
    for s, lab in ((1, "right"), (-1, "left")):
        n = f"{end} {lab}"
        wheel(f"{n} wheel", s, y, HANDS[end, s])
        wheel_hub(f"{n} wheel hub", s, y)
        for i, (a, b) in enumerate(((8, 8), (-8, 8), (8, -8), (-8, -8))):
            screw(f"{n} wheel M4 {i}", (s * (XW - 6), y + a, AXLE_Z + b), (s, 0, 0), 18, 4.0)     # from the web's inner face
        bearing(f"{n} axle inner", s, PI1, y)
        bearing(f"{n} axle outer", s, LONG_F, y, long=True)
        shaft(f"{n} axle", s, AXLE_X0, AXLE_X1, y)
        if end == "front":
            collar(f"{n} axle", s, 148.0, 156.0, y, -1)
        else:
            collar(f"{n} axle", s, 169.0, 177.0, y, -1)
        # two printed spacers hold the axle endwise: bearing to hub, and collar (front: sprocket) to the bearing's flange
        for tag, a, b, up in (("wheel", BOSS_X + 0.1, HUB_X - 10.1, 1), ("bore", PO0 + 0.1, LONG_F - 0.1, 1)):
            ring = cut(xcyl(s * a, s * b, y, AXLE_Z, 6.3), xcyl(s * 100, s * 250, y, AXLE_Z, SHAFT_HOLE / 2))
            printed(f"axle spacer {tag} {n}", ring, (0, -90 * s, 0), walls=4, infill=90)

# ================================================================ drive motors
def motor_pts(y):
    return [(y + a, AXLE_Z + b) for a in (-8.0, 8.0) for b in (-13.856, 13.856)]      # 16 circle, sourced
def motor(name, s, y):
    c = (y, AXLE_Z)
    r = 38.0 / 2 / cos(pi / 6)       # corners along +-Y
    body = prism([(c[0] + r * cos(i * pi / 3), c[1] + r * sin(i * pi / 3)) for i in range(6)], s * PI0, s * (PI0 - MOTOR_L))
    m = fuse(body, xcyl(s * PI0, s * (PI0 + 6), *c, 11.0))
    tip = PI0 + 6
    m = cut(m, hexbar(s * tip, s * (tip - 10.2), *c, 5.02), xcyl(s * tip, s * (tip - 2), *c, 4.5),
            cyl((s * (tip - 4.3), y, AXLE_Z), (0, 1, 0), 1.5, 12),
            *[xcyl(s * PI0, s * (PI0 - 10), p, q, 1.5) for p, q in motor_pts(y)])
    bought(f"drive motor {name}", m, "REV-41-1600 UltraPlanetary HD Hex", "sourced", mass_g=441.5)     # 3-cartridge figure
    for i, (p, q) in enumerate(motor_pts(y)):
        screw(f"motor {name} {i}", (s * (PI1 - 7.0), p, q), (-s, 0, 0), 10)

for s, lab in ((1, "right"), (-1, "left")):
    motor(f"front {lab}", s, Y_MF)
    motor(f"rear {lab}", s, Y_R)
    shaft(f"front motor {lab}", s, 145.0, 182.0, Y_MF)
    bearing(f"front motor {lab} inner", s, PI1, Y_MF)
    bearing(f"front motor {lab} outer", s, PO0, Y_MF)

# ================================================================ front chains, sprockets, tensioners
SHOE_Y, SHOE_SCREW_Z = 75.0, 25.0
CHAIN_BOT = AXLE_Z - SPR_PD / 2 - CHAIN_H / 2       # 29.8, outside of the lower run
for s, lab in ((1, "right"), (-1, "left")):
    for name, y in (("motor", Y_MF), ("axle", Y_F)):
        sp = fuse(xcyl(s * (CHAIN_X - 1.4), s * (CHAIN_X + 1.4), y, AXLE_Z, 33.68 / 2),
                  xcyl(s * (CHAIN_X - 7.5), s * (CHAIN_X + 7.5), y, AXLE_Z, 4.8))
        bought(f"sprocket {lab} {name}", cut(sp, hexbar(-250, 250, y, AXLE_Z)), "REV-41-1339 15 tooth #25 sprocket", "sourced", mass_g=9)
    ends = [(Y_MF, AXLE_Z), (Y_F, AXLE_Z)]
    band = cut(prism(hull([(c, SPR_PD / 2 + CHAIN_H / 2) for c in ends], 48), s * (CHAIN_X - CHAIN_W / 2), s * (CHAIN_X + CHAIN_W / 2)),
               prism(hull([(c, SPR_PD / 2 - CHAIN_H / 2) for c in ends], 48), s * 140, s * 200))
    bought(f"chain {lab}", band, f"REV-41-1365 #25 chain, {LINKS} links", "computed", mass_g=50)
    # shoe under the lower run; raise it up to 5 to tension
    shoe = prism([(SHOE_Y - 14, CHAIN_BOT - 2.5), (SHOE_Y - 9, CHAIN_BOT), (SHOE_Y + 9, CHAIN_BOT), (SHOE_Y + 14, CHAIN_BOT - 2.5),
                  (SHOE_Y + 7, 16.0), (SHOE_Y - 7, 16.0)], s * PI1, s * 174.0)
    def slot(r, x0, x1):
        return [xcyl(s * x0, s * x1, SHOE_Y, SHOE_SCREW_Z, r), xcyl(s * x0, s * x1, SHOE_Y, SHOE_SCREW_Z - 5, r),
                box(s * x0, s * x1, SHOE_Y - r, SHOE_Y + r, SHOE_SCREW_Z - 5, SHOE_SCREW_Z)]
    shoe = cut(shoe, *slot(CLEAR / 2, PI1 - 1, 175), *slot(CBORE_D / 2, 167.0, 175))
    printed(f"chain shoe {lab}", shoe, (0, -90 * s, 0), walls=6, infill=80)
    screw(f"chain shoe {lab}", (s * 167.0, SHOE_Y, SHOE_SCREW_Z), (-s, 0, 0), 10)

# ================================================================ inner plates
# the lap sits BEHIND the middle cross rail: the front plate is full thickness where it leaves the rail
FRONT_Y0, LAP_Y0 = -24.0, -56.0
TONGUE = [(FRONT_Y0 + 0.1, 49), (LAP_Y0, 49), (LAP_Y0, 91), (FRONT_Y0 + 0.1, 91)]
LAP_SCREWS = [(-46.0, 60.0), (-34.0, 80.0)]
END_SCREWS = [(y + d, z) for y in RAILS_Y for d in (-5.0, 5.0) for z in (78.7, 88.7)]      # all four corner holes
CHEEK = [(y, z) for y in (115.0, 150.0, 190.0) for z in (80.0, 98.0)]
FUNNEL = [(146.0, 30.0), (146.0, 60.0)]
F_STAND = [(10.0, 48.0, 5.0), (103.0, 48.0, 6.0)]          # y, z, radius
NOSE = [(192.0, 36.0), (192.0, 60.0)]
R_STAND = [(-195.0, 36.0), (-195.0, 60.0), (-139.0, 36.0), (-139.0, 60.0), (-167.0, 80.0)]
SWITCH_C = (-22.0, 135.0)
SWITCH_SCREWS = [(-22.0, 115.0), (-22.0, 155.0)]
RAMP_HOLE = (-33.0, 126.3)
# pairs of holes for a zip tie on a plate: (y, z, along y?)
REAR_TIES = [(-55.0, 152.0), (-55.0, 195.0), (-10.0, 180.0)]

def tie_holes(s, y, z, x0, x1):
    return [box(s * x0, s * x1, y - 5.0 + d - 1.6, y - 5.0 + d + 1.6, z - 1.0, z + 1.0) for d in (0.0, 10.0)]

def axle_seat(s, y, pocket):
    "Inner plate: flange recess in the 161 face, seat, then the collar pocket (front axle) or motor boss pocket."
    t = [xcyl(s * (PI1 - BRG_REC_T), s * (PI1 + 0.1), y, AXLE_Z, BRG_REC / 2),
         xcyl(s * (PI1 - 5.0), s * PI1, y, AXLE_Z, BRG_SEAT / 2), xcyl(s * (PI0 - 1), s * PI1, y, AXLE_Z, SHAFT_HOLE / 2)]
    if pocket == "collar":
        t.append(xcyl(s * (PI0 - 1), s * 156.0, y, AXLE_Z, 7.0))
    else:
        t.append(xcyl(s * (PI0 - 1), s * (PI0 + 7.0), y, AXLE_Z, BOSS_POCKET / 2))      # 1 over the boss
    return t

def motor_holes(s, y):
    t = []
    for p, q in motor_pts(y):
        t += [xcyl(s * (PI0 - 1), s * (PI1 + 1), p, q, CLEAR / 2), xcyl(s * (PI1 - 7.0), s * (PI1 + 1), p, q, CBORE_D / 2)]
    return t

def side_rail_holes(s, y, washer=False):
    return [xcyl(s * (PI0 - 1), s * (PI1 + 1), y, 95.5, CLEAR / 2), xcyl(s * (PI0 - 1), s * (PI0 + 6), y, 95.5, 4.7 if washer else CBORE_D / 2)]

def front_inner(s):
    body = box(s * PI0, s * PI1, FRONT_Y0, 200.0, 22.0, 91.0)
    adds = [prism(TONGUE, s * PI0, s * 155.0)]
    adds.append(prism([(106.0, 90.0), (197.0, 90.0), (195.0, 106.0), (110.0, 106.0)], s * PI0, s * PI1))
    adds += [prism([(a, 90.0), (a + 2, 103.0), (b - 1.5, 103.0), (b, 90.0)], s * PI0, s * PI1) for a, b in ((20.0, 40.0), (60.0, 104.5))]
    adds.append(prism([(40.0, 69.0), (108.0, 69.0), (104.0, 87.8), (48.0, 87.8)], s * (PI1 - 0.1), s * 176.0) &
                box(s * 150, s * 177, 40.0, 104.6, 60.0, 90.0))
    adds[-1] = adds[-1].solids()[0]
    adds.append(rrect(185.0, 199.0, 28.0, 68.0, s * (PI1 - 0.1), s * PO0, 4.0))                  # nose: carries the outer plate at the axle
    adds += [xcyl(s * (PI1 - 0.1), s * PO0, y, z, r) for y, z, r in F_STAND]
    p = fuse(body, *adds)
    t = axle_seat(s, Y_F, "collar") + axle_seat(s, Y_MF, "motor") + motor_holes(s, Y_MF)
    t.append(zcyl(20.0, AXLE_Z - 6.0, s * 152.0, Y_F, 1.8))                  # 1.5 key to the axle collar's set screw, from below
    for y, z in CHEEK:
        t.append(ins_hole((s * PI1, y, z), (-s, 0, 0), 10.0 - 6.0 + TIP))
        insert(f"cheek {y:.0f} {z:.0f} {'R' if s > 0 else 'L'}", (s * PI1, y, z), (-s, 0, 0))
    for y, z in FUNNEL:
        t.append(ins_hole((s * PI0, y, z), (s, 0, 0), 8.0 - 3.0 + TIP))
        insert(f"funnel {z:.0f} {'R' if s > 0 else 'L'}", (s * PI0, y, z), (s, 0, 0))
    for i, (y, z) in enumerate([(y, z) for y, z, r in F_STAND] + NOSE):
        t.append(ins_hole((s * PO0, y, z), (-s, 0, 0), PO0 - (PO1 - CBORE_H - 10.0) + TIP))
        insert(f"front outer {i} {'R' if s > 0 else 'L'}", (s * PO0, y, z), (-s, 0, 0))
    for y in SIDE_RAIL_Y[3:]:
        t += side_rail_holes(s, y, washer=True)
    for y, z in END_SCREWS:
        if y > -30:
            t += [xcyl(s * (PI0 - 1), s * (PI1 + 1), y, z, CLEAR / 2), xcyl(s * (PI1 - CBORE_H), s * (PI1 + 1), y, z, CBORE_D / 2)]
    if s < 0:
        t.append(box(-170, -140, FRONT_Y0 - 1, -16.0, 10.0, 47.0))             # battery's way out
    for y, z in LAP_SCREWS:
        t.append(ins_hole((s * 155.0, y, z), (-s, 0, 0), 8.0))
        insert(f"lap {z:.0f} {'R' if s > 0 else 'L'}", (s * 155.0, y, z), (-s, 0, 0))
    t.append(ins_hole((s * PI1, SHOE_Y, SHOE_SCREW_Z), (-s, 0, 0), PI1 - (167.0 - 10.0) + TIP))
    insert(f"chain shoe {'R' if s > 0 else 'L'}", (s * PI1, SHOE_Y, SHOE_SCREW_Z), (-s, 0, 0))
    t += [zcyl(60.0, 95.0, s * 169.0, y, 1.7) for y in (88.0, 98.0)]      # tie through the rib (intake motor lead)
    return cut(p, *t)

CAP_Y, CAP_Z = -208.2, (130.0, 185.0)

def rear_inner(s):
    low = box(s * PI0, s * PI1, -215.0, 5.0, 22.0, 106.0)
    up = box(s * 155.0, s * PI1, -215.0, 5.0, 105.9, 210.0)
    bosses = [xcyl(s * 151.0, s * 155.1, y, z, 6.0) for y, z in HUB_SCREWS]
    p = fuse(low, up, *bosses)
    pocket = [box(s * (PI0 - 1), s * (PI1 + 1), FRONT_Y0 - 0.2, 5.1, 21.0, 92.0),                    # the front plate's full part
              box(s * (PI0 - 1), s * 155.1, LAP_Y0 - 0.2, FRONT_Y0, 48.8, 91.2)]                     # and its tongue
    t = pocket + axle_seat(s, Y_R, "motor") + motor_holes(s, Y_R)
    for y in SIDE_RAIL_Y[:3]:
        t += side_rail_holes(s, y)
    for y, z in [q for q in END_SCREWS if q[0] < -30]:
        t += [xcyl(s * (PI0 - 1), s * (PI1 + 1), y, z, CLEAR / 2), xcyl(s * (PI1 - CBORE_H), s * (PI1 + 1), y, z, CBORE_D / 2)]
    for y, z in LAP_SCREWS:
        t += [xcyl(s * (PI0 - 1), s * (PI1 + 1), y, z, CLEAR / 2), xcyl(s * (PI1 - CBORE_H), s * (PI1 + 1), y, z, CBORE_D / 2)]
    for i, (y, z) in enumerate(R_STAND):
        t.append(ins_hole((s * PI1, y, z), (-s, 0, 0), PI1 - (PO1 - CBORE_H - 25.0) + TIP))
        insert(f"rear outer {i} {'R' if s > 0 else 'L'}", (s * PI1, y, z), (-s, 0, 0))
    for i, (y, z) in enumerate(HUB_SCREWS):
        t.append(ins_hole((s * PI1, y, z), (-s, 0, 0), PI1 - (PI1 + 9.6 - 16.0) + TIP))
        insert(f"hub {i} {'R' if s > 0 else 'L'}", (s * PI1, y, z), (-s, 0, 0))
    # windows behind the hub: less plastic, air round the hub's back
    t += [rrect(-186.0, -140.0, 127.5, 191.5, s * 140, s * 170, 8.0), rrect(-126.0, -82.0, 127.5, 191.5, s * 140, s * 170, 8.0)]
    # motor and encoder leads come out just ahead of the hub, above the side rail
    t += [rrect(-60.0, -44.0, z, z + 12.0, s * 140, s * 170, 5.0) for z in (108.0, 126.0)]
    for y, z in REAR_TIES:
        t += tie_holes(s, y, z, 140.0, 170.0)
    t.append(xcyl(s * 154.0, s * 162.0, -140.0, 196.0, 2.15))       # bay roof: its peg
    t.append(xcyl(s * 154.0, s * 162.0, -28.0, 196.0, CLEAR / 2))    # and its one screw, from outside
    for z in CAP_Z:                                                    # hub end cap, screwed to the outer face
        t.append(ins_hole((s * PI1, CAP_Y, z), (-s, 0, 0), 4.5))
        insert(f"hub cap {z:.0f} {'R' if s > 0 else 'L'}", (s * PI1, CAP_Y, z), (-s, 0, 0))
    if s < 0:
        for y in (-75.0, -95.0):                                       # ties the battery's XT30 joint outside the left notch
            t += tie_holes(s, y, 58.0, 140.0, 170.0)
    if s > 0:
        t.append(rrect(-39.0, -5.0, 119.0, 151.0, 140.0, 170.0, 3.0))           # switch terminals
        for i, (y, z) in enumerate(SWITCH_SCREWS):
            t.append(ins_hole((PI1, y, z), (-1, 0, 0), PI1 - (167.5 - 10.0) + TIP))
            insert(f"switch box {i}", (PI1, y, z), (-1, 0, 0))
    else:
        t.append(xcyl(-170, -140, *RAMP_HOLE, 23.0))                            # ramp motor comes out here
        t.append(box(-170, -140, -114.0, -16.0, 10.0, 47.0))                    # battery slides out here
    return cut(p, *t)

for s, lab in ((1, "right"), (-1, "left")):
    printed(f"front inner plate {lab}", front_inner(s), (0, -90 * s, 0), walls=8, infill=90)      # near solid: the side hit load path (100 will not slice)
    printed(f"rear inner plate {lab}", rear_inner(s), (0, 90 * s, 0), walls=4, infill=25)
    for i, (y, z) in enumerate(LAP_SCREWS):
        screw(f"lap {lab} {i}", (s * (PI1 - CBORE_H), y, z), (-s, 0, 0), 8)
    for i, (y, z) in enumerate(END_SCREWS):
        screw(f"rail end {lab} {i}", (s * (PI1 - CBORE_H), y, z), (-s, 0, 0), 16)
        OK.append((f"screw rail end {lab} {i}", "cross rail *", "self-tapped into the extrusion's end hole"))
    for i, y in enumerate(SIDE_RAIL_Y):
        big = y > 0                        # front half: 9 mm washer on the floor of a 9.4 counterbore
        if big:
            bought(f"washer side rail {lab} {i}", cut(xcyl(s * (PI0 + 5.2), s * (PI0 + 6), y, 95.5, 4.5), xcyl(s * 100, s * 200, y, 95.5, 1.6)),
                   "M3 washer 9 mm OD")
        if y > 90:                         # through the rail (drill 3.4 across it), nyloc outside: no slot lips to pull out
            screw(f"side rail {lab} {i}", (s * (PI0 + 6 - 0.8), y, 95.5), (s, 0, 0), 25)
            bought(f"nut side rail {lab} {i}", cut(box(s * 176.0, s * 180.0, y - 2.75, y + 2.75, 92.75, 98.25), xcyl(s * 100, s * 200, y, 95.5, 1.5)),
                   "M3 nyloc nut", mass_g=0.5)
        else:
            screw(f"side rail {lab} {i}", (s * (PI0 + 6 - (0.8 if big else 0.0)), y, 95.5), (s, 0, 0), 10)
            nut(f"side rail {lab} {i}", s * 163.4, y, 95.5, 0)

# ================================================================ outer plates
def outer_axle(s, y):
    "Long bearing from the inner face, carried out into the wheel's recess."
    return [xcyl(s * (PO0 - 0.1), s * (LONG_F + 2.0), y, AXLE_Z, BRG_REC / 2),           # flange passes, stops at 187
            xcyl(s * (LONG_F + 1.9), s * (BOSS_X + 1), y, AXLE_Z, BRG_SEAT / 2)]
def outer_boss(s, y):
    "24 dia under the wheel to 193, then 14.5 inside the circle of the M4 heads to 196."
    return [xcyl(s * (PO1 - 0.1), s * 193.0, y, AXLE_Z, 12.0), xcyl(s * 192.9, s * BOSS_X, y, AXLE_Z, 7.25)]
def outer_screw(s, y, z):
    return [xcyl(s * (PO0 - 1), s * (PO1 + 1), y, z, CLEAR / 2), xcyl(s * (PO1 - CBORE_H), s * (PO1 + 1), y, z, CBORE_D / 2)]

for s, lab in ((1, "right"), (-1, "left")):
    p = rrect(4.0, 199.0, 28.0, 68.0, s * PO0, s * PO1, 6.0)
    p = fuse(p, *outer_boss(s, Y_F))
    t = outer_axle(s, Y_F)
    t += [xcyl(s * (PO0 - 0.1), s * (PO0 + BRG_REC_T), Y_MF, AXLE_Z, BRG_REC / 2),
          xcyl(s * PO0, s * (PO0 + 5.1), Y_MF, AXLE_Z, BRG_SEAT / 2)]          # blind: keeps the motor's shaft in
    for y, z in [(y, z) for y, z, r in F_STAND] + NOSE:
        t += outer_screw(s, y, z)
    t += [rrect(58.0, 92.0, 38.0, 58.0, s * 170, s * 190, 6.0), rrect(116.0, 144.0, 38.0, 58.0, s * 170, s * 190, 6.0)]   # see the chain
    printed(f"front outer plate {lab}", cut(p, *t), (0, -90 * s, 0), walls=5, infill=40)
    for i, (y, z) in enumerate([(y, z) for y, z, r in F_STAND] + NOSE):
        screw(f"front outer {lab} {i}", (s * (PO1 - CBORE_H), y, z), (-s, 0, 0), 10)

    p = rrect(-205.0, -130.0, 28.0, 87.0, s * PO0, s * PO1, 8.0)
    p = fuse(p, *outer_boss(s, Y_R))
    t = outer_axle(s, Y_R)
    for y, z in R_STAND:
        t += outer_screw(s, y, z)
    t += [xcyl(s * (PO0 - 1), s * (PO1 + 1), y, z, 3.5) for y, z in motor_pts(Y_R)]     # key through to the rear motor's screws
    printed(f"rear outer plate {lab}", cut(p, *t), (0, -90 * s, 0), walls=5, infill=40)
    for i, (y, z) in enumerate(R_STAND):
        screw(f"rear outer {lab} {i}", (s * (PO1 - CBORE_H), y, z), (-s, 0, 0), 25)
    for i, y in enumerate((-195.0, -139.0)):
        b = rrect(y - 6, y + 6, 30.0, 66.0, s * PI1, s * PO0, 4.0)
        b = cut(b, *[xcyl(s * 140, s * 190, y, z, CLEAR / 2) for z in (36.0, 60.0)])
        printed(f"rear spacer block {lab} {i}", b, (0, 90 * s, 0), walls=5, infill=60)
    b = cut(xcyl(s * PI1, s * PO0, -167.0, 80.0, 6.0), xcyl(s * 140, s * 190, -167.0, 80.0, CLEAR / 2))
    printed(f"rear spacer top {lab}", b, (0, 90 * s, 0), walls=5, infill=60)

# ================================================================ hubs
HY, HZ = -133.5, 159.0          # 10 further forward than the plates' back end, and 3.5 up off the sign legs
def hub_pt(s, xh, yh, zh):
    "Point of the REV hub's own axes (X across, Y out of the connector face, Z along) on the robot."
    return (s * (PI1 + yh), HY - zh, HZ - s * xh)
def hub_box(s, xh0, xh1, yh0, yh1, zh0, zh1):
    a, b = hub_pt(s, xh0, yh0, zh0), hub_pt(s, xh1, yh1, zh1)
    return box(a[0], b[0], a[1], b[1], a[2], b[2])
for s, lab, part, what in ((1, "right", "REV-31-1595", "control hub"), (-1, "left", "REV-31-1153", "expansion hub")):
    h = hub_box(s, -51.5, 51.5, 0, 29.5, -71.5, 71.5)
    t = [hub_box(s, a * 40.0, a * 53.0, 9.6, 31, b * 59.0, b * 73.0) for a in (-1, 1) for b in (-1, 1)]
    t += [xcyl(s * 150, s * 195, y, z, 1.7) for y, z in HUB_SCREWS]
    bought(what, cut(h, *t), f"{part} REV {what.title()}", "sourced", mass_g=209)
    for i, (y, z) in enumerate(HUB_SCREWS):
        screw(f"hub {lab} {i}", (s * (PI1 + 9.6), y, z), (-s, 0, 0), 16)
    # room the plugs need in front of the connector face (assumed 20 for an XT30 with its bend, 12 for the motor plugs)
    PARTS.append({"name": f"keepout xt30 plugs {lab}", "kind": "field", "solid": hub_box(s, -34, -24, 29.6, 49.5, 54, 68)})
    PARTS.append({"name": f"keepout motor plugs {lab}", "kind": "field", "solid": hub_box(s, -19, 36, 29.6, 41.5, 53, 69)})

# end caps: between a robot backing into us and the hubs' ends and plugs. Plate from the rear plate to the sign frame.
for s, lab in ((1, "right"), (-1, "left")):
    cap = fuse(box(s * PI1, s * 215.4, -215.0, -211.0, 108.0, 207.0), box(s * PI1, s * 165.0, -211.1, -205.3, 118.0, 198.0))
    cap = cut(cap, *[xcyl(s * 150, s * 175, CAP_Y, z, CLEAR / 2) for z in CAP_Z])
    printed(f"hub cap {lab}", cap, (90, 0, 0), walls=5, infill=40)
    for z in CAP_Z:
        screw(f"hub cap {lab} {z:.0f}", (s * 165.0, CAP_Y, z), (-s, 0, 0), 8)

# strip under the rear rail: stops a POLLEN going under, between the rear motors
st = fuse(box(-39.0, 39.0, -215.0, -200.0, RZ0 - 4, RZ0), box(-39.0, 39.0, -215.0, -212.0, 55.0, RZ0 - 3.9))
st = cut(st, *[zcyl(RZ0 - 6, RZ0 + 1, x, -207.5, CLEAR / 2) for x in (-28.0, 28.0)])
printed("rear rail strip", st, (180, 0, 0), walls=4, infill=40)
for i, x in enumerate((-28.0, 28.0)):
    screw(f"strip {i}", (x, -207.5, RZ0 - 4), (0, 0, 1), 8)
    nut(f"strip {i}", x, -207.5, RZ0 + 2.4, 2)

# ================================================================ battery, tray, latch
BX0, BX1, BY0, BY1, BZ0, BZ1 = -130.0, -16.5, -110.0, -19.5, 20.0, 43.0      # sourced REV-31-1302 maximum sizes
bought("battery", box(BX0, BX1, BY0, BY1, BZ0, BZ1), "REV-31-1302 12V slim battery", "sourced", mass_g=567)
LY, LZ = -65.0, 13.0          # latch pivot
def tray():
    x0, x1 = -130.3, -16.3
    floor_ = box(x0, -13.3, -113.0, -16.2, 17.0, BZ0)
    rear = box(x0, -13.3, -113.0, -110.2, 17.0, RZ0)
    front = box(x0, -13.3, -19.3, -16.2, 17.0, RZ0)
    fr = box(x0, -13.3, -110.3, -92.0, RZ0 - 4, RZ0)
    ff = box(x0, -13.3, -16.3, -6.0, RZ0 - 4, RZ0)
    lips = [prism([(-110.3, 43.6), (-106.0, 43.6), (-106.0, 45.0), (-110.3, 47.0)], x0, -13.3),
            prism([(-19.2, 43.6), (-23.5, 43.6), (-23.5, 45.0), (-19.2, 47.0)], x0, -13.3)]
    stop = box(x1, -13.3, -112.0, -17.0, BZ0 - 0.1, 45.0)
    boss = prism_xz([(x0, 7.5), (-124.0, 7.5), (-114.4, 17.1), (x0, 17.1)], LY - 6.5, LY + 6.5)      # sloped: no flat roof
    nib = xcyl(x0 - 0.8, x0 + 0.1, LY, 18.3, 1.0)
    p = fuse(floor_, rear, front, fr, ff, *lips, stop, boss, nib)
    t = [ins_hole((x0, LY, LZ), (1, 0, 0), 10.0 - 6.0 + TIP)]
    for x in (-112.0, -35.0):
        for y in (RAILS_Y[1], RAILS_Y[2]):
            t.append(zcyl(RZ0 - 6, RZ0 + 1, x, y, CLEAR / 2))
        t.append(zcyl(16.0, BZ0 + 1, x, RAILS_Y[1], 3.5))      # screw and driver pass up through the floor
    t += [prism_xz([(a, 46.0), (a + 16, 30.0), (b - 16, 30.0), (b, 46.0), (b - 16, 62.0), (a + 16, 62.0)], -200, 0)
          for a, b in ((-112.0, -76.0), (-68.0, -32.0))]      # pointed windows in both walls
    for x in STRAP_SLOTS:                 # hook-and-loop strap: two slots in each wall and a shallow channel between them
        t += [box(x - 1.5, x + 1.5, -120.0, -5.0, 22.0, 39.0)]
    t += [box(STRAP_SLOTS[0], STRAP_SLOTS[1], -111.5, -110.1, 22.0, 39.0), box(STRAP_SLOTS[0], STRAP_SLOTS[1], -19.4, -18.0, 22.0, 39.0)]
    return cut(p, *t)
STRAP_SLOTS = (-125.0, -117.0)
printed("battery tray", tray(), (0, 90, 0), walls=5, infill=30)
insert("latch", (-130.3, LY, LZ), (1, 0, 0))
for i, (x, y) in enumerate([(x, y) for x in (-112.0, -35.0) for y in (RAILS_Y[1], RAILS_Y[2])]):
    screw(f"tray {i}", (x, y, RZ0 - 4), (0, 0, 1), 8)
    nut(f"tray {i}", x, y, RZ0 + 2.4, 2)
latch = prism([(LY - 6.5, LZ), (LY - 6.5, 38.0), (LY + 6.5, 38.0), (LY + 6.5, LZ)], -136.3, -130.3)
latch = fuse(latch, xcyl(-136.3, -130.3, LY, LZ, 6.5))
latch = cut(latch, xcyl(-140, -120, LY, LZ, CLEAR / 2), xcyl(-131.3, -130.2, LY, 18.3, 1.2))
printed("battery latch", latch, (0, 90, 0), walls=8, infill=90)
screw("latch", (-136.3, LY, LZ), (1, 0, 0), 10)
def strap():
    "Across the outside of the latch: holds the latch shut and the battery in. Ends through the walls' slots."
    zz = (23.0, 38.0)
    bits = [box(-137.5, -136.3, -114.4, -15.0, *zz)]
    for a, b, inner in ((-114.4, -113.2, -110.8), (-16.0, -15.0, -18.7)):
        bits += [box(-137.5, STRAP_SLOTS[0] + 0.5, a, b, *zz), box(STRAP_SLOTS[0] - 0.5, STRAP_SLOTS[0] + 0.5, a, inner, *zz),
                 box(STRAP_SLOTS[0] - 0.5, STRAP_SLOTS[1] + 0.5, inner - 0.4, inner + 0.4, *zz),
                 box(STRAP_SLOTS[1] - 0.5, STRAP_SLOTS[1] + 0.5, a, inner, *zz)]
    return fuse(*bits)
bought("battery strap", strap(), "hook-and-loop strap, 15 wide, about 250 long", mass_g=6)
PARTS.append({"name": "keepout battery way out", "kind": "field", "solid": box(-215.0, -137.0, BY0, BY1, BZ0, BZ1)})

# ================================================================ switch, its box, and the test piece
def switch_hole(x0, x1, y, z, w=27.5):
    return box(x0, x1, y - w / 2, y + w / 2, z - 5.3, z + 5.3)
sy, sz = SWITCH_C
sb = rrect(-43.0, -1.0, 110.0, 160.0, PI1, 172.0, 4.0)
sb = cut(sb, box(PI1 - 1, 169.0, -39.5, -4.5, 121.0, 149.0), switch_hole(168, 173, sy, sz),
         *[t for y, z in SWITCH_SCREWS for t in (xcyl(PI1 - 1, 173, y, z, CLEAR / 2), xcyl(167.5, 173, y, z, CBORE_D / 2))])
# lips to |X| 184 above, below and ahead: the rocker (180.5) sits inside them
sb = fuse(sb, box(171.9, 184.0, -40.0, -2.0, 144.0, 152.0), box(171.9, 184.0, -40.0, -2.0, 119.0, 126.0), box(171.9, 184.0, -6.0, -2.0, 119.0, 152.0))
label = Text("POWER", font_size=7.0).moved(Plane(origin=(183.4, -22.0, 148.0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location)
sb = cut(sb, *[q for f in label.faces() for q in [extrude(f, amount=1.0, dir=(1, 0, 0))]])
printed("switch box", sb, (0, -90, 0), walls=4, infill=40)
for i, (y, z) in enumerate(SWITCH_SCREWS):
    screw(f"switch box {i}", (167.5, y, z), (-1, 0, 0), 10)
sw = fuse(box(172.0, 174.0, sy - 15.1, sy + 15.1, sz - 6.8, sz + 6.8),                       # bezel
          box(173.9, 180.5, sy - 12.4, sy + 12.4, sz - 4.1, sz + 4.1),                       # rocker
          box(152.6, 172.1, sy - 12.9, sy + 12.9, sz - 5.15, sz + 5.15),                     # body
          box(142.4, 152.7, sy - 11.35, sy - 10.55, sz - 3.15, sz + 3.15), box(142.4, 152.7, sy - 0.55, sy + 0.25, sz - 3.15, sz + 3.15))
bought("switch", sw, "REV-31-1387 switch cable", "sourced", mass_g=30)
cp = box(300.0, 303.0, -50.0, 50.0, 110.0, 160.0)
cp = cut(cp, switch_hole(299, 304, -24.0, 135.0, 27.5), switch_hole(299, 304, 24.0, 135.0, 28.5),
         xcyl(299, 304, -44.0, 152.0, 1.5), *[xcyl(299, 304, 40.0 + d, 152.0, 1.5) for d in (0, 5)])   # one dot = 27.5, two = 28.5
printed("fit coupon switch", cp, (0, 90, 0), walls=4, infill=40)

# ================================================================ camera and mount
CA = radians(48.0)
CD = (-cos(CA), sin(CA))        # (y, z) the way it looks
CU = (sin(CA), cos(CA))         # (y, z) its own up
CC = (-181.0, 188.0)          # 7 ahead of the rearmost place it could be: a flat thing hits wheels and rails first
CAM_W, CAM_H, CAM_D = 73.0, 32.0, 30.0       # assumed body without clip: to be measured
def cp_(m, k):
    "(y, z) of a point m along the view and k below the camera's centre."
    return (CC[0] + m * CD[0] - k * CU[0], CC[1] + m * CD[1] - k * CU[1])
def cprism(m0, m1, k0, k1, x0, x1):
    return prism([cp_(m0, k0), cp_(m1, k0), cp_(m1, k1), cp_(m0, k1)], x0, x1)
bought("camera", cprism(-CAM_D / 2, CAM_D / 2, -CAM_H / 2, CAM_H / 2, -CAM_W / 2, CAM_W / 2), "960-000694 Logitech C270, clip removed", "assumed", mass_g=75)
PIVOT, LOCK = (-202.0, 169.0), (-202.0, 155.0)
POST_Y0, POST_Y1 = -206.0, -192.0          # 14 deep, printed lying on its front face so no layer crosses the bending
post = fuse(box(-21.0, 21.0, -215.0, POST_Y1, RZ1, RZ1 + 5.0), box(-10.0, 10.0, POST_Y0, POST_Y1, RZ1 + 4.9, 170.0),
            box(-10.0, 10.0, POST_Y0, POST_Y1, 169.9, 174.0),
            *[prism_xz([(s * 9.9, RZ1 + 4.9), (s * 16.0, RZ1 + 4.9), (s * 9.9, RZ1 + 22.0)], POST_Y0, POST_Y1) for s in (1, -1)])
t = [zcyl(RZ1 - 1, RZ1 + 6, x, -207.5, CLEAR / 2) for x in (-16.0, 16.0)]
t += [zcyl(RZ1 + 4.0, 140.0, x, -207.5, 3.2) for x in (-16.0, 16.0)]
for s in (1, -1):
    for i, q in enumerate((PIVOT, LOCK)):
        t.append(ins_hole((s * 10.0, q[0], q[1]), (-s, 0, 0), 8.0 - 3.8 + TIP))
        insert(f"camera {i} {'R' if s > 0 else 'L'}", (s * 10.0, q[0], q[1]), (-s, 0, 0))
t.append(cprism(-40.0, 40.0, -30.0, CAM_H / 2 + 5.5, -40.0, 40.0))       # top sloped under the cradle floor and its ties
printed("camera post", cut(post, *t), (-90, 0, 0), walls=5, infill=50, qty=1)
for i, x in enumerate((-16.0, 16.0)):
    screw(f"camera post {i}", (x, -207.5, RZ1 + 5.0), (0, 0, -1), 8)
    nut(f"camera post {i}", x, -207.5, RZ1 - 2.4, 2)
# cradle: floor under the camera, stop at its back, two ears on the post. Two zip ties go through the slots and over the camera.
floor_ = cprism(-19.0, 17.0, CAM_H / 2, CAM_H / 2 + 4.0, -45.0, 45.0)
stop = cprism(-19.0, -CAM_D / 2, CAM_H / 2 - 7.0, CAM_H / 2 + 0.1, -45.0, 45.0)
ears = []
for s in (1, -1):
    pts = hull([(PIVOT, 4.5), (LOCK, 4.5), (cp_(-16.0, 22.0), 3.0), (cp_(12.0, 19.0), 1.0)])
    ears.append(prism(pts, s * 10.2, s * 14.0))
cr = fuse(floor_, stop, *ears)
t = [cprism(m - 1.7, m + 1.7, 10.0, 24.0, *sorted((s * 32.0, s * 42.0))) for m in (-7.0, 7.0) for s in (1, -1)]
for s in (1, -1):
    t.append(xcyl(s * 9, s * 16, PIVOT[0], PIVOT[1], CLEAR / 2))
    r = PIVOT[1] - LOCK[1]
    for k in range(-5, 6):          # arc slot: +-5 degrees of tilt
        a = radians(k)
        t.append(xcyl(s * 9, s * 16, PIVOT[0] + r * sin(a), PIVOT[1] - r * cos(a), CLEAR / 2))
printed("camera cradle", cut(cr, *t), (-42, 0, 0), walls=5, infill=40)
for s in (1, -1):
    for i, q in enumerate((PIVOT, LOCK)):
        screw(f"camera {i} {'R' if s > 0 else 'L'}", (s * 14.0, q[0], q[1]), (-s, 0, 0), 8)
for i, m in enumerate((-7.0, 7.0)):
    loop = cprism(m - 1.25, m + 1.25, -CAM_H / 2 - 1.1, CAM_H / 2 + 5.1, -CAM_W / 2 - 1.1, CAM_W / 2 + 1.1)
    loop = cut(loop, cprism(m - 3, m + 3, -CAM_H / 2, CAM_H / 2 + 4.0, -CAM_W / 2, CAM_W / 2))
    bought(f"zip tie camera {i}", loop, "2.5 mm zip tie", mass_g=0.4)
    OK.append((f"zip tie camera {i}", "camera cradle", "through the cradle's slots"))

# ================================================================ signs
SY0, SY1 = -214.5, -38.5
SZ0, SZ1 = 118.0, 192.0
XB0, XB1, XF = 215.5, 219.4, 221.3      # frame back (25 clear of the hub's face), groove floor, panel face; digits end at 222
SEG = {"a": (0, 1, 1, 1), "g": (0, .5, 1, .5), "d": (0, 0, 1, 0), "f": (0, .5, 0, 1), "b": (1, .5, 1, 1), "e": (0, 0, 0, .5), "c": (1, 0, 1, .5)}
DIGIT = ["abcdef", "bc", "abged", "abgcd", "fgbc", "afgcd", "afgedc", "abc", "abcdefg", "abfgcd"]
DW, DH, DS, DG = 24.0, 57.0, 6.5, 7.0       # R403.A: about 57 tall
for s, lab in ((1, "right"), (-1, "left")):
    back = box(s * XB0, s * XB1, SY0, SY1, SZ0, SZ1)
    def side_wall(y, inward):
        return prism_xy([(s * (XB1 - 0.1), y), (s * (XB1 - 0.1), y + inward * 1.9), (s * XF, y + inward * 4.0), (s * XF, y)], SZ0, SZ1)
    bot = prism_xz([(s * (XB1 - 0.1), SZ0), (s * (XB1 - 0.1), SZ0 + 1.9), (s * XF, SZ0 + 4.0), (s * XF, SZ0)], SY0, SY1)
    ridge = ycyl(-136.5, -116.5, s * (XB1 - 1.0), SZ1 - 7.0, 1.5)
    fr = fuse(back, side_wall(SY0, 1), side_wall(SY1, -1), bot, ridge)
    t = [rrect(a, b, 136.0, 180.0, s * 200, s * 230, 8.0) for a, b in ((-156.0, -128.0), (-112.0, -80.0))]
    for y in SIGN_LEGS:
        for z in (129.0, 143.0):
            t.append(ins_hole((s * XB0, y, z), (s, 0, 0), XB1 - XB0))
            insert(f"sign {lab} {y:.0f} {z:.0f}", (s * XB0, y, z), (s, 0, 0))
    printed(f"sign holder {lab}", cut(fr, *t), (0, -90 * s, 0), walls=3, infill=20)
    # panel: slides in from the top; dovetail edges; raised number, printed in a second colour
    y0, y1, z0 = SY0 + 2.1, SY1 - 2.1, SZ0 + 2.1
    pn = prism_xy([(s * (XB1 + 0.1), y0), (s * XF, y0 + 2.0), (s * XF, y1 - 2.0), (s * (XB1 + 0.1), y1)], z0, SZ1)
    under = prism_xz([(s * (XB1 + 0.1), z0), (s * XF, z0 + 2.0), (s * XF, SZ1), (s * (XB1 + 0.1), SZ1)], y0, y1)
    pn = (pn & under).solids()[0]
    pn = cut(pn, ycyl(-137.0, -116.0, s * (XB1 - 1.0), SZ1 - 7.0, 1.65))
    total = len(TEAM_NUMBER) * DW + (len(TEAM_NUMBER) - 1) * DG
    mid, zc = (SY0 + SY1) / 2, (z0 + 2 + SZ1) / 2
    marks = []
    for i, ch in enumerate(TEAM_NUMBER):
        u0 = -total / 2 + i * (DW + DG)
        for seg in DIGIT[int(ch)]:
            a, b, c, d = SEG[seg]
            ua, ub = u0 + a * (DW - DS), u0 + c * (DW - DS) + DS
            va, vb = zc - DH / 2 + b * (DH - DS), zc - DH / 2 + d * (DH - DS) + DS
            marks.append(box(s * (XF - 0.01), s * (XF + 0.7), mid + s * ua, mid + s * ub, va, vb))
    printed(f"sign panel {lab}", fuse(pn, *marks), (0, -90 * s, 0), material="PLA", walls=3, infill=40, qty=2)
    for j, y in enumerate(SIGN_LEGS):
        pts = [(176.0, 92.0), (180.0, 92.0), (180.0, 99.5), (XB0, 99.5), (XB0, 149.0), (XB0 - 7, 149.0), (XB0 - 7, 106.5), (176.0, 106.5)]
        leg = prism_xz([(s * x, z) for x, z in pts], y - 12.0, y + 12.0)
        leg = cut(leg, xcyl(s * 170, s * 185, y, 95.5, CLEAR / 2),
                  *[xcyl(s * 200, s * 220, y, z, CLEAR / 2) for z in (129.0, 143.0)],
                  *[xcyl(s * 200, s * (XB0 - 4.5), y, z, CBORE_D / 2) for z in (129.0, 143.0)])
        printed(f"sign leg {lab} {j}", leg, (90, 0, 0), walls=6, infill=50)
        screw(f"sign leg {lab} {j}", (s * 180.0, y, 95.5), (-s, 0, 0), 8)
        nut(f"sign leg {lab} {j}", s * 173.6, y, 95.5, 0)
        for z in (129.0, 143.0):
            screw(f"sign frame {lab} {j} {z:.0f}", (s * (XB0 - 4.5), y, z), (s, 0, 0), 8)

# ================================================================ bay roofs (side pocket covers)
# Without them a ball falling from above stays in the pocket between the launcher and each rear plate (G407). Sloped 6 degrees:
# it rolls off the back. The inner edge is past the ramp chains' shaft ends (|X| 100), the gap under the smallest ball (67.3).
ROOF_Y0, ROOF_Y1, ROOF_Z0, ROOF_T = -212.0, 103.0, 212.0, 1.6
ROOF_X = 105.0
ROOF_SCREWS = [(-140.0, 196.0), (-28.0, 196.0)]      # rear: a printed peg; front: a screw from the plate's outer face
def roof_z(y):
    return ROOF_Z0 + (y - ROOF_Y0) * 0.1051          # tan 6 degrees
for s, lab in ((1, "right"), (-1, "left")):
    r = prism([(ROOF_Y0, roof_z(ROOF_Y0) - ROOF_T), (ROOF_Y1, roof_z(ROOF_Y1) - ROOF_T), (ROOF_Y1, roof_z(ROOF_Y1)), (ROOF_Y0, roof_z(ROOF_Y0))], s * ROOF_X, s * 161.0)
    tabs = [prism([(y - 8, 188.0), (y + 8, 188.0), (y + 8, roof_z(y + 8) - 1.0), (y - 8, roof_z(y - 8) - 1.0)], s * 151.0, s * 155.0) for y, z in ROOF_SCREWS]
    # solid, no windows: a ball sits in any hole wider than 7 mm. The rib along the inner edge stiffens it.
    rib = prism([(ROOF_Y0, roof_z(ROOF_Y0) - ROOF_T - 5.0), (ROOF_Y1, roof_z(ROOF_Y1) - ROOF_T - 5.0), (ROOF_Y1, roof_z(ROOF_Y1) - 1.0), (ROOF_Y0, roof_z(ROOF_Y0) - 1.0)], s * ROOF_X, s * (ROOF_X + 2.0))
    r = fuse(r, rib)
    t = []
    tabs.append(xcyl(s * 154.9, s * 159.0, *ROOF_SCREWS[0], 2.0))     # peg into the plate
    t.append(ins_hole((s * 155.0, *ROOF_SCREWS[1]), (-s, 0, 0), 4.0))
    insert(f"roof {'R' if s > 0 else 'L'}", (s * 155.0, *ROOF_SCREWS[1]), (-s, 0, 0))
    printed(f"bay roof {lab}", cut(fuse(r, *tabs), *t), (174, 0, 0), walls=3, infill=20)
    screw(f"bay roof {lab}", (s * PI1, *ROOF_SCREWS[1]), (-s, 0, 0), 10)

# ================================================================ cable ties
def rail_tie(name, x, y):
    "Round a cross rail, with room for a cable bundle under it."
    loop = box(x - 1.25, x + 1.25, y - 8.4, y + 8.4, RZ0 - 8.1, RZ1 + 0.8)
    loop = cut(loop, box(x - 3, x + 3, y - 7.6, y + 7.6, RZ0 - 7.0, RZ1))
    bought(f"zip tie rail {name}", loop, "2.5 mm zip tie", mass_g=0.4)
for i, (x, y) in enumerate([(-142.0, RAILS_Y[2]), (8.0, RAILS_Y[2]), (115.0, RAILS_Y[2]),
                            (-120.0, RAILS_Y[0]), (-50.0, RAILS_Y[0]), (50.0, RAILS_Y[0]), (120.0, RAILS_Y[0])]):
    rail_tie(str(i), x, y)
def plate_tie(name, s, y, z, back, front):
    "Through two holes, from behind the plate (|X| = back) round a bundle on its face (|X| = front)."
    a = box(s * (back - 1.0), s * back, y - 6.3, y + 6.3, z - 0.8, z + 0.8)
    legs = [box(s * (back - 1.0), s * (front + 6.0), y + d - 0.5, y + d + 0.5, z - 0.8, z + 0.8) for d in (-5.0, 5.0)]
    top = box(s * (front + 5.0), s * (front + 6.0), y - 5.0, y + 5.0, z - 0.8, z + 0.8)
    bought(f"zip tie plate {name}", fuse(a, top, *legs), "2.5 mm zip tie", mass_g=0.4)
for s, lab in ((1, "right"), (-1, "left")):
    for i, (y, z) in enumerate(REAR_TIES):
        plate_tie(f"{lab} {i}", s, y, z, 155.0, PI1)
for i, y in enumerate((-75.0, -95.0)):
    plate_tie(f"left joint {i}", -1, y, 58.0, PI0, PI1)

# ================================================================ neighbours and allowed contact
PARTS += neighbours(__file__, "launcher", "intake")

OK += [
    ("screw *", "insert *", "thread"),
    ("screw side rail *", "nut side rail *", "thread"),
    ("screw tray *", "nut tray *", "thread"),
    ("screw camera post *", "nut camera post *", "thread"),
    ("screw strip *", "nut strip *", "thread"),
    ("screw sign leg *", "nut sign leg *", "thread"),
    ("chain *", "sprocket *", "chain on teeth"),
    ("battery strap", "keepout battery way out", "undone to slide the battery out"),
]

POSES = {"empty": {}}
