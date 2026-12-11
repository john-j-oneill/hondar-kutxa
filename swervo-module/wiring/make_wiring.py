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
RING = 114                   # the cable ring: along the middle-side faces of the baskets' inner walls (at +-120),
                             # tied through the walls' zip-tie slots, 100-116 mm up
# The e-deck: a shelf on the middle side of the rear basket's inner wall (robot x -78..92, y -120..-21).
SERVO_HUB = (-50, -69)       # on the deck, its long side out from the wall
BOARD = (37, -79)            # interface board, 100 x 70: RJ45s along its front edge (y -44), hub plugs along its back
BOARD_FRONT, BOARD_BACK, BOARD_LEFT, BOARD_RIGHT = -44, -114, -13, 87
DECK_X0, DECK_X1, DECK_Y1 = -78, 92, -21
FACE_JACK = (-38, 117)       # the face's keystone, in the front basket's inner wall, between rails 2 and 3
BUS = (30, -40)              # splitters and fuses, hanging under the deck's front edge
PANEL = (12, -32)            # the power switch, in the deck (the charge port beside it)
PORT = (55, -32)
CH = (0, -179)
WEBCAM = (0, 182)
EYES = [(-43, 172), (43, 172)]
BROW = (0, 176)
FUSE_L, FUSE_R = (-158, 62), (158, 62)
BATT_L, BATT_R = (-158, -34), (158, -34)
# Each module's connector block (2 x 2 Powerpoles + RJ45 keystone), in its cut-away inner corner, sticking
# out into the middle along one basket's inner wall (the module's motor-side face: the modules turn by 90
# degrees round the robot). Module centre, block centre, and where its harness joins the ring.
MOD = {
    "FL": {"c": (-150, 150), "block": (-109, 88), "ring": (-RING, 76)},
    "FR": {"c": (150, 150), "block": (88, 109), "ring": (76, RING)},
    "BR": {"c": (150, -150), "block": (109, -88), "ring": (RING, -76)},
    "BL": {"c": (-150, -150), "block": (-88, -109), "ring": (-76, -RING)},
}

def ring_pos(p):
    """Distance round the ring, counter-clockwise (looking down) from its front-right corner."""
    x, y = p
    R = RING
    if abs(y - R) < 1e-6:
        return R - x
    if abs(x + R) < 1e-6:
        return 2 * R + (R - y)
    if abs(y + R) < 1e-6:
        return 4 * R + (x + R)
    return 6 * R + (y + R)

def ring_path(a, b):
    """The shorter way round the ring from a to b (both on it)."""
    R = RING
    corners = [(R, R), (-R, R), (-R, -R), (R, -R)]
    per = 8 * R
    pa, pb = ring_pos(a), ring_pos(b)
    fwd = (pb - pa) % per
    if fwd <= per / 2:
        cs = sorted([c for c in corners if 0 < (ring_pos(c) - pa) % per < fwd], key=lambda c: (ring_pos(c) - pa) % per)
    else:
        back = (pa - pb) % per
        cs = sorted([c for c in corners if 0 < (pa - ring_pos(c)) % per < back], key=lambda c: (pa - ring_pos(c)) % per)
    return [a] + cs + [b]

def dev(point, x=None):
    """From the ring, over a basket's inner wall, to a device in it (x: where along the basket to cross)."""
    if abs(point[1]) > 100:
        x = point[0] if x is None else x
        s_ = 1 if point[1] > 0 else -1
        return [(x, s_ * RING), (x, s_ * 124), point]
    y = point[1] if x is None else x
    s_ = 1 if point[0] > 0 else -1
    return [(s_ * RING, y), (s_ * 124, y), point]

def via(a, b):
    """Route a (ending on the ring) then round the ring to route b (starting on it)."""
    return a[:-1] + ring_path(a[-1], b[0]) + b[1:]

def from_block(name):
    m = MOD[name]
    return [m["block"], m["ring"]]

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
rev = lambda r: list(reversed(r))
def rr(x):
    """Down from the rear side of the ring onto the deck."""
    return (x, -RING)

cable("P1", POWER, "Left battery", "Left fuse", "battery lead, 15 A fuse", "battery's own lead", "Powerpole : fused Powerpole pigtail",
      [BATT_L, (BATT_L[0], 40), FUSE_L], vert=60)
cable("P2", POWER, "Right battery", "Right fuse", "battery lead, 15 A fuse", "battery's own lead", "Powerpole : fused Powerpole pigtail",
      [BATT_R, (BATT_R[0], 40), FUSE_R], vert=60)
