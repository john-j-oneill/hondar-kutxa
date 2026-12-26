#!/usr/bin/env python3
"""Generate sketch.svg for the residue-park concept. REV 2.

One scale for both views: 4 px = 1 in. All field geometry comes from the same
values as geometry_check.py (field.md / facts, marked [S]) and robot design
values marked [A]. The magazine is drawn at its TRUE 58 deg design tilt with the
carriage sweep extremes dashed about the searched pivot; the flywheel module
follows the rev2 layout (wheels side by side along X, so the side view shows one
wheel circle at the nip). Every label box is recorded and audited for overlap at
the end. Run: python3 make_sketch.py -> writes ../sketch.svg
"""
import math, os

SC = 4.0                      # px per inch [one scale, both views]
BALL_D = 2.8                  # [S gaps #5 nominal]
BALL_R_PX = BALL_D / 2 * SC

# ---- transforms -------------------------------------------------------------
# top view: field X right, Y up. panel shows X -76..+12, Y -76..+52
TX0, TY0 = 70.0, 70.0
def TX(X): return TX0 + (X + 76) * SC
def TY(Y): return TY0 + (52 - Y) * SC
# side view: field Y right (same direction as top), Z up. panel shows Y -76..+8, Z -4..+72
SX0, SY0 = 520.0, 430.0
def SX(Y): return SX0 + (Y + 76) * SC
def SY(Z): return SY0 - Z * SC

# ---- field / design constants (same as geometry_check.py) --------------------
HIVE_CX = -12.75              # [S field-41]
MOUTH_Y0, MOUTH_ZLO, MOUTH_ZHI = -19.0, 53.5, 65.6   # [S field.md state table]
MOUTH_TILT = 30.0             # [S field-37]
FRAME_X, FRAME_Y = 24.73, 19.48   # [S field.md frame bbox ~49.46 x 38.95]
ZONE = (-72.0, -61.0, 24.5, 47.5)    # [S field-15/16] red LOADING ZONE
GARDEN = (-72.0, -49.0, -72.0, -70.0)  # [S field.md] red GARDEN strip
FLOWER_L = (-69.0, -24.0)     # [S field.md, +/-2 in gaps #9]
WALL_Y = -72.0                # [S] -Y wall inside face (field-03/04)
WALL_X = -72.0                # [S] -X wall
LAUNCH = (HIVE_CX, -64.0)     # [A] robot centre at launch (match_model -67 adjusted for wall)
START_EX = (-30.0, -63.0)     # [A] example wall start, cube centre; rear face on wall
ROB_W, ROB_L, ROB_H = 13.0, 15.0, 17.5   # [A] envelope (rev2: cap over magazine)
MUZZLE_Z, MUZZLE_FWD = 5.2, 4.0          # [A] rev2 (geometry_check.py s.5)
THETA_D, THETA_LO, THETA_HI = 70.0, 64.5, 75.5   # [C] design / recovery window (s.3)
V0 = 236.0                    # [C] speed at the design preset: flight.py, mid drag (NOT a claim)
CHAN_TILT = 58.0              # [A] channel tilt at the design pose
CHAN_LEN, CHAN_AXIS, CHAN_H = 12.4, 11.15, 3.1    # [C] internal length; cap at s = 11.15 [rev 4]
CAP_CROWN = 17.0              # [A] cap crown Z at design pose
PIVOT = (-0.75, 4.5)          # [A/C] elevation pivot, robot-local (Y fwd, Z up); rev 4 search
MODULE_HALF = 2.6             # [A] (rev 3 square; kept for reference)
W_BACK = math.sqrt((1.772 + 1.4) ** 2 - 4.0)      # [C] 2.46 in: wheel centre behind the nip (ball tangent to both)
WHEEL_C = (MUZZLE_FWD - W_BACK * math.cos(math.radians(70.0)), MUZZLE_Z - W_BACK * math.sin(math.radians(70.0)))  # [C] (3.16, 2.89)
MOD_Y0, MOD_Y1, MOD_Z0, MOD_Z1 = -0.1, 5.2, 0.85, 5.0     # [C/A] module box: wheels, guards, motors (Y-Z)
G = 386.4                     # [A] in/s^2

