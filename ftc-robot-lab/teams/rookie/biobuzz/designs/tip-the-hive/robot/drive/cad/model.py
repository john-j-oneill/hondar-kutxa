"""Drive base, power and signs of tip-the-hive. mm, X right, Y forward, Z up, Z=0 on the TILES."""
from math import cos, sin, sqrt, pi, radians
from build123d import *
from robot import neighbours

# ---- fits (assumed; the intake's coupon tests them)
CL_SCREW = 3.4                  # M3 clearance
CB_D = 6.4                      # M3 head counterbore
INS_D, INS_OD, INS_L = 4.0, 4.6, 4.0   # heat-set insert: hole, outside, length
INS_DEEP = 6.4                  # insert hole depth: an M3x12 tip ends 6 past the face
HEX, CL_HEX = 5.0, 0.15         # hex shaft across flats (sourced), added to bores
GRUB_PILOT = 2.7                # M3 grub cuts its own thread in PETG
BRG_BORE, FL_D, FL_T = 9.2, 13.0, 2.0  # REV-41-1326: 9 seat, flange 13 x 2 (sourced: drawing)
TYRE_SQZ = 0.25                 # TPU tyre stretched on the rim, per side

# ---- positions (interfaces.md)
SP_IN, SP_OUT = 157.6, 167.6    # intake side plates
AX_R = (-155.0, 45.0)           # driven axle (y, z); 10 forward of stage 4 to shorten the tail
AX_F = (95.0, 45.0)             # omni axle
RAIL_IN = 150.0                 # rail inner face = motor face
MOT_L = 110.0                   # motor with 4:1 + 5:1 (sourced)
WHEEL_R = 45.0
WHEEL_X = (171.0, 195.0)
BRG_R = 175.4                   # outer face of the rear bearing, inside the wheel to cut the shaft overhang
OMNI_X = (172.0, 187.0)
BEAM_Z = (60.0, 70.0)           # cross beams; the battery sits on top
BEAM_R_Y = (-130.0, -114.0)     # rear beam, forward of the drive motors (widened in the middle for the strap)
BEAM_F_Y = (-60.0, -48.0)
BAR_Y, BAR_Z = (-179.0, -176.0), (30.0, 38.0)    # bar behind the motors that keeps balls out from under the tail
SW_Y, SW_Z = -130.0, 135.0      # switch centre, in the left rear side plate
SW_W, SW_H = 28.5, 10.6         # its snap-in hole (sourced: bracket STEP; product page says 27.5: try the coupon)
SW_WALL = 3.0                   # wall it snaps into = the inner 3 of the plate
MOTOR_HOLES = ((8.0, 13.86), (-8.0, -13.86))    # diagonal pair on the 32 circle (sourced: drawing)
BATT = (45.25, -158.0, -44.5, 70.0, 93.0)   # half width, y0, y1, z0, z1 (size sourced)
HUB = (-151.6, -122.0, -46.0, 97.0, 107.0, 210.0)   # x0 x1 y0 y1 z0 z1 (size sourced)
TEAM_NUMBER = "00000"           # not given yet: change and reprint the signs


def cyl(p0, d, r, h):
    d = Vector(*d).normalized()
    return Solid.make_cylinder(r, h, Plane(origin=Vector(*p0), z_dir=d))


def xcyl(x0, x1, p, r):
    a, b = sorted((x0, x1))
    return cyl((a, p[0], p[1]), (1, 0, 0), r, b - a)


def box(x0, x1, y0, y1, z0, z1):
    (x0, x1), (y0, y1), (z0, z1) = sorted((x0, x1)), sorted((y0, y1)), sorted((z0, z1))
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane(origin=(x0, y0, z0)))


def prism(pts, x0, x1):
    a, b = sorted((x0, x1))
    w = Wire.make_polygon([Vector(a, y, z) for y, z in pts], close=True)
    return Solid.extrude(Face(w), Vector(b - a, 0, 0))


