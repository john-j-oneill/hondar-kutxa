#!/usr/bin/env python3
"""
Swervo outreach robot wiring: draws the top-view routing diagram (robot-wiring.svg) and the power
one-line diagram (power.svg), and writes the cable schedule (cables.md) with lengths measured along
the routes below. Edit the CABLES list and run:  python3 make_wiring.py
Coordinates are robot millimetres, origin at the robot's centre, +y toward the front (the face),
+x to the robot's right.
"""
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
S = 1.45                     # px per mm
M = 50                       # margin, px
W_ROBOT = 400
CX, CY = M + W_ROBOT / 2 * S, M + 30 + W_ROBOT / 2 * S

def P(x, y):
    return (CX + x * S, CY - y * S)

# ---- places (mm) ----
# corner passes: the 20 mm square at each module's inner corner, open top to floor
FLc, FRc, BLc, BRc = (-110, 110), (110, 110), (-110, -110), (110, -110)
LT, RT = -126, 126           # side trunks: along each side basket's inner wall, above the battery
FT = 149                     # front basket: between the inner-wall sleds and the face's insides
RRT = -132                   # rear basket: inside of the Control Hub's lid
SERVO_HUB = (-55, 131)
BUS = (52, 131)              # splitters and fuses, hanging under the power panel
PANEL = (52, 128)
CH = (0, -179)
WEBCAM = (0, 182)
EYES = [(-43, 172), (43, 172)]
BROW = (0, 176)
FUSE_L, FUSE_R = (-158, 62), (158, 62)
BATT_L, BATT_R = (-158, -34), (158, -34)
# where each module's cables leave it (motor bundle: motor power, encoder, AS5600; servo: MG995)
MOD = {
    "FL": {"c": (-150, 150), "motor": (-150, 96), "servo": (-96, 150)},
    "FR": {"c": (150, 150), "motor": (150, 96), "servo": (96, 150)},
    "BL": {"c": (-150, -150), "motor": (-96, -150), "servo": (-150, -96)},
    "BR": {"c": (150, -150), "motor": (96, -150), "servo": (150, -96)},
}

def route_front_to_rear(side, start, end, front_y=FT, rear_y=RRT):
    """A run from the front basket to the rear basket down one side trunk."""
    s = -1 if side == "L" else 1
    t = LT if side == "L" else RT
    return [start, (start[0], front_y), (s * 100, front_y), (s * 110, 110), (t, 94), (t, -94), (s * 110, -110), (s * 100, rear_y), (end[0], rear_y), end]

def module_to_rear(name, end):
    m = MOD[name]
    if name in ("BL", "BR"):
        return [m["c"], m["motor"], (m["motor"][0], RRT), (end[0], RRT), end]
    s = -1 if name == "FL" else 1
    t = LT if name == "FL" else RT
    return [m["c"], m["motor"], (t, 94), (t, -94), (s * 110, -110), (s * 100, RRT), (end[0], RRT), end]

def servo_to_front(name, end):
    m = MOD[name]
    if name in ("FL", "FR"):
        return [m["c"], m["servo"], (m["servo"][0], FT), (end[0], FT), end]
    s = -1 if name == "BL" else 1
    t = LT if name == "BL" else RT
    return [m["c"], m["servo"], (t, -94), (t, 94), (s * 110, 110), (s * 100, FT), (end[0], FT), end]

# ---- the cables ----
# id, group, from, to, what, gauge, ends, route, vertical allowance (mm: drops/rises at the ends), min bend radius
POWER, MOTOR, SIGNAL, SERVO, DATA = "power", "motor", "signal", "servo", "data"
COL = {POWER: "#d62728", MOTOR: "#ff7f0e", SIGNAL: "#2ca02c", SERVO: "#1f77b4", DATA: "#9467bd"}
GROUP_NAME = {POWER: "Battery power (red +, black -)", MOTOR: "Motor power", SIGNAL: "Encoder and AS5600 (sensor)",
              SERVO: "Servo (PWM, 3-wire)", DATA: "Data (RS-485, USB)"}

CABLES = []
def bend_for(gauge):
    """Smallest inside bend radius: about 3 x the outside diameter for silicone wire, more for jacketed cable."""
    if "14 AWG" in gauge:
        return "10 mm"
    if "16 AWG" in gauge:
        return "8 mm"
    return "5 mm"