cable("P3", POWER, "Left fuse", "Battery bus (B1, under the deck)", "left battery to the bus", "14 AWG pair", PP30 + " both ends",
      via(rev(dev(FUSE_L)), [rr(BUS[0] - 6), (BUS[0] - 6, BUS[1])]), vert=160)
cable("P4", POWER, "Right fuse", "Battery bus (B1, under the deck)", "right battery to the bus", "14 AWG pair", PP30 + " both ends",
      via(rev(dev(FUSE_R)), [rr(BUS[0] + 6), (BUS[0] + 6, BUS[1])]), vert=160)
cable("P5", POWER, "Charge port (deck)", "Battery bus (B1)", "charge / shore power in, 15 A fuse", "14 AWG pair",
      "panel Powerpole pair : fused " + PP30, [PORT, (PORT[0], BUS[1]), (BUS[0] + 10, BUS[1])], vert=80)
cable("P6", POWER, "Battery bus (B1)", "Power switch (deck)", "bus to switch, 20 A main fuse", "14 AWG pair",
      PP30 + " : XT30 (to suit the REV switch)", [BUS, PANEL], vert=80)
cable("P7", POWER, "Power switch", "Switched bus (B2, under the deck)", "switch to the switched splitter", "14 AWG pair",
      "XT30 : " + PP30, [PANEL, (BUS[0] - 2, BUS[1] - 4)], vert=80)
cable("P9", POWER, "Switched bus (B2)", "Control Hub", "Control Hub power (over the rear wall)", "14 AWG pair", PP30 + " : XT30",
      [BUS, (BUS[0] + 20, BUS[1]), (BUS[0] + 20, -124), (CH[0] + 55, CH[1])], vert=150)
cable("P8", POWER, "Control Hub (2nd XT30)", "Servo Hub", "Servo Hub power, daisy-chained through the Control Hub", "16 AWG pair",
      "XT30 : Servo Hub power terminals", [(CH[0] - 40, CH[1]), (CH[0] - 40, -124), (SERVO_HUB[0] + 20, SERVO_HUB[1])], vert=100)