def rot_local(q, beta_deg, p=PIVOT):
    b = math.radians(beta_deg)
    dy, dz = q[0] - p[0], q[1] - p[1]
    return (p[0] + dy * math.cos(b) - dz * math.sin(b),
            p[1] + dy * math.sin(b) + dz * math.cos(b))

def prism_pts(beta=0.0):
    """Magazine prism corners in robot-local coords, rotated about the pivot."""
    a = math.radians(CHAN_TILT)
    u = (-math.cos(a), math.sin(a))
    n = (math.sin(a), math.cos(a))
    N = (MUZZLE_FWD, MUZZLE_Z)
    hh = CHAN_H / 2
    s_top = (N[0] + CHAN_AXIS * u[0], N[1] + CHAN_AXIS * u[1])
    pts = [(N[0] + hh * n[0], N[1] + hh * n[1]),           # mouth ceiling corner
           (s_top[0] + hh * n[0], s_top[1] + hh * n[1]),   # top ceiling corner
           (s_top[0] - hh * n[0], s_top[1] - hh * n[1]),   # top floor corner
           (N[0] - hh * n[0], N[1] - hh * n[1])]           # mouth floor corner
    crown = (s_top[0] - 0.7, CAP_CROWN)
    if beta:
        pts = [rot_local(q, beta) for q in pts]
        crown = rot_local(crown, beta)
    return pts, crown

# robot-local -> side-view px
def LX(yl): return SX(LAUNCH[1] + yl)
def LZ(z): return SY(z)

out = []
boxes = []   # (x0,y0,x1,y1,name) label boxes for the audit

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def text(x, y, s, size=9, anchor="start", weight="normal", color="#111", box=None):
    """Draw one line of text; record an estimated box for the overlap audit."""
    w = len(s) * size * 0.55
    if anchor == "start":   x0, x1 = x, x + w
    elif anchor == "end":   x0, x1 = x - w, x
    else:                   x0, x1 = x - w / 2, x + w / 2
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
               f'font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{esc(s)}</text>')
    if box is not False:
        boxes.append((x0, y - size, x1, y + 3, s[:28]))

def label(x, y, lines, size=9, anchor="start", weight="normal", color="#111", lead=None):
    for i, ln in enumerate(lines):
        text(x, y + i * (size + 4), ln, size, anchor, weight, color)
    if lead:
        out.append(f'<line x1="{lead[0]:.1f}" y1="{lead[1]:.1f}" x2="{lead[2]:.1f}" y2="{lead[3]:.1f}" '
                   f'stroke="#888" stroke-width="0.8"/>')