def hexx(x0, x1, p, af=HEX):
    """Hex bar along X with flats facing +/-Z."""
    r = af / sqrt(3)
    return prism([(p[0] + r * cos(radians(60 * i)), p[1] + r * sin(radians(60 * i))) for i in range(6)], x0, x1)


def cone_x(x0, x1, p, r0, r1):
    """Cone along X, radius r0 at x0 and r1 at x1."""
    return Solid.make_cone(r0, r1, abs(x1 - x0), Plane(origin=(x0, p[0], p[1]), z_dir=(1 if x1 > x0 else -1, 0, 0)))


def one(s):
    ss = s.solids()
    return max(ss, key=lambda q: q.volume) if len(ss) > 1 else ss[0]


parts, hardware, CUTS, no = {}, [], [], [0]


def printed(name, solid, up, material="PETG", walls=3, infill=20, soft=False):
    parts[name] = {"name": name, "kind": "printed", "solid": one(solid), "material": material, "up": up,
                   "walls": walls, "infill": infill, "qty": 1}
    if soft:
        parts[name]["soft"] = True


def bought(name, solid, part, basis="assumed", **kw):
    hardware.append({"name": name, "kind": "bought", "solid": one(solid), "part": part, "basis": basis, **kw})


def take(name, tool):
    """Cut my own part, or ask for a cut in an intake part."""
    if name.startswith("intake:"):
        CUTS.append((name, tool, "for the drive"))
    else:
        parts[name]["solid"] = one(parts[name]["solid"] - tool)


def screw(label, under, d, length, thru=(), cb=0.0, cone=False):
    """M3 socket head. under = underside of the head, d = drive direction, cb = how deep that sits below the face."""
    no[0] += 1
    d, u = Vector(*d).normalized(), Vector(*under)
    face = u - d * (cb - 1.05 + 0 if cone else cb)
    for name in thru:
        h = cyl(tuple(face - d * 0.1), tuple(d), CL_SCREW / 2, cb + length + 0.1)
        if cone:        # 45 degree seat, so a counterbore on the bed face needs no support
            h = h + cyl(tuple(face - d * 0.5), tuple(d), CB_D / 2, cb - 1.5 + 0.5)
            h = h + Solid.make_cone(CB_D / 2, CL_SCREW / 2, 1.5, Plane(origin=face + d * (cb - 1.5), z_dir=d))
        elif cb:
            h = h + cyl(tuple(face - d * 0.5), tuple(d), CB_D / 2, cb + 0.5)
        take(name, one(h))
    s = cyl(tuple(u), tuple(d), 1.5, length) + cyl(tuple(u - d * 3.0), tuple(d), 2.75, 3.0)
    bought(f"screw {no[0]:02d} M3x{length} {label}", s, f"ebay-168480201567 M3x{length} socket head")


def insert(name, face, d, depth=INS_DEEP):
    no[0] += 1
    d, f = Vector(*d).normalized(), Vector(*face)
    take(name, cyl(tuple(f - d * 0.1), tuple(d), INS_D / 2, depth + 0.1))
    s = cyl(tuple(f), tuple(d), INS_OD / 2, INS_L) - cyl(tuple(f), tuple(d), 1.5, INS_L)
    bought(f"insert {no[0]:02d} in {name}", s, "walmart-14560424380 M3 heat-set insert")


def grub(label, at, p, up):
    """M3x4 grub bearing on a shaft flat; up = +1 from above, -1 from below."""
    bought(f"grub screw {label}", cyl((at, p[0], p[1] + up * HEX / 2), (0, 0, up), 1.5, 4.0), "M3x4 grub screw (to choose)")


def bearing(name, x_in, x_out, p):
    """REV-41-1326, flange at the x_out end."""
    s = 1 if x_out > x_in else -1
    b = xcyl(x_in, x_out, p, 4.5) + xcyl(x_out - s * FL_T, x_out, p, FL_D / 2)
    bought(name, b - hexx(min(x_in, x_out) - 1, max(x_in, x_out) + 1, p, HEX + 0.02),
           "REV-41-1326 5 mm hex through bore bearing, short", "sourced")