jack_x = {"FL": BOARD_LEFT + 10, "FR": BOARD_LEFT + 28, "BL": BOARD_LEFT + 46, "BR": BOARD_LEFT + 64, "FACE": BOARD_LEFT + 82}
for i, (name, port) in enumerate([("FL", 0), ("FR", 1), ("BL", 2), ("BR", 3)]):
    hx = CH[0] - 52 + 30 * port
    blk = from_block(name)
    cable("M%d" % (i + 1), MOTOR, name + " block: motor pair", "Control Hub motor %d" % port, "motor power (stall about 8.5 A, briefly)",
          "16 AWG pair", PP15 + " (red, black; in the 2 x 2 block) : Powerpole-to-JST-VH adapter at the hub",
          via(blk, dev((hx, CH[1]))), vert=120)
    jx = jack_x[name]
    cable("N%d" % (i + 1), SIGNAL, name + " block: RJ45", "Interface board J%d" % (i + 1),
          "encoder, AS5600 and steering servo PWM (a whole patch cable, nothing cut)",
          "Ethernet patch cable (stranded, booted)", "RJ45 : RJ45",
          via(blk, [rr(jx), (jx, DECK_Y1 - 6), (jx, BOARD_FRONT)]), vert=120)
    cable("V%d" % (i + 1), SERVO, name + " block: servo pair", "Interface board P%d" % (i + 1),
          "steering servo power, 6 V (stall about 2.5 A), from Servo Hub channel %d through the board" % port,
          "20 AWG pair", PP15 + " (white 6 V, blue GND; in the 2 x 2 block) : Powerpole pigtail on the board",
          via(from_block(name), [rr(BOARD_RIGHT - 4 - 6 * i), (BOARD_RIGHT - 4 - 6 * i, -95 + 8 * i), (BOARD_RIGHT, -95 + 8 * i)]), vert=120)
    cable("H%d" % (i + 1), SIGNAL, "Interface board E%d" % (i + 1), "Control Hub encoder %d" % port, "encoder (over the rear wall)", "26 AWG, 4-wire",
          "JST-PH 4 : JST-PH 4", [(BOARD_LEFT + 10 + 10 * i, BOARD_BACK), (BOARD_LEFT + 10 + 10 * i, -124), (hx + 4, CH[1])], vert=150)
    if i % 2 == 0:
      cable("H%d" % (i // 2 + 5), SIGNAL, "Interface board A%d" % (i // 2 + 1), "Control Hub analog port %d-%d" % (port, port + 1), "two AS5600s (over the rear wall)", "26 AWG, 4-wire",
          "JST-PH 4 : JST-PH 4", [(BOARD_LEFT + 50 + 10 * i, BOARD_BACK), (BOARD_LEFT + 50 + 10 * i, -124), (hx + 8, CH[1])], vert=150)
for ch in range(6):
    cable("K%d" % (ch + 1), SERVO, "Servo Hub channel %d" % ch, "Interface board S%d" % (ch + 1), "servo channel to the board", "servo extension, 22 AWG",
          "servo 3-pin : servo 3-pin", [(SERVO_HUB[0] + 24, SERVO_HUB[1] - 20 + 8 * ch), (BOARD_LEFT, BOARD[1] - 20 + 8 * ch)], vert=40)
cable("F1", SERVO, "Interface board J5", "Face keystone (front basket inner wall)",
      "the face's servos: 3 x power, 3 x GND, eye PWM, eyebrow PWM", "Ethernet patch cable (stranded, booted)", "RJ45 : RJ45",
      via([(jack_x["FACE"], BOARD_FRONT), (jack_x["FACE"], DECK_Y1 - 6), rr(jack_x["FACE"])], [(FACE_JACK[0], RING), FACE_JACK]), vert=120)
cable("F2", SERVO, "Face keystone", "Eye SG90s and eyebrow SG90", "inside the face: each servo its own power and GND pair; both eyes on one PWM",
      "the servos' own leads (+ 22 AWG extensions)", "keystone punch-down : three servo 3-pin plugs",
      [FACE_JACK, (FACE_JACK[0], 146), (EYES[0][0], 146), EYES[0]], vert=60)
cable("D1", DATA, "Control Hub RS-485", "Servo Hub RS-485", "Servo Hub link (over the rear wall)", "JST-PH 3", "JST-PH 3 : JST-PH 3 (REV RS-485 cable)",
      [(CH[0] - 64, CH[1]), (CH[0] - 64, -124), (SERVO_HUB[0] + 10, SERVO_HUB[1] - 40)], vert=120)
cable("D2", DATA, "Webcam (C920)", "Control Hub USB", "camera", "the webcam's own USB lead (about 1.5 m)", "USB-A : Control Hub USB",
      via(rev(dev(WEBCAM, -10)), dev((CH[0] - 70, CH[1]))), vert=150, bend="25 mm (about 6 x its OD)",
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
    for name, m in MOD.items():
        bx, by = m["block"]
        horiz = abs(by) > abs(bx)
        w, h = (20, 20) if True else (20, 20)
        out.append(rect(bx - 10, by - 10, bx + 10, by + 10, fill="#cfe8cf", stroke="#373", stroke_width=1.2))
        out.append(text(bx, by - 2.5, "block", 8, fill="#373"))
    # contents
    out.append(rect(BATT_L[0] - 32, -88, BATT_L[0] + 32, 20, fill="#fde2e2", stroke="#c33"))
    out.append(text(BATT_L[0], -40, "Bioenno 6 Ah", 10, transform="rotate(-90 %.1f %.1f)" % P(BATT_L[0], -40)))
    out.append(rect(BATT_R[0] - 32, -88, BATT_R[0] + 32, 20, fill="#fde2e2", stroke="#c33"))
    out.append(text(BATT_R[0], -40, "Bioenno 6 Ah", 10, transform="rotate(90 %.1f %.1f)" % P(BATT_R[0], -40)))
    for f, lab in [(FUSE_L, "F1 15 A"), (FUSE_R, "F2 15 A")]:
        out.append(rect(f[0] - 9, f[1] - 6, f[0] + 9, f[1] + 6, fill="#fff3c4", stroke="#b80"))
        out.append(text(f[0], f[1] - 16, lab, 9))
    out.append(rect(-71.5, -197, 71.5, -161, fill="#e5e5e5", stroke="#444"))
    out.append(text(0, -176, "(on the outer wall, lid in)", 8))
    fx, fy = FACE_JACK
    out.append(rect(fx - 8, 112, fx + 8, 122, fill="#cfe8cf", stroke="#373"))
    # the e-deck and what's on it
    out.append(rect(DECK_X0, -120, DECK_X1, DECK_Y1, fill="#f3efe2", stroke="#a98", stroke_width=1.2))
    out.append(rect(SERVO_HUB[0] - 23.8, -112.3, SERVO_HUB[0] + 23.8, -26.6, fill="#e5e5e5", stroke="#444"))
    out.append(text(SERVO_HUB[0], -60, "Servo Hub", 9))
    out.append(rect(BOARD_LEFT, BOARD_BACK, BOARD_RIGHT, BOARD_FRONT, fill="#cfe8cf", stroke="#373"))
    out.append(text(BOARD[0], BOARD[1] + 4, "interface board", 9))
    out.append(rect(PANEL[0] - 15, PANEL[1] - 7, PANEL[0] + 15, PANEL[1] + 7, fill="#fff3c4", stroke="#b80"))
    out.append(text(PANEL[0], PANEL[1] - 2, "switch", 8))
    out.append(rect(PORT[0] - 6, PORT[1] - 10, PORT[0] + 6, PORT[1] + 10, fill="#fff3c4", stroke="#b80"))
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
    callout((PANEL[0], DECK_Y1), 30, 2, ["E-deck (middle side of the rear wall): Servo Hub,",
                                          "interface board, switch, charge port;",
                                          "bus B1, B2 and fuses F3, F4 hang under it."])
    callout((FACE_JACK[0], 112), -55, 52, ["Face keystone: the eyes and eyebrows'", "patch cable from the Servo Hub"])
    callout((-60, 192), -60, 30, ["Face strip: eyes, eyebrows (outer wall)"])
    out.append(text(0, -186, "Control Hub", 9))
    out.append(text(0, 0, "FRONT is up", 12, fill="#999"))
    # cables
    offs = {}
    for c in CABLES:
        g = c["group"]
        k = offs.setdefault(g, 0)
        offs[g] = k + 1
        o = {POWER: 0, MOTOR: 2.5, SIGNAL: -2.5, SERVO: 5, DATA: -5}[g] + (k % 4) * 0.6
        out.append(poly(c["route"], COL[g], 2.4 if g == POWER else 1.6, None, (o, o)))
    out.append(text(-RING + 14, 30, "cable ring", 10, fill="#333", transform="rotate(-90 %.1f %.1f)" % P(-RING + 14, 30)))
    # legend and trunk contents
    lx = CX + W_ROBOT / 2 * S + 30
    ly = CY - W_ROBOT / 2 * S
    out.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="bold">Key</text>' % (lx, ly))
    for i, g in enumerate([POWER, MOTOR, SIGNAL, SERVO, DATA]):
        y = ly + 20 + i * 18
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (lx, y - 4, lx + 28, y - 4, COL[g]))
        out.append('<text x="%.1f" y="%.1f" font-size="11">%s</text>' % (lx + 36, y, GROUP_NAME[g]))
    def on_side(c, side):
        R = RING
        test = {"L": lambda x, y: abs(x + R) < 0.1, "R": lambda x, y: abs(x - R) < 0.1,
                "F": lambda x, y: abs(y - R) < 0.1, "B": lambda x, y: abs(y + R) < 0.1}[side]
        pts = c["route"]
        return any(test(*p) and test(*q) for p, q in zip(pts, pts[1:]))
    y = ly + 130
    for side, lab in [("F", "Ring, front side"), ("L", "Ring, left side"), ("R", "Ring, right side"), ("B", "Ring, rear side")]:
        ids = [c["id"] for c in CABLES if on_side(c, side)]
        out.append('<text x="%.1f" y="%.1f" font-size="12" font-weight="bold">%s</text>' % (lx, y, lab))
        y += 15
        out.append('<text x="%.1f" y="%.1f" font-size="11">%s</text>' % (lx, y, ", ".join(ids) or "-"))
        y += 20
    notes = ["The ring runs round the robot's open middle,",
             "against the middle-side faces of the baskets'",
             "inner walls, 100-116 mm up, tied through the",
             "walls' zip-tie slot pairs (2.5 mm ties).",
             "Cables leave it only to go over a basket's inner",
             "wall to their device.",
             "Each module's harness starts at its connector",
             "block (green): a 2 x 2 Powerpole block (motor,",
             "servo power) and a patch cable (encoder, AS5600,",
             "servo PWM). Unplug both to swap a module.",
             "",
             "Expansion Hub: not needed (the Control Hub has",
             "the 4 motor and 4 encoder ports, and 4 analog channels);",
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
    box(520, 180, 110, 50, "REV switch", "XT30, on the e-deck", "#fff3c4")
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
    line([(910, 280), (910, 130)], col="#ff7f0e", lab="P8 16 AWG (CH's 2nd XT30)", lpos=(800, 210))
    line([(820, 222), (835, 222), (835, 305), (850, 305)], col="#ff7f0e", lab="P9 14 AWG", lpos=(760, 270))
    o.append('<text x="700" y="160" font-size="10" fill="#555">2 legs spare (lights, motor drivers in Teensy mode)</text>')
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