def cable(cid, group, frm, to, what, gauge, ends, route, vert=150, bend=None, note=""):
    bend = bend or bend_for(gauge)
    CABLES.append(dict(id=cid, group=group, frm=frm, to=to, what=what, gauge=gauge, ends=ends, route=route, vert=vert, bend=bend, note=note))

PP30 = "Powerpole (30 A contacts)"
PP15 = "Powerpole (15 A contacts)"
cable("P1", POWER, "Left battery", "Left fuse", "battery lead, 15 A fuse", "battery's own lead", "Powerpole : fused Powerpole pigtail",
      [BATT_L, (BATT_L[0], 40), FUSE_L], vert=60)
cable("P2", POWER, "Right battery", "Right fuse", "battery lead, 15 A fuse", "battery's own lead", "Powerpole : fused Powerpole pigtail",
      [BATT_R, (BATT_R[0], 40), FUSE_R], vert=60)
cable("P3", POWER, "Left fuse", "Battery bus (B1)", "left battery to the bus", "14 AWG pair", PP30 + " both ends",
      [FUSE_L, (LT, 94), FLc, (-100, FT), (BUS[0] - 6, FT), (BUS[0] - 6, BUS[1])])
cable("P4", POWER, "Right fuse", "Battery bus (B1)", "right battery to the bus", "14 AWG pair", PP30 + " both ends",
      [FUSE_R, (RT, 94), FRc, (100, FT), (BUS[0] + 6, FT), (BUS[0] + 6, BUS[1])])
cable("P5", POWER, "Charge port (power panel)", "Battery bus (B1)", "charge / shore power in, 15 A fuse", "14 AWG pair",
      "panel Powerpole pair : fused " + PP30, [PANEL, (PANEL[0] + 18, PANEL[1]), (BUS[0] + 10, BUS[1])], vert=80)
cable("P6", POWER, "Battery bus (B1)", "Power switch", "bus to switch, 20 A main fuse", "14 AWG pair",
      PP30 + " : XT30 (to suit the REV switch)", [BUS, (PANEL[0] - 14, PANEL[1])], vert=80)
cable("P7", POWER, "Power switch", "Switched bus (B2)", "switch to the switched splitter", "14 AWG pair",
      "XT30 : " + PP30, [(PANEL[0] - 14, PANEL[1]), (BUS[0] - 2, BUS[1] + 4)], vert=80)
cable("P8", POWER, "Switched bus (B2)", "Servo Hub", "Servo Hub power", "16 AWG pair", PP30 + " : XT30",
      [BUS, (BUS[0], FT), (SERVO_HUB[0], FT), SERVO_HUB], vert=120)
cable("P9", POWER, "Switched bus (B2)", "Control Hub", "Control Hub power", "14 AWG pair", PP30 + " : XT30",
      route_front_to_rear("R", BUS, (CH[0] + 55, CH[1])), vert=200)
for i, (name, port) in enumerate([("FL", 0), ("FR", 1), ("BL", 2), ("BR", 3)]):
    end = (CH[0] - 52 + 30 * port, CH[1])
    cable("M%d" % (i + 1), MOTOR, name + " drive motor", "Control Hub motor %d" % port, "motor power (stall about 8.5 A, briefly)",
          "16 AWG pair", "motor JST-VH : JST-VH-to-Powerpole adapter : " + PP15 + " extension : Powerpole-to-JST-VH at the hub",
          module_to_rear(name, end), vert=180)
    cable("E%d" % (i + 1), SIGNAL, name + " motor encoder", "Control Hub encoder %d" % port, "quadrature encoder", "26 AWG, 4-wire",
          "JST-PH 4 : JST-PH 4 (REV encoder cable, or an extension)", module_to_rear(name, (end[0] + 4, end[1])), vert=180)
    cable("A%d" % (i + 1), SIGNAL, name + " AS5600", "Control Hub analog %d" % port, "steering angle (0-3.3 V)", "26 AWG, 3 used of 4",
          "AS5600 header (3.3 V, GND, OUT) : JST-PH 4 (3.3 V, GND, signal)", module_to_rear(name, (end[0] + 8, end[1])), vert=120)