def collar(name, x0, x1, p, sx, up):
    """Shaft collar, all four alike."""
    xm = (x0 + x1) / 2
    c = xcyl(x0, x1, p, 6.5) - hexx(min(x0, x1) - 1, max(x0, x1) + 1, p, HEX + CL_HEX)
    c = c - cyl((xm, p[0], p[1]), (0, 0, up), GRUB_PILOT / 2, 7)
    printed(name, c, (0, -90 * sx, 0), "PETG", 4, 60)
    grub(name, xm, p, up)


def label(name, text, at, normal, x_dir, size=6.0):
    pl = Plane(origin=Vector(*at), x_dir=Vector(*x_dir), z_dir=Vector(*normal))
    cut = extrude(pl * Text(text, font_size=size, font_style=FontStyle.BOLD), amount=-0.6, dir=Vector(*normal))
    for c in cut.solids():
        v0 = parts[name]["solid"].volume
        take(name, c)
        assert v0 - parts[name]["solid"].volume > 0.02, (name, text)


SIDES = ((-1, "left"), (1, "right"))

# ======================= 1. rails, driven axle =======================
for sx, nm in SIDES:
    X = lambda x: sx * x
    rail = f"{nm} drive rail"
    y, z = AX_R
    r = prism([(-182, 20), (-30, 20), (-30, 48), (-44, 76), (-90, 76), (-96, 90), (-182, 90)], X(RAIL_IN), X(SP_IN))
    r = r + xcyl(X(SP_IN - 0.1), X(SP_OUT), AX_R, 12.0) + xcyl(X(SP_OUT - 0.1), X(BRG_R), AX_R, 10.5)
    # motor nose, then a 45 degree cone down to the bearing (no support); the collar turns inside it
    r = r - xcyl(X(RAIL_IN - 1), X(156.2), AX_R, 11.2) - cone_x(X(156.2), X(162.8), AX_R, 11.2, 4.6)
    r = r - xcyl(X(162.0), X(BRG_R + 1), AX_R, BRG_BORE / 2) - xcyl(X(BRG_R - FL_T), X(BRG_R + 1), AX_R, FL_D / 2 + 0.1)
    r = r - box(X(156.4), X(160.4), y - 1.8, y + 1.8, 19, z - 3)       # hex key to the collar, from below
    r = r - box(X(RAIL_IN - 1), X(SP_IN + 1), -108, -68, 32, 62)       # lighter
    r = r - xcyl(X(RAIL_IN - 1), X(SP_IN + 1), (-128.0, 80.0), 2.5)    # cable tie, matches the side plate
    for y0, y1 in (BEAM_R_Y, BEAM_F_Y):                                # the beams slide through; the side plates trap them
        r = r - box(X(RAIL_IN - 1), X(SP_IN + 1), y0 - 0.2, y1 + 0.2, BEAM_Z[0] - 0.2, BEAM_Z[1] + 0.2)
    r = r - box(X(RAIL_IN - 1), X(RAIL_IN + 3.2), BAR_Y[0] - 0.2, BAR_Y[1] + 0.2, BAR_Z[0] - 0.2, BAR_Z[1] + 0.2)
    printed(rail, r, (0, -90 * sx, 0), "PETG", 3, 20)
    label(rail, nm[0].upper(), (X(SP_IN), -60, 30), (sx, 0, 0), (0, sx, 0), 10)

    mot = prism([(y + 38 / sqrt(3) * cos(radians(60 * i + 30)), z + 38 / sqrt(3) * sin(radians(60 * i + 30))) for i in range(6)], X(RAIL_IN - MOT_L), X(RAIL_IN))
    mot = mot + xcyl(X(RAIL_IN - 0.1), X(RAIL_IN + 6), AX_R, 11.0)
    mot = mot - hexx(X(143.8), X(RAIL_IN + 7), AX_R, HEX + 0.02)
    for dy, dz in MOTOR_HOLES:          # face holes (sourced: drawing), 7 deep
        mot = mot - xcyl(X(RAIL_IN - 7), X(RAIL_IN + 1), (y + dy, z + dz), 1.5)
    bought(f"{nm} drive motor", mot, "REV-41-1600 with 4:1 + 5:1 cartridges", "sourced", mass_g=400)
    for dy, dz in MOTOR_HOLES:
        screw("motor", (X(153.6), y + dy, z + dz), (-sx, 0, 0), 8, [rail], cb=4.0)
    # the upper motor screw sits at the side plate's lower edge: notch it so the key gets in
    take(f"intake: {nm} side plate rear", xcyl(X(SP_IN - 1), X(SP_OUT + 1), (y + MOTOR_HOLES[0][0], z + MOTOR_HOLES[0][1]), 3.4))

    bought(f"{nm} drive shaft", hexx(X(146), X(195), AX_R),
           "REV-41-1347 5 mm hex shaft 75 mm (in the REV-41-1600 box), cut to 49", "sourced")
    collar(f"{nm} rear collar", X(156.2), X(160.6), AX_R, sx, -1)
    bearing(f"{nm} rear bearing", X(BRG_R - 5), X(BRG_R), AX_R)

    # wheel: PETG hub (web on the outer face, long boss reaching in) and TPU tyre
    x0, x1 = WHEEL_X
    rim = xcyl(X(x0), X(x1), AX_R, 38.0) - xcyl(X(x0 - 1), X(x1 + 1), AX_R, 34.5)
    bead = cone_x(X(181), X(182), AX_R, 38.0, 39.0) + xcyl(X(182), X(184), AX_R, 39.0) + cone_x(X(184), X(185), AX_R, 39.0, 38.0)
    bead = bead - xcyl(X(175), X(190), AX_R, 37.9)
    web = xcyl(X(x1 - 3), X(x1), AX_R, 35.0)
    for k in range(5):
        a = radians(72 * k + 18)
        web = web - xcyl(X(x1 - 4), X(x1 + 1), (y + 22 * cos(a), z + 22 * sin(a)), 9.5)
    hub = rim + bead + web + xcyl(X(BRG_R + 1.1), X(x1), AX_R, 9.5)
    hub = hub - hexx(X(x0 - 1), X(x1 + 2), AX_R, HEX + CL_HEX)
    gx = X(189.0)
    hub = hub - cyl((gx, y, z), (0, 0, 1), GRUB_PILOT / 2, 11) - cyl((gx, y, z + 25), (0, 0, 1), 2.0, 25)
    printed(f"{nm} drive hub", hub, (0, 90 * sx, 0), "PETG", 4, 25)
    tyre = xcyl(X(x0), X(x1), AX_R, WHEEL_R) - xcyl(X(x0 - 1), X(x1 + 1), AX_R, 38.0 - TYRE_SQZ)
    groove = cone_x(X(180.5), X(182), AX_R, 37.5, 39.0) + xcyl(X(182), X(184), AX_R, 39.0) + cone_x(X(184), X(185.5), AX_R, 39.0, 37.5)
    tyre = tyre - groove - cyl((gx, y, z + 25), (0, 0, 1), 2.0, 25)
    if sx > 0:
        right_tyre = one(tyre)
    grub(f"{nm} drive hub", gx, AX_R, 1)
