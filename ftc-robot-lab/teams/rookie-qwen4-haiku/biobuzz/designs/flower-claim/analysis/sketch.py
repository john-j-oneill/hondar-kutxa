#!/usr/bin/env python3
"""Draw sketch.svg for flower-claim v2.3 from layout.json and analysis/poses.py. One scale: 10 px per inch.

    python3 analysis/sketch.py

Panels: side view at PLACE (main), side view at STOW, side view at SCOOP, top view at PLACE. Parts are the
layout's bounding boxes; the two arm links are drawn as lines between the joints, since they are tilted.
Piece path (dashed red): N1 falls through the bore; N2 is pushed over the aperture and falls onto it.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, "/home/user/hondar-kutxa/ftc-robot-lab/scripts")
import layout as LY          # placed(), in_mm()
import poses as P

spec = json.loads((ROOT / "layout.json").read_text())
byname = {p["name"]: p for p in spec["parts"]}
PX = 10.0
COL = {"frame": "#b0bec5", "drive": "#78909c", "motor": "#5c7cfa", "servo": "#9c36b5", "electronics": "#38a89d",
       "printed": "#f4a261", "lift": "#e9c46a", "intake": "#f6bd60", "launcher": "#999", "sign": "#ddd",
       "ball": "#ffd60a", "field": "#f1948a"}
BALL_COL = {"NECTAR": "#f9c74f", "POLLEN": "#e0e0e0"}
out = []


def sx(ox, x):
    return ox + PX * x


def sy(oy, z):
    return oy - PX * z


def bbox(part, pose):
    pm = {"moves": {k: LY.in_mm(t) for k, t in pose.get("moves", {}).items()}}
    b = LY.placed(LY.in_mm(part), pm).bounding_box()
    return [v / 25.4 for v in (b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z)]


def shown(pose):
    return [p for p in spec["parts"] if p["name"] not in pose.get("hide", []) and p["group"] not in pose.get("hide", [])]


def draw_side(ox, oy, pose_name, title, dashed_pose=False):
    pose = spec["poses"][pose_name]
    j = P.joints(pose_name)
    out.append(f'<text x="{ox - 150}" y="{oy - 330}" font-size="13" font-weight="bold">{title}</text>')
    for p in shown(pose):
        if p["group"] == "field":
            continue
        if p["name"].startswith("upper arm") or p["name"].startswith("forearm"):
            continue
        x0, x1, _, _, z0, z1 = bbox(in_mm_part(p), pose)
        if p["group"] == "ball":
            col = next((c for k, c in BALL_COL.items() if k in p["name"]), "#fff")
            cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
            out.append(f'<circle cx="{sx(ox, cx):.1f}" cy="{sy(oy, cz):.1f}" r="{PX*(x1-x0)/2:.1f}" fill="{col}" stroke="#333" stroke-width="0.6"/>')
            continue
        out.append(f'<rect x="{sx(ox, x0):.1f}" y="{sy(oy, z1):.1f}" width="{PX*(x1-x0):.1f}" height="{PX*(z1-z0):.1f}" '
                   f'fill="{COL.get(p["group"], "#ccc")}" fill-opacity="0.75" stroke="#333" stroke-width="0.5"/>')
    for a, b, w in ((j["S"], j["E"], 0.8), (j["E"], j["W"], 0.8)):
        out.append(f'<line x1="{sx(ox, a[0]):.1f}" y1="{sy(oy, a[1]):.1f}" x2="{sx(ox, b[0]):.1f}" y2="{sy(oy, b[1]):.1f}" '
                   f'stroke="#2c3e50" stroke-width="{PX*w:.1f}" stroke-linecap="round" stroke-opacity="0.85"/>')
    for name, pos in (("S", j["S"]), ("E", j["E"]), ("W", j["W"])):
        out.append(f'<circle cx="{sx(ox, pos[0]):.1f}" cy="{sy(oy, pos[1]):.1f}" r="3" fill="#111"/>')
        out.append(f'<text x="{sx(ox, pos[0]) + 5:.1f}" y="{sy(oy, pos[1]) - 5:.1f}" font-size="11" fill="#111">{name} ({pos[0]:.1f}, {pos[1]:.1f})</text>')
    return j


def in_mm_part(p):
    return p


def flower(ox, oy):
    for p in spec["parts"]:
        if p["group"] != "field":
            continue
        x0, x1, _, _, z0, z1 = bbox(p, spec["poses"]["place"])
        out.append(f'<rect x="{sx(ox, x0):.1f}" y="{sy(oy, z1):.1f}" width="{PX*(x1-x0):.1f}" height="{PX*(z1-z0):.1f}" '
                   f'fill="none" stroke="#c0392b" stroke-width="1"/>')


def field_floor(ox, oy, x0, x1):
    out.append(f'<line x1="{sx(ox, x0):.1f}" y1="{sy(oy, 0):.1f}" x2="{sx(ox, x1):.1f}" y2="{sy(oy, 0):.1f}" stroke="#333" stroke-width="1.2"/>')


def top_view(ox, oy):
    pose = spec["poses"]["place"]
    j = P.joints("place")
    out.append(f'<text x="{ox - 150}" y="{oy - 90}" font-size="13" font-weight="bold">TOP VIEW at PLACE (x right, y up)</text>')
    for p in shown(pose):
        if p["group"] == "field":
            continue
        if p["name"].startswith("upper arm") or p["name"].startswith("forearm"):
            continue
        x0, x1, y0, y1, _, _ = bbox(p, pose)
        if p["group"] == "ball":
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            col = next((c for k, c in BALL_COL.items() if k in p["name"]), "#fff")
            out.append(f'<circle cx="{sx(ox, cx):.1f}" cy="{sy(oy, cy):.1f}" r="{PX*(x1-x0)/2:.1f}" fill="{col}" stroke="#333" stroke-width="0.6"/>')
            continue
        out.append(f'<rect x="{sx(ox, x0):.1f}" y="{sy(oy, y1):.1f}" width="{PX*(x1-x0):.1f}" height="{PX*(y1-y0):.1f}" '
                   f'fill="{COL.get(p["group"], "#ccc")}" fill-opacity="0.75" stroke="#333" stroke-width="0.5"/>')
    for name, yy in (("upper arm", 4.5), ("forearm", 4.5), ("upper arm", -4.5), ("forearm", -4.5)):
        pass
    for side in (4.5, -4.5):
        out.append(f'<line x1="{sx(ox, j["S"][0]):.1f}" y1="{sy(oy, side):.1f}" x2="{sx(ox, j["E"][0]):.1f}" y2="{sy(oy, side):.1f}" stroke="#2c3e50" stroke-width="3" stroke-opacity="0.85"/>')
        out.append(f'<line x1="{sx(ox, j["E"][0]):.1f}" y1="{sy(oy, side):.1f}" x2="{sx(ox, j["W"][0]):.1f}" y2="{sy(oy, side):.1f}" stroke="#2c3e50" stroke-width="3" stroke-opacity="0.85"/>')
    out.append(f'<line x1="{sx(ox, -13):.1f}" y1="{sy(oy, 0):.1f}" x2="{sx(ox, 14):.1f}" y2="{sy(oy, 0):.1f}" stroke="#bbb" stroke-dasharray="4 3"/>')


def dashed(ox, oy):
    # N1: fall through the bore at x 10.0, from the lane (floor 23.80 + 1.80)
    out.append(f'<line x1="{sx(ox, 9.9):.1f}" y1="{sy(oy, 25.6):.1f}" x2="{sx(ox, 9.9):.1f}" y2="{sy(oy, 5.75):.1f}" '
               f'stroke="#c0392b" stroke-width="2" stroke-dasharray="7 5"/>')
    # N2: pushed from the lane to over the aperture, then down onto N1
    out.append(f'<line x1="{sx(ox, 6.1):.1f}" y1="{sy(oy, 25.6):.1f}" x2="{sx(ox, 10.1):.1f}" y2="{sy(oy, 25.6):.1f}" '
               f'stroke="#c0392b" stroke-width="2" stroke-dasharray="7 5"/>')
    out.append(f'<line x1="{sx(ox, 10.1):.1f}" y1="{sy(oy, 25.6):.1f}" x2="{sx(ox, 10.1):.1f}" y2="{sy(oy, 9.35):.1f}" '
               f'stroke="#c0392b" stroke-width="2" stroke-dasharray="7 5"/>')


W, H = 1500, 1000
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
out.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>')
out.append(f'<text x="30" y="28" font-size="16" font-weight="bold">flower-claim v2.3 — sketch from layout.json and analysis/poses.py (10 px per inch, one scale)</text>')

# side view at PLACE
ox, oy = 220, 430
field_floor(ox, oy, -14, 14)
draw_side(ox, oy, "place", "SIDE VIEW at PLACE (main)")
flower(ox, oy)
dashed(ox, oy)
out.append(f'<text x="{sx(ox, -13):.1f}" y="{sy(oy, 0) + 16:.1f}" font-size="11">tiles z 0; robot origin x 0 at the chassis centre</text>')

# STOW
ox2, oy2 = 640, 430
field_floor(ox2, oy2, -14, 14)
draw_side(ox2, oy2, "start", "SIDE VIEW at STOW (start box)")
# SCOOP
ox3, oy3 = 1060, 430
field_floor(ox3, oy3, -20, 14)
draw_side(ox3, oy3, "scoop", "SIDE VIEW at SCOOP (folded back)")
for xx, lab in ((-20, "-20"), (-10, "-10"), (0, "0"), (10, "10")):
    out.append(f'<text x="{sx(ox3, xx) - 6:.1f}" y="{sy(oy3, 0) + 14:.1f}" font-size="10">{lab}</text>')

# top view
top_view(220, 880)
out.append(f'<text x="{220}" y="{880 + 12}" font-size="10"></text>')

# legend
legend = [
    "1 drive: 2 x Core HEX on the front axle, passive rear axle as two stubs at y +/-5.55, wheels at x 6.0 and -7.0",
    "2 shoulder: Core HEX + two 30T:60T stages (4:1) on posts at y +/-4.5; 3 elbow: Core HEX + one stage (2:1)",
    "4 arm: two links at y +/-4.5 (outside the 8.4 in head); wrist pin across them; forks at the wrist front",
    "5 wrist servo outside each fork (y +/-5.2); 6 head: flat lane, twin panels, stop wall, blade rail",
    "7 trap servo and blade servo (y +/-2.8, rotated, rear of the head); 8 rack balls on the deck at the rear",
    "dashed red: piece path. N1 falls through the 4.0 in bore; N2 is pushed over the aperture and falls onto N1.",
    "Angles and points: the table in concept.md (Poses); all positions from analysis/poses.py and layout.json.",
]
for i, t in enumerate(legend):
    out.append(f'<text x="640" y="{640 + 18 * i}" font-size="12">{t}</text>')

out.append('</svg>')
(ROOT / "sketch.svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote", ROOT / "sketch.svg")