for i, (name, ch) in enumerate([("FL", 0), ("FR", 1), ("BL", 2), ("BR", 3)]):
    cable("S%d" % (i + 1), SERVO, name + " steering servo (MG995)", "Servo Hub channel %d" % ch, "steering servo, 6 V (stall about 2.5 A)",
          "22 AWG servo extension", "servo 3-pin : servo 3-pin", servo_to_front(name, (SERVO_HUB[0] - 10 + 4 * ch, SERVO_HUB[1])), vert=150)
cable("S5", SERVO, "Left eye SG90", "Servo Hub channel 4", "eye", "servo lead (+ extension)", "servo 3-pin : servo 3-pin",
      [EYES[0], (EYES[0][0], FT), (SERVO_HUB[0] + 8, FT), (SERVO_HUB[0] + 8, SERVO_HUB[1])], vert=60)
cable("S6", SERVO, "Right eye SG90", "Servo Hub channel 5", "eye", "servo lead + extension", "servo 3-pin : servo 3-pin",
      [EYES[1], (EYES[1][0], FT), (SERVO_HUB[0] + 10, FT), (SERVO_HUB[0] + 10, SERVO_HUB[1])], vert=60)
cable("S7", SERVO, "Eyebrow SG90", "Control Hub servo 0 (5 V)", "eyebrows", "26 AWG servo extension", "servo 3-pin : servo 3-pin",
      route_front_to_rear("R", BROW, (CH[0] + 40, CH[1])), vert=150)
cable("D1", DATA, "Control Hub RS-485", "Servo Hub RS-485", "Servo Hub link", "JST-PH 3", "JST-PH 3 : JST-PH 3 (REV RS-485 cable)",
      route_front_to_rear("L", SERVO_HUB, (CH[0] - 64, CH[1])), vert=150)
cable("D2", DATA, "Webcam (C920)", "Control Hub USB", "camera", "the webcam's own USB lead (about 1.5 m)", "USB-A : Control Hub USB",
      route_front_to_rear("L", WEBCAM, (CH[0] - 70, CH[1])), vert=150, bend="25 mm (about 6 x its OD)",
      note="coil the spare in the rear basket (hook-and-loop), loops 50 mm or more across")

def length(route):
    return sum(math.dist(a, b) for a, b in zip(route, route[1:]))

def order_len(c):
    raw = length(c["route"]) + c["vert"] + 50                    # + 50 mm slack
    return int(math.ceil(raw / 50.0) * 50)

# ---- top view ----
def rect(x0, y0, x1, y1, **kw):
    (ax, ay), (bx, by) = P(x0, y1), P(x1, y0)
    attrs = " ".join('%s="%s"' % (k.replace("_", "-"), v) for k, v in kw.items())
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" %s/>' % (ax, ay, bx - ax, by - ay, attrs)

def text(x, y, s, size=11, anchor="middle", **kw):
    px, py = P(x, y)
    attrs = " ".join('%s="%s"' % (k.replace("_", "-"), v) for k, v in kw.items())
    return '<text x="%.1f" y="%.1f" font-size="%s" text-anchor="%s" %s>%s</text>' % (px, py, size, anchor, attrs, s)

def poly(route, colour, w=2.0, dash=None, off=(0, 0)):
    pts = " ".join("%.1f,%.1f" % P(x + off[0], y + off[1]) for x, y in route)
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" opacity="0.9"%s/>' % (pts, colour, w, d)