# the two tyres are the same part: the left one is the right one mirrored
for sx, nm in SIDES:
    printed(f"{nm} drive wheel", right_tyre if sx > 0 else mirror(right_tyre, Plane.YZ), (0, -90 * sx, 0), "TPU", 3, 15, soft=True)

# ======================= 2. omni axles =======================
for sx, nm in SIDES:
    X = lambda x: sx * x
    block = f"{nm} front block"
    y, z = AX_F
    b = box(X(151.6), X(SP_IN), 85, 134, 20, 62) + xcyl(X(137), X(151.7), AX_F, 10.0)
    b = b - xcyl(X(136), X(SP_IN + 1), AX_F, 3.3) - xcyl(X(136), X(142.2), AX_F, BRG_BORE / 2) - xcyl(X(136), X(137 + FL_T), AX_F, FL_D / 2 + 0.1)
    printed(block, b, (0, 90 * sx, 0), "PETG", 4, 25)
    for sy in (113, 127):       # into the intake's bench foot inserts
        screw("block", (X(151.6), sy, 33), (sx, 0, 0), 12, [block])
    plate = f"intake: {nm} side plate front"
    take(plate, xcyl(X(SP_IN - 1), X(SP_OUT + 1), AX_F, BRG_BORE / 2))
    take(plate, xcyl(X(SP_OUT - FL_T), X(SP_OUT + 1), AX_F, FL_D / 2 + 0.1))
    bearing(f"{nm} front inner bearing", X(142), X(137), AX_F)
    bearing(f"{nm} front outer bearing", X(162.6), X(SP_OUT), AX_F)
    bought(f"{nm} omni shaft", hexx(X(132), X(192), AX_F),
           "REV-41-1349 5 mm hex shaft 135 mm, cut to 60", "sourced", uses=0.5)
    collar(f"{nm} front collar", X(132.4), X(136.8), AX_F, sx, -1)
    printed(f"{nm} omni spacer", xcyl(X(167.8), X(171.8), AX_F, 4.5) - hexx(X(166), X(173), AX_F, HEX + CL_HEX), (0, -90 * sx, 0), "PETG", 3, 40)
    om = xcyl(X(OMNI_X[0]), X(OMNI_X[1]), AX_F, WHEEL_R) - hexx(X(171), X(189), AX_F, HEX + 0.02)
    bought(f"{nm} omni wheel", om, "REV-41-1190 90 mm omni wheel", "sourced")
    collar(f"{nm} omni collar", X(187.2), X(191.6), AX_F, sx, -1)