def rect(x, y, w, h, fill, stroke, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{stroke}" stroke-width="{sw}"{d}/>')

def line(x1, y1, x2, y2, stroke, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
               f'stroke="{stroke}" stroke-width="{sw}"{d}/>')

def poly(pts, stroke, sw=1.4, fill="none", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

def circle(x, y, r, fill, stroke, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" '
               f'stroke="{stroke}" stroke-width="{sw}"{d}/>')

def arrow(x1, y1, x2, y2, color, sw=2, dash=None):
    line(x1, y1, x2, y2, color, sw, dash)
    a = math.atan2(y2 - y1, x2 - x1)
    for da in (2.6, -2.6):
        out.append(f'<line x1="{x2:.1f}" y1="{y2:.1f}" x2="{x2 + 9 * math.cos(a + da):.1f}" '
                   f'y2="{y2 + 9 * math.sin(a + da):.1f}" stroke="{color}" stroke-width="{sw}"/>')

def panel_title(x, y, s):
    text(x, y, s, 12, weight="bold", color="#333")

# ==============================================================================
out.append('<svg xmlns="http://www.w3.org/2000/svg" width="950" height="760" viewBox="0 0 950 760">')
out.append('<rect x="0" y="0" width="950" height="760" fill="#ffffff"/>')
text(70, 28, "residue-park — rookie / BIOBUZZ", 15, weight="bold")
text(70, 46, "side view (right) and top view (left), one scale: 4 px = 1 in. Red half only; blue omitted.", 10, color="#444")

# ------------------------------------------------------------------ TOP VIEW
panel_title(70, 66, "TOP VIEW")
rect(TX(-76), TY(52), (88) * SC, (128) * SC, "none", "#ccc", 0.8, dash="2,3")
# tile seams [S field.md] as a faint grid: X = -48,-24,0 and Y = -24,0,24
for sx in (-48.0, -24.0, 0.0):
    line(TX(sx), TY(52), TX(sx), TY(WALL_Y), "#e3e3e3", 1, dash="2,4")
for sy in (-24.0, 0.0, 24.0):
    line(TX(-76), TY(sy), TX(12), TY(sy), "#e3e3e3", 1, dash="2,4")
label(78, 160, ["tile seams [S field.md]: mid of X −24 & 0 → −12.0;",
                "hive centreline −12.75 [field-41]; 0.75 in offset [C]",
                "absorbed by +/-8.6 in lateral mouth margin [C]"], size=8, color="#666")
# walls
line(TX(WALL_X), TY(52), TX(WALL_X), TY(WALL_Y), "#000", 3)          # -X wall
line(TX(WALL_X), TY(WALL_Y), TX(12), TY(WALL_Y), "#000", 3)           # -Y wall
text(TX(WALL_X) - 4, TY(20), "-X wall", 9, anchor="end", color="#444")
# LOADING ZONE (red)
zx0, zx1, zy0, zy1 = ZONE
rect(TX(zx0), TY(zy1), (zx1 - zx0) * SC, (zy1 - zy0) * SC, "#f6caca", "#c00", 1.2)
label(130, 100, ["LOADING ZONE (red):", "23 wide × 11 deep [field-15/16]",
                 "infinitely tall — park & hold"], lead=(128, 112, TX(zx1), 124))
# GARDEN (red)
gx0, gx1, gy0, gy1 = GARDEN
rect(TX(gx0), TY(gy1), (gx1 - gx0) * SC, (gy1 - gy0) * SC, "#f6caca", "#c00", 1)
label(78, 592, ["GARDEN red 23×2 [field-19..23]"], size=8)
# HIVE frame bbox
rect(TX(-FRAME_X), TY(FRAME_Y), (422 - TX(-FRAME_X)), (TY(-FRAME_Y) - TY(FRAME_Y)), "none", "#777", 1.2, dash="5,4")
label(272, 210, ["HIVE frame bbox ~49.5 × 39 [field.md]", "red hive centre X = −12.75 [field-41]"])
# up CELL mouth footprint (red, audience side)
mx0, mx1 = HIVE_CX - 10, HIVE_CX + 10
rect(TX(mx0), TY(-12), (mx1 - mx0) * SC, (TY(MOUTH_Y0) - TY(-12)), "#8b0000", "#500", 1)
label(272, 244, ["up CELL mouth (red, audience side):", "20 wide × 14 slant; lower edge Z=53.5,",
                 "upper Z=65.6 [field-39/40/42/43];", "faces −Y and 30° up", "[field.md]"],
      lead=(330, 300, 322, TY(-13.5)))
# FLOWER left
circle(TX(FLOWER_L[0]), TY(FLOWER_L[1]), 5, "#fff", "#060", 1.5)
label(108, 362, ["FLOWER left ~ (−69,−24)", "(±2 in, gaps #9); others off-view"])
# start cube (example wall start) + robot at launch spot
rect(TX(START_EX[0] - 9), TY(START_EX[1] + 9), 18 * SC, 18 * SC, "none", "#036", 1.4, dash="6,4")
rx0, rx1 = LAUNCH[0] - ROB_W / 2, LAUNCH[0] + ROB_W / 2
ry_top, ry_bot = TY(LAUNCH[1] + ROB_L / 2), TY(LAUNCH[1] - ROB_L / 2)
rect(TX(rx0), ry_top, (rx1 - rx0) * SC, ry_bot - ry_top, "#eee", "#000", 1.6)
out.append(f'<polygon points="{TX(HIVE_CX):.0f},{ry_top - 7:.0f} {TX(HIVE_CX) - 6:.0f},{ry_top:.0f} '
           f'{TX(HIVE_CX) + 6:.0f},{ry_top:.0f}" fill="#000"/>')   # nose = faces +Y (hive)
text(TX(HIVE_CX), ry_top + 26, "robot", 9, anchor="middle", color="#000")
label(210, 502, ["start cube 18×18 [robot-13/14/15];", "example wall start [A], rear on −Y wall"],
      anchor="end", lead=(212, 512, TX(START_EX[0] - 9), TY(START_EX[1])))
label(240, 582, ["launch spot — centre (−12.75,−64) [A]; rear 0.5 in",
                 "off −Y wall; match_model's −67 would put a 15-in robot",
                 "through the wall (wall at Y=−72, field.md GARDEN)"])
# park route (robot path, not piece path)
arrow(TX(LAUNCH[0]), TY(LAUNCH[1]), TX(-65.0), TY(36), "#369", 1.4, dash="7,4")
label(190, 330, ["park route 9.4 ft", "launch → park spot [C]"], anchor="end")
# piece path in plan: straight from robot nose to mouth (aim along hive-centre X)
arrow(TX(HIVE_CX), ry_top - 2, TX(HIVE_CX), TY(-13.5), "#d00", 2, dash="6,4")
label(270, 444, ["ball path (plan)"], anchor="end", color="#d00")
# ---- rev2 mechanisms in plan: wheels side by side along X, magazine behind, pivot
circle(TX(HIVE_CX - 2.0), TY(LAUNCH[1] + WHEEL_C[0]), 1.772 * SC, "#ddf", "#036", 1.4)   # [S wheel]
circle(TX(HIVE_CX + 2.0), TY(LAUNCH[1] + WHEEL_C[0]), 1.772 * SC, "#ddf", "#036", 1.4)
mag_run = CHAN_LEN * math.cos(math.radians(CHAN_TILT))   # [C] 6.6 in plan run
rect(TX(HIVE_CX - CHAN_H / 2), TY(LAUNCH[1] + MUZZLE_FWD), CHAN_H * SC, mag_run * SC,
     "none", "#888", 1, dash="4,3")
rect(TX(HIVE_CX - 3.97), TY(LAUNCH[1] + MOD_Y1), 7.94 * SC, (MOD_Y1 - MOD_Y0) * SC, "none", "#060", 1, dash="4,3")
line(TX(HIVE_CX), TY(LAUNCH[1] + PIVOT[1]) - 5, TX(HIVE_CX), TY(LAUNCH[1] + PIVOT[1]) + 5, "#000", 1.2)
line(TX(HIVE_CX) - 5, TY(LAUNCH[1] + PIVOT[1]), TX(HIVE_CX) + 5, TY(LAUNCH[1] + PIVOT[1]), "#000", 1.2)
arrow(TX(HIVE_CX), TY(LAUNCH[1] + MOD_Y1) - 2,
      TX(HIVE_CX), TY(LAUNCH[1] + MOD_Y1) - 14, "#d00", 1.6)
label(78, 552, ["flywheels side by side along X̂ (centres 4.0 [A]);",
                "rim gap 0.46 blocks double feed; no gears [C]"],
      lead=(250, 548, TX(HIVE_CX - 2.0) - 6, TY(LAUNCH[1] + WHEEL_C[0]) - 4))
label(365, 548, ["magazine footprint (plan);", "channel rises up-back 58°"], size=8, color="#555")

# ------------------------------------------------------------------ SIDE VIEW
panel_title(SX(-76), 128, "SIDE VIEW (looking along +X)")
line(SX(-76), SY(0), SX(8), SY(0), "#000", 3)                     # tiles
label(700, 446, ["TILES Z = 0 [field.md]"])
line(SX(WALL_Y), SY(0), SX(WALL_Y), SY(7), "#000", 3)             # wall stub (height unknown)
# sizing boxes at the robot
rect(SX(LAUNCH[1] - 9), SY(18), 18 * SC, 18 * SC, "none", "#036", 1.4, dash="6,4")    # start cube
rect(SX(-76), SY(29), 24 * SC, 29 * SC, "none", "#060", 1.4, dash="6,4")               # after-start volume
label(524, 462, ["dashed boxes at robot: start cube 18×18×18 [robot-13/14/15];",
                 "after start: sizing volume short 18 × long 24 × vertical 29 [robot-20/21/22]"])
# design envelope + deck (rev2)
rect(LX(-ROB_L / 2), LZ(ROB_H), ROB_L * SC, ROB_H * SC, "none", "#000", 1.4)
line(LX(-ROB_L / 2), LZ(3.0), LX(ROB_L / 2), LZ(3.0), "#444", 1)   # deck Z 3.0 [A]
circle(SX(-70.5), SY(1.77), 1.772 * SC, "#fff", "#444", 1.2)       # rear omni caster [S]
circle(SX(-58.0), SY(1.77), 1.772 * SC, "#fff", "#444", 1.2)       # front omni caster [S]
circle(LX(-3.0), SY(1.77), 1.772 * SC, "none", "#444", 1, dash="3,2")   # drive wheel (near side) [S]
# ---- carriage: sweep extremes first (dashed), then design-pose parts on top
for beta in (THETA_LO - THETA_D, THETA_HI - THETA_D):              # [C] -5.5 / +5.5 deg
    pts, crown = prism_pts(beta)
    poly([(LX(q[0]), LZ(q[1])) for q in pts], "#999", 1, "none", dash="4,3")
# muzzle arc about the pivot [C]
arc = []
for i in range(25):
    b = THETA_LO - THETA_D + (THETA_HI - THETA_LO) * i / 24
    q = rot_local((MUZZLE_FWD, MUZZLE_Z), b)
    arc.append((LX(q[0]), LZ(q[1])))
out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in arc) +
           '" fill="none" stroke="#999" stroke-width="1" stroke-dasharray="3,3"/>')