def top_view():
    out = []
    width = int(CX + W_ROBOT / 2 * S + 380)
    height = int(CY + W_ROBOT / 2 * S + M + 10)
    out.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" font-family="Helvetica, Arial, sans-serif">' % (width, height))
    out.append('<rect width="100%" height="100%" fill="white"/>')
    out.append('<text x="%d" y="28" font-size="18" font-weight="bold">Swervo outreach robot: wiring, top view</text>' % M)
    out.append('<text x="%d" y="46" font-size="11" fill="#555">Front (the face) at the top. Cables drawn side by side are tied in one bundle. Lengths and ends: cables.md</text>' % M)
    # robot outline, baskets, modules
    out.append(rect(-200, -200, 200, 200, fill="#f7f7f7", stroke="#333", stroke_width=2))
    for (x0, y0, x1, y1, lab) in [(-94, 120, 94, 200, "FRONT basket"), (-94, -200, 94, -120, "REAR basket"),
                                 (-200, -94, -120, 94, "LEFT basket"), (120, -94, 200, 94, "RIGHT basket")]:
        out.append(rect(x0, y0, x1, y1, fill="#fff", stroke="#888", stroke_width=1.2))
    out.append(text(0, 196 - 4, "FRONT basket: the face", 10, fill="#888"))
    out.append(text(0, -196 + 2, "REAR basket", 10, fill="#888"))
    out.append(text(-196, 0, "LEFT basket", 10, fill="#888", transform="rotate(-90 %.1f %.1f)" % P(-196, 0)))
    out.append(text(196, 0, "RIGHT basket", 10, fill="#888", transform="rotate(90 %.1f %.1f)" % P(196, 0)))
    for name, m in MOD.items():
        sx = -1 if name[1] == "L" else 1
        sy = 1 if name[0] == "F" else -1
        out.append(rect(min(sx * 100, sx * 200), min(sy * 100, sy * 200), max(sx * 100, sx * 200), max(sy * 100, sy * 200),
                        fill="#e8eef7", stroke="#5577aa", stroke_width=1.2))
        out.append(rect(min(sx * 100, sx * 120), min(sy * 100, sy * 120), max(sx * 100, sx * 120), max(sy * 100, sy * 120),
                        fill="#fff", stroke="#5577aa", stroke_dasharray="3,2"))
        out.append(text(m["c"][0], m["c"][1] - 4, name + " module", 11, fill="#335"))
    out.append(text(-110, 128, "corner pass", 8, fill="#5577aa"))
    # contents
    out.append(rect(BATT_L[0] - 32, -88, BATT_L[0] + 32, 20, fill="#fde2e2", stroke="#c33"))
    out.append(text(BATT_L[0], -40, "Bioenno 6 Ah", 10, transform="rotate(-90 %.1f %.1f)" % P(BATT_L[0], -40)))
    out.append(rect(BATT_R[0] - 32, -88, BATT_R[0] + 32, 20, fill="#fde2e2", stroke="#c33"))
    out.append(text(BATT_R[0], -40, "Bioenno 6 Ah", 10, transform="rotate(90 %.1f %.1f)" % P(BATT_R[0], -40)))
    for f, lab in [(FUSE_L, "F1 15 A"), (FUSE_R, "F2 15 A")]:
        out.append(rect(f[0] - 9, f[1] - 6, f[0] + 9, f[1] + 6, fill="#fff3c4", stroke="#b80"))
        out.append(text(f[0], f[1] - 16, lab, 9))
    out.append(rect(-71.5, -197, 71.5, -161, fill="#e5e5e5", stroke="#444"))
    out.append(text(0, -184, "Control Hub (on the outer wall, lid in)", 10))
    out.append(rect(SERVO_HUB[0] - 24, 121, SERVO_HUB[0] + 24, 142, fill="#e5e5e5", stroke="#444"))
    out.append(text(SERVO_HUB[0], 129, "Servo Hub", 10))
    out.append(rect(PANEL[0] - 33, 121, PANEL[0] + 33, 139, fill="#fff3c4", stroke="#b80"))
    out.append(text(PANEL[0], 128, "power panel", 9))
    # the face: a strip along the front basket's outer wall; the webcam just behind it
    out.append(rect(-87, 192, 87, 197, fill="#ddd", stroke="#888"))
    out.append(rect(-47.5, 161, 47.5, 191, fill="none", stroke="#888", stroke_dasharray="4,2"))
    out.append(text(0, 172, "webcam (low, behind the eyes)", 8.5, fill="#666"))
    # callouts in the open middle of the robot
    def callout(at, tx, ty, lines):
        ax, ay = P(*at)
        bx, by = P(tx, ty)
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#999" stroke-width="0.8"/>' % (ax, ay, bx, by + 4))
        for i, l in enumerate(lines):
            out.append(text(tx, ty - i * 11 / S, l, 10, fill="#333"))
    callout((PANEL[0], 121), 55, 92, ["Power panel (front basket, inner wall, rails 5-7):",
                                      "REV switch + charge / shore port.",
                                      "Bus B1, B2 and fuses F3, F4 hang under it."])
    callout((SERVO_HUB[0], 121), -55, 52, ["Servo Hub (rails 1-3):", "4 steering servos + 2 eyes"])
    callout((-60, 192), -60, 20, ["Face strip: eyes, eyebrows (outer wall)"])
    callout((0, -161), 0, -70, ["Control Hub: 4 motors, 4 encoders,", "4 AS5600 (analog), eyebrow servo,", "webcam USB, RS-485 to the Servo Hub"])
    out.append(text(0, 0, "FRONT is up", 12, fill="#999"))
    # cables
    offs = {}
    for c in CABLES:
        g = c["group"]
        k = offs.setdefault(g, 0)
        offs[g] = k + 1
        o = {POWER: 0, MOTOR: 2.5, SIGNAL: -2.5, SERVO: 5, DATA: -5}[g] + (k % 4) * 0.6
        out.append(poly(c["route"], COL[g], 2.4 if g == POWER else 1.6, None, (o, o)))
    # labels on the trunks
    out.append(text(LT + 14, 30, "left trunk", 10, fill="#333", transform="rotate(-90 %.1f %.1f)" % P(LT + 14, 30)))
    out.append(text(RT - 14, 30, "right trunk", 10, fill="#333", transform="rotate(90 %.1f %.1f)" % P(RT - 14, 30)))
    # legend and trunk contents
    lx = CX + W_ROBOT / 2 * S + 30
    ly = CY - W_ROBOT / 2 * S
    out.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="bold">Key</text>' % (lx, ly))
    for i, g in enumerate([POWER, MOTOR, SIGNAL, SERVO, DATA]):
        y = ly + 20 + i * 18
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (lx, y - 4, lx + 28, y - 4, COL[g]))
        out.append('<text x="%.1f" y="%.1f" font-size="11">%s</text>' % (lx + 36, y, GROUP_NAME[g]))
    def in_trunk(c, side):
        t = LT if side == "L" else RT
        return any(abs(x - t) < 0.1 and abs(y) < 95 for x, y in c["route"])
    y = ly + 130
    for side, lab in [("L", "Left trunk (left basket, above the battery)"), ("R", "Right trunk (right basket, above the battery)")]:
        ids = [c["id"] for c in CABLES if in_trunk(c, side)]
        out.append('<text x="%.1f" y="%.1f" font-size="12" font-weight="bold">%s</text>' % (lx, y, lab))
        y += 16
        out.append('<text x="%.1f" y="%.1f" font-size="11">%s</text>' % (lx, y, ", ".join(ids)))
        y += 24
    notes = ["Trunks run along each side basket's inner wall,",
             "between 100 and 116 mm up, tied through the",
             "zip-tie slot pairs (2.5 mm ties) every 25.6 mm.",
             "Between baskets they turn through the open",
             "20 mm corner square of each module (corner pass).",
             "Bundle each module's motor, encoder and AS5600",
             "cables together from the module to the hub.",
             "Separate motor power from the sensor and data",
             "cables by the width of the bundle where you can.",
             "",
             "Expansion Hub: not needed (the Control Hub has",
             "the 4 motor, 4 encoder and 4 analog ports);",
             "two hubs face to face leave no room for plugs."]
    for n in notes:
        out.append('<text x="%.1f" y="%.1f" font-size="11" fill="#333">%s</text>' % (lx, y, n))
        y += 15
    out.append("</svg>")
    return "\n".join(out)