# rails to the side plates: D1 into the foot inserts, D3 through the plate into the rail
for sx, nm in SIDES:
    rail = f"{nm} drive rail"
    for sy in (-52, -38):
        screw("rail low", (sx * 151.6, sy, 33), (sx, 0, 0), 12, [rail], cb=1.6)
    for sy in (-160, -105):
        screw("rail high", (sx * (SP_OUT - 4 + 1.05), sy, 80), (-sx, 0, 0), 12, [f"intake: {nm} side plate rear"], cb=4.0, cone=True)
        insert(rail, (sx * SP_IN, sy, 80), (-sx, 0, 0))

# ======================= 3. cross beams, battery =======================
L = SP_IN - 0.2
rb = box(-L, L, *BEAM_R_Y, *BEAM_Z) + box(-60, 60, -138.0, -129.9, *BEAM_Z)
# tongue back to a lip behind the battery: it can't slide out until lifted, and the strap stops that
rb = rb + box(-28, 28, -161.3, -137.9, *BEAM_Z) + box(-28, 28, -161.3, -158.3, BEAM_Z[1] - 0.1, 76.0)
for x in (-46.9, 46.9):     # strap slots, 6.5 of beam left each side
    rb = rb - box(x - 1.0, x + 1.0, -131.5, -120.5, 55, 75)
for x in (-130, -90, 90):   # cable tie holes
    rb = rb - cyl((x, -122, 55), (0, 0, 1), 2.0, 20)
printed("rear beam", rb, (0, 0, 45), "PETG", 3, 20)
fb = box(-L, L, *BEAM_F_Y, *BEAM_Z) + box(-50, 50, -48.1, -41.0, *BEAM_Z) + box(-25, 25, BATT[2], -41.0, 69.9, 80.0)
for x in (-47.0, 47.0):     # side guides
    fb = fb + box(x - 1.5, x + 1.5, BEAM_F_Y[0], -41.0, 69.9, 76.0)
printed("front beam", fb, (0, 0, 45), "PETG", 3, 20)
BL = RAIL_IN + 3.0
printed("tail bar", box(-BL, BL, *BAR_Y, *BAR_Z), (0, 0, 45), "PETG", 3, 20)

h = BATT
bought("battery", box(-h[0], h[0], h[1], h[2], h[3], h[4]), "REV-31-1302 12V slim battery", "sourced")
strap = box(-47.6, 47.6, -131.0, -121.0, 58.8, 94.2) - box(-46.2, 46.2, -140, -110, 60, 93)
bought("battery strap", strap, "hook-and-loop strap 10 mm (to choose)", mass_g=5, soft=True)