# pivot crosshair [A/C]
line(LX(PIVOT[0]) - 5, LZ(PIVOT[1]), LX(PIVOT[0]) + 5, LZ(PIVOT[1]), "#000", 1.2)
line(LX(PIVOT[0]), LZ(PIVOT[1]) - 5, LX(PIVOT[0]), LZ(PIVOT[1]) + 5, "#000", 1.2)
# design-pose prism (true 58 deg), filled white so balls read on top
pts, crown = prism_pts(0.0)
poly([(LX(q[0]), LZ(q[1])) for q in pts], "#000", 1.6, fill="#fff")
# captive flip cap over the top: front ceiling corner -> crown -> rear corner + hinge
poly([(LX(pts[1][0]), LZ(pts[1][1])), (LX(crown[0]), LZ(crown[1])), (LX(pts[2][0]), LZ(pts[2][1]))],
     "#000", 2.0)
circle(LX(pts[2][0]), LZ(pts[2][1]), 2.2, "#000", "#000", 1)        # hinge dot
# channel axis + 4 pre-load balls at true size [S match-51], spaced worst-case 2.95
a = math.radians(CHAN_TILT)
N = (MUZZLE_FWD, MUZZLE_Z)
u = (-math.cos(a), math.sin(a))
for s in (1.6, 4.55, 7.5, 10.45):
    c = (N[0] + s * u[0], N[1] + s * u[1])
    circle(LX(c[0]), LZ(c[1]), BALL_R_PX, "#ffd", "#a80", 1)