# ---- power one-line ----
def power_view():
    W, H = 980, 430
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" font-family="Helvetica, Arial, sans-serif">' % (W, H),
         '<rect width="100%" height="100%" fill="white"/>',
         '<text x="20" y="28" font-size="18" font-weight="bold">Swervo outreach robot: power one-line</text>',
         '<text x="20" y="46" font-size="11" fill="#555">Red: battery side (always live). Orange: switched. Fuses are inline ATC/ATO blade holders with Powerpole ends.</text>']
    def box(x, y, w, h, lab, sub="", fill="#f4f4f4"):
        o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="%s" stroke="#333"/>' % (x, y, w, h, fill))
        o.append('<text x="%d" y="%d" font-size="12" text-anchor="middle" font-weight="bold">%s</text>' % (x + w / 2, y + h / 2 - (3 if sub else -4), lab))
        if sub:
            o.append('<text x="%d" y="%d" font-size="10" text-anchor="middle" fill="#444">%s</text>' % (x + w / 2, y + h / 2 + 12, sub))
    def line(pts, col="#d62728", w=3, lab=None, lpos=None):
        o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (" ".join("%d,%d" % p for p in pts), col, w))
        if lab:
            o.append('<text x="%d" y="%d" font-size="10" fill="#333">%s</text>' % (lpos[0], lpos[1], lab))
    def fuse(x, y, lab):
        o.append('<rect x="%d" y="%d" width="34" height="16" rx="3" fill="#fff3c4" stroke="#b80"/>' % (x - 17, y - 8))
        o.append('<text x="%d" y="%d" font-size="10" text-anchor="middle">%s</text>' % (x, y + 4, lab))
    box(20, 80, 150, 50, "Left Bioenno 6 Ah", "12 A cont., 24 A 2 s", "#fde2e2")
    box(20, 180, 150, 50, "Right Bioenno 6 Ah", "12 A cont., 24 A 2 s", "#fde2e2")
    box(20, 300, 150, 50, "Charge / shore port", "panel Powerpole pair", "#fff3c4")
    box(330, 170, 120, 70, "Bus B1", "Powerpole 4-way", "#fde2e2")
    box(520, 180, 110, 50, "REV switch", "XT30, power panel", "#fff3c4")
    box(700, 170, 120, 70, "Bus B2", "Powerpole 3-way", "#ffe8cc")
    box(850, 80, 120, 50, "Servo Hub", "XT30, 6 V servos", "#e5e5e5")
    box(850, 280, 120, 50, "Control Hub", "XT30, own fuse", "#e5e5e5")
    line([(170, 105), (250, 105), (250, 190), (330, 190)], lab="P1, P3: 14 AWG", lpos=(256, 98))
    fuse(215, 105, "F1 15A")
    line([(170, 205), (330, 205)], lab="P2, P4: 14 AWG", lpos=(256, 198))
    fuse(215, 205, "F2 15A")
    line([(170, 325), (250, 325), (250, 222), (330, 222)], lab="P5: 14 AWG", lpos=(256, 318))
    fuse(215, 325, "F3 15A")
    line([(450, 205), (520, 205)], lab="P6", lpos=(470, 198))
    fuse(487, 220, "F4 20A")
    line([(630, 205), (700, 205)], col="#ff7f0e", lab="P7", lpos=(650, 198))
    line([(820, 190), (835, 190), (835, 105), (850, 105)], col="#ff7f0e", lab="P8 16 AWG", lpos=(760, 140))
    line([(820, 222), (835, 222), (835, 305), (850, 305)], col="#ff7f0e", lab="P9 14 AWG", lpos=(760, 270))
    o.append('<text x="700" y="160" font-size="10" fill="#555">3rd leg: spare (lights, etc.)</text>')
    notes = ["Charging: switch OFF; a 14.6 V LiFePO4 charger (6 A max) in the charge port charges both packs through F1-F3.",
             "Shore power: switch ON with a regulated 13.6 V supply (10 A or more) in the charge port: it runs the robot and floats the packs.",
             "Never drive with the 14.6 V charger plugged in: the hubs' absolute maximum is 15 V.",
             "Before the two packs first meet on the bus, charge each one full on its own (their own DC jacks), so they start level."]
    for i, n in enumerate(notes):
        o.append('<text x="20" y="%d" font-size="11" fill="#333">%s</text>' % (378 + i * 14, n))
    o.append("</svg>")
    return "\n".join(o)

def cable_table():
    rows = ["| ID | From | To | What | Wire | Ends | Order length | Min bend radius |", "|---|---|---|---|---|---|---|---|"]
    for c in CABLES:
        rows.append("| %s | %s | %s | %s%s | %s | %s | %d mm | %s |" % (c["id"], c["frm"], c["to"], c["what"],
                    ("; " + c["note"]) if c["note"] else "", c["gauge"], c["ends"], order_len(c), c["bend"]))
    return "\n".join(rows) + "\n"

if __name__ == "__main__":
    open(os.path.join(HERE, "robot-wiring.svg"), "w").write(top_view())
    open(os.path.join(HERE, "power.svg"), "w").write(power_view())
    open(os.path.join(HERE, "cables.md"), "w").write(
        "<!-- Generated by make_wiring.py: edit that and rerun, not this file. -->\n\n"
        "# Swervo outreach robot: cable schedule\n\n"
        "Order lengths are measured along the routes in robot-wiring.svg, plus the rises and drops at each end\n"
        "and 50 mm of slack, rounded up to 50 mm. Check each against the robot before crimping.\n\n" + cable_table())
    print("wrote robot-wiring.svg, power.svg, cables.md")