# ======================= 4. hub and tray =======================
TX = (-SP_IN, -151.6)
Y0, Y1 = HUB[2], HUB[3]
pieces = [(Y0 - 4, Y1 + 3.2, 101, 113), (Y0, Y1, 200, 212), (Y0, Y0 + 12, 101, 212), (Y1 - 12, Y1, 101, 212),
          (-70, Y0 + 1, 134, 148), (-47, -33, 81, 102), (63, 77, 83, 102)]
tray = None
for y0, y1, z0, z1 in pieces:
    q = box(*TX, y0, y1, z0, z1)
    tray = q if tray is None else tray + q
for y0 in (Y0, Y1 - 10):        # the hub rests on two tongues
    tray = tray + box(-151.7, -140, y0, y0 + 10, 103, HUB[4])
tray = tray + box(-151.7, -140, Y0 - 3.2, Y0 - 0.2, 103, 115) + box(-151.7, -140, Y1 + 0.2, Y1 + 3.2, 103, 115)    # end stops


def tie_ring(y, wide, back, inner):
    return box(back, -120.8, y - wide / 2, y + wide / 2, 105.8, 211.2) - box(inner, HUB[1], y - 10, y + 10, HUB[4], HUB[5])


for y in (-25.0, 72.0):
    tray = tray - tie_ring(y, 5.6, -153.2, -151.6)
for y in (-64, -55):            # motor and intake leads
    tray = tray - box(-160, -150, y - 1.6, y + 1.6, 136, 139)
printed("hub tray", tray, (0, -90, 0), "PETG", 3, 20)
ch = box(HUB[0], HUB[1], Y0, Y1, HUB[4], HUB[5])
for hy in (-38.5, 89.5):        # its four 3.4 holes (sourced: STEP), not used: ties are quicker
    for hz in (114.5, 202.5):
        ch = ch - xcyl(HUB[0] - 1, HUB[1] + 1, (hy, hz), 1.7)
bought("control hub", ch, "REV-31-1595 Control Hub", "sourced")
for i, y in enumerate((-25.0, 72.0)):
    bought(f"hub tie {i + 1}", tie_ring(y, 4.8, -152.8, -151.6), "cable tie 4.8 mm (to choose)", mass_g=2)
for sy, sz, plate in ((-62, 140, "rear"), (-40, 88, "rear"), (70, 90, "front")):
    screw("tray", (-151.6, sy, sz), (-1, 0, 0), 12, ["hub tray"])
    insert(f"intake: left side plate {plate}", (-SP_IN, sy, sz), (-1, 0, 0))

# ======================= 5. switch: snaps into the left rear side plate =======================
plate = "intake: left side plate rear"
face = -(SP_IN + SW_WALL)       # bezel seat, recessed so the rocker hardly stands out
take(plate, box(-SP_OUT - 1, face, SW_Y - 15.6, SW_Y + 15.6, SW_Z - 7.4, SW_Z + 7.4))
take(plate, box(-SP_IN + 1, face - 0.1, SW_Y - SW_W / 2, SW_Y + SW_W / 2, SW_Z - SW_H / 2, SW_Z + SW_H / 2))


def yz(x0, x1, w, hh, dy=0.0):
    return box(x0, x1, SW_Y + dy - w / 2, SW_Y + dy + w / 2, SW_Z - hh / 2, SW_Z + hh / 2)


sw = yz(face - 2.0, face, 30.2, 13.6) + yz(face - 8.5, face - 1.9, 24.8, 8.2) + yz(face - 0.1, face + 19.4, 25.8, 10.3)
for dy in (-10.95, -0.15):      # blade terminals
    sw = sw + yz(face + 19.3, face + 29.6, 0.8, 6.3, dy)
sw = sw + (yz(face + SW_WALL, face + SW_WALL + 2.0, 32.4, 6.0))      # side clips, sprung out behind the wall
bought("main switch", sw, "REV-31-1387 switch cable and bracket", "sourced", mass_g=40)