# wheel+guard envelope and wheel projection at the nip [S wheel; A guard]
circle(LX(WHEEL_C[0]), LZ(WHEEL_C[1]), (1.772 + 0.2) * SC, "none", "#036", 1, dash="3,2")
circle(LX(WHEEL_C[0]), LZ(WHEEL_C[1]), 1.772 * SC, "#ddf", "#036", 1.4)
# axles along a-hat (side view: tilted 70 deg from vertical); exit arrow along e-hat
ax = (math.sin(math.radians(THETA_D)), -math.cos(math.radians(THETA_D)))   # local (Y,Z)
line(LX(WHEEL_C[0]) - ax[0] * 4.8, LZ(WHEEL_C[1]) - ax[1] * 4.8, LX(WHEEL_C[0]) + ax[0] * 4.8, LZ(WHEEL_C[1]) + ax[1] * 4.8, "#036", 1)
ex = (math.cos(math.radians(THETA_D)), math.sin(math.radians(THETA_D)))
arrow(LX(N[0]), LZ(N[1]), LX(N[0]) + ex[0] * 9, LZ(N[1]) - ex[1] * 9, "#d00", 1.6)
# module envelope (conservative square around the nip) [A]
rect(LX(MOD_Y0), LZ(MOD_Z1), (MOD_Y1 - MOD_Y0) * SC, (MOD_Z1 - MOD_Z0) * SC,
     "none", "#060", 1, dash="4,3")