# ======================= 6. signs =======================
DW, DH, DT, GAP = 27.0, 57.0, 8.0, 7.0      # digit width, height (sourced: interfaces), stroke, space
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abfgcd"}
for sx, nm in SIDES:
    s = box(sx * SP_OUT, sx * 169.6, -76, 102, 127, 205)
    for y in (-55, 60):
        s = s + box(sx * SP_OUT, sx * 169.6, y - 7, y + 7, 93 if y < 0 else 85, 127.2)
    total = len(TEAM_NUMBER) * DW + (len(TEAM_NUMBER) - 1) * GAP
    for i, ch in enumerate(TEAM_NUMBER):
        u0 = -total / 2 + i * (DW + GAP)
        bars = {"a": (0, DW, DH - DT, DH), "g": (0, DW, DH / 2 - DT / 2, DH / 2 + DT / 2), "d": (0, DW, 0, DT),
                "f": (0, DT, DH / 2, DH), "b": (DW - DT, DW, DH / 2, DH), "e": (0, DT, 0, DH / 2), "c": (DW - DT, DW, 0, DH / 2)}
        for k in SEG[ch]:
            a0, a1, b0, b1 = bars[k]       # u runs to the reader's right: toward sx * Y
            s = s + box(sx * 169.5, sx * 170.4, 13 + sx * (u0 + a0), 13 + sx * (u0 + a1), 142 + b0, 142 + b1)
    name = f"{nm} sign"
    printed(name, s, (0, -90 * sx, 0), "PETG", 2, 15)
    for sy, sz in ((-55, 100), (60, 92)):
        screw("sign", (sx * 169.6, sy, sz), (-sx, 0, 0), 8, [name])
        insert(f"intake: {nm} side plate {'rear' if sy < 0 else 'front'}", (sx * SP_OUT, sy, sz), (-sx, 0, 0))

# ======================= 7. cable ties for the leads, switch fit coupon =======================
ties = [(x, -122.0, 65.0, "z") for x in (-130, -90, 90)] + [(sx * 153.8, -128.0, 80.0, "x") for sx in (-1, 1)]
ties += [(-154.6, y, 137.5, "x") for y in (-64, -55)] + [(sx * 162.6, -128.0, 100.0, "x") for sx in (-1, 1)] + [(-95.0, -20.0, 87.0, "z")]
for i, (x, y, z, axis) in enumerate(ties):
    t = box(x - 1.2, x + 1.2, y - 0.6, y + 0.6, z - 5, z + 5) if axis == "z" else box(x - (3.0 if abs(x) < 157 else 3.8), x + (3.0 if abs(x) < 157 else 3.8), y - 1.2, y + 1.2, z - 0.6, z + 0.6)
    bought(f"lead tie {i + 1}", t, "cable tie 2.5 mm (to choose)", mass_g=0.5, soft=True)

cp = box(-330, -250, -20, 30, 0, SW_WALL)
for y0, w in ((-7.0, 28.5), (13.0, 27.5)):
    cp = cp - box(-290 - w / 2, -290 + w / 2, y0 - SW_H / 2, y0 + SW_H / 2, -1, SW_WALL + 1)
printed("fit coupon switch", cp, (0, 0, 0), "PETG", 3, 20)
parts["fit coupon switch"]["poses"] = ["fit coupon"]
for text, y0 in (("28.5", -7.0), ("27.5", 13.0)):
    label("fit coupon switch", text, (-318, y0, SW_WALL), (0, 0, 1), (1, 0, 0), 7)

PARTS = list(parts.values()) + hardware + neighbours(__file__, "intake", "launcher", cuts=CUTS)
POSES = {"rest": {}, "fit coupon": {}}
OK = [("insert * in *", "*drive rail", "heat-set insert melted into its hole"),
      ("insert * in intake: *", "intake: *", "heat-set insert melted into its hole"),
      ("* drive wheel", "* drive hub", "TPU tyre stretched on the rim"),
      ("grub screw * collar", "* collar", "grub cuts its thread in the collar"),
      ("grub screw * drive hub", "* drive hub", "grub cuts its thread in the hub")]