# front-face plane at local Y +7.5 [A]: ball crossing heights from geometry_check.py s.5
line(LX(7.5), LZ(0), LX(7.5), LZ(ROB_H), "#036", 1.2, dash="5,3")
# trajectory: speed 236 in/s at 70 deg (flight.py mid drag) [C — requirement, not a claim]
th = math.radians(THETA_D)
vy, vz = V0 * math.cos(th), V0 * math.sin(th)
t_end = 0.5929
pts_t = []
for i in range(17):
    t = t_end * i / 16
    Y = (LAUNCH[1] + MUZZLE_FWD) + vy * t
    Z = MUZZLE_Z + vz * t - 0.5 * G * t * t
    pts_t.append((SX(Y), SY(Z)))
poly(pts_t, "#d00", 2, dash="6,4")
arrow(pts_t[-4][0], pts_t[-4][1], pts_t[-1][0], pts_t[-1][1], "#d00", 2)
label(556, 150, ["planned muzzle speed 236 in/s at 70°",
                 "[C] flight.py, mid drag; least/most drag",
                 "miss, see concept.md; bench test first"], color="#a00")
# up CELL mouth at true height (side view: tilted line, lower edge Z=53.5)
m_lo = (SX(MOUTH_Y0), SY(MOUTH_ZLO)); m_hi = (SX(-12.0), SY(MOUTH_ZHI))
line(*m_lo, *m_hi, "#8b0000", 4)
for k in range(1, 5):    # hatch behind the mouth: CELL interior, unmodelled [gaps #8]
    line(m_lo[0] + k * 7, m_lo[1] - k * 2, m_lo[0] + k * 7 + 14, m_lo[1] - k * 2 - 24, "#c88", 1)
label(784, 150, ["up CELL mouth:", "lower Z=53.5 [field-39]", "upper Z=65.6 [field-40]",
                 "20 wide × 14 slant", "[field-42/43]; faces −Y,", "30° up [field.md state table];",
                 "CELL interior unmodelled", "(gaps #8: rebound, capacity)"],
      lead=(782, 176, (m_lo[0] + m_hi[0]) / 2 + 4, (m_lo[1] + m_hi[1]) / 2))
# ---- rev2 side-view labels (left gutter end-anchored; audit verifies)
label(516, 312, ["magazine: 4 pre-loads [S]; true-58° channel,",
                 "captive flip cap crown Z 17.0 [A]"],
      anchor="end", lead=(514, 318, LX(-3.4), LZ(16.6)))
label(516, 398, ["elevation servo REV-41-3334 [S], 3:1 gear, turns the whole",
                 "carriage about pivot P; shoot preset 70°,",
                 "trim window 64.5..75.5° [C/A]; dashed =",
                 "extreme poses; tilt floor 52.5° ≥ 45° [C]"],
      anchor="end", lead=(514, 428, LX(PIVOT[0]), LZ(PIVOT[1])))
label(516, 450, ["module box Y −0.1..5.2, Z 0.85..5.0 [C/A]; the",
                 "ball crosses front face at Z 12.3 / 14.4 /",
                 "17.9 (θ 64.5/70/75.5) [C]; clears module",
                 "top (5.0) by ≥ 5.8 in"],
      anchor="end", lead=(514, 456, LX(MOD_Y1), LZ(WHEEL_C[1])))
label(606, 370, ["twin 90 mm traction wheels side by side along",
                 "X̂ — side view: one circle, centre 2.46 in behind",
                 "the nip (Y 3.16, Z 2.89); rim gap 0.46 in [S/C]",
                 "blocks double feed; throat 3.4×3.4 [A]; pawl [S]"],
      lead=(604, 384, LX(WHEEL_C[0]) + 8, LZ(WHEEL_C[1]) - 4))
label(604, 424, ["envelope 15 × 17.5 [A]; nothing deploys outside (robot-23)"])
label(528, 446, ["wall — height unknown [gaps #12]"], size=8, color="#444", lead=(536, 440, 526, 412))

# ------------------------------------------------------------------ LEGEND
lx, ly = 520, 495
rect(lx, ly, 415, 245, "#fff", "#999", 1)
label(lx + 12, ly + 18, ["LEGEND — both views, one scale: 4 px = 1 in"], size=10, weight="bold")
lyy = ly + 36
line(lx + 12, lyy - 3, lx + 40, lyy - 3, "#000", 2); label(lx + 48, lyy, ["structure / field element"], size=9)
lyy += 15
line(lx + 12, lyy - 3, lx + 40, lyy - 3, "#d00", 2, dash="6,4"); label(lx + 48, lyy, ["path of a game piece (flight; plan: straight)"], size=9)
lyy += 15
line(lx + 12, lyy - 3, lx + 40, lyy - 3, "#369", 1.4, dash="7,4"); label(lx + 48, lyy, ["park route (robot path)"], size=9)
lyy += 15
rect(lx + 12, lyy - 9, 28, 10, "none", "#036", 1.4, dash="6,4"); label(lx + 48, lyy, ["start cube 18×18×18 [robot-13/14/15]"], size=9)
lyy += 15
rect(lx + 12, lyy - 9, 28, 10, "none", "#060", 1.4, dash="6,4"); label(lx + 48, lyy, ["after-start sizing volume 18×24×29 [robot-20/21/22]"], size=9)
lyy += 15
rect(lx + 12, lyy - 9, 28, 10, "#f6caca", "#c00", 1); label(lx + 48, lyy, ["LOADING ZONE (red), infinitely tall [field-15/16]"], size=9)
lyy += 15
rect(lx + 12, lyy - 9, 28, 10, "#8b0000", "#500", 1); label(lx + 48, lyy, ["up CELL mouth footprint, true position and size"], size=9)
lyy += 15
line(lx + 12, lyy - 3, lx + 40, lyy - 3, "#999", 1, dash="4,3"); label(lx + 48, lyy, ["carriage sweep extremes + muzzle arc; pivot crosshair [C/A]"], size=9)
lyy += 15
rect(lx + 12, lyy - 9, 28, 10, "none", "#060", 1, dash="4,3"); label(lx + 48, lyy, ["module box [C/A]; blue dashed circle = wheel guard [A]"], size=9)
lyy += 15
circle(lx + 26, lyy - 4, BALL_R_PX, "#ffd", "#a80", 1); label(lx + 48, lyy, ["POLLEN Ø2.8 nominal ±0.15 [gaps #5] — drawn true size"], size=9)
lyy += 17
label(lx + 12, lyy, ["side view: magazine at true 58° design tilt; flywheels side by side along X̂",
                     "(one circle at the nip); trajectory no drag, g = 386.4 in/s² [A];",
                     "see analysis/geometry_check.py for every computed number"], size=9)
lyy += 40
line(lx + 12, lyy, lx + 12 + 20 * SC, lyy, "#000", 2)
line(lx + 12, lyy - 4, lx + 12, lyy + 4, "#000", 2); line(lx + 12 + 20 * SC, lyy - 4, lx + 12 + 20 * SC, lyy + 4, "#000", 2)
label(lx + 12 + 20 * SC + 8, lyy + 3, ["20 in"], size=9)

out.append("</svg>")

# ------------------------------------------------------------------ audit
svg = "\n".join(out)
bad = []
for i in range(len(boxes)):
    for j in range(i + 1, len(boxes)):
        a, b = boxes[i], boxes[j]
        if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
            bad.append((a[4], b[4]))
if bad:
    print("OVERLAPPING LABEL BOXES:")
    for p in bad:
        print("  ", p)
else:
    print(f"label audit OK: {len(boxes)} boxes, no overlaps")

dst = os.path.join(os.path.dirname(__file__), "..", "sketch.svg")
with open(dst, "w") as f:
    f.write(svg)
print("wrote", os.path.normpath(dst), len(svg), "bytes")