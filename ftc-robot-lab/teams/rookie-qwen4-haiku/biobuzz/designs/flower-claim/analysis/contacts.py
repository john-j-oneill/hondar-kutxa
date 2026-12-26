#!/usr/bin/env python3
"""Gaps and contacts between named parts in each pose of layout.json (flower-claim v2.5).

    python3 analysis/contacts.py [concept folder]

Uses scripts/layout.py's own placement (so it matches what layout.py checks). Prints the distance between each pair
in inches; 0.00 means the two solids touch. Overlap is already reported by scripts/layout.py.
"""
import importlib.util, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
spec = importlib.util.spec_from_file_location("layout_check", ROOT / "scripts" / "layout.py")
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

folder = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent
data = json.loads((folder / "layout.json").read_text())
parts = {p["name"]: p for p in data["parts"]}

PAIRS = {
    "start": [("shoulder stop L", "upper arm link L", "SCOOP stop vs upper arm at STOW (gap)"),
              ("wrist servo", "deck plate", "wrist servo vs deck")],
    "scoop": [("shoulder stop L", "upper arm link L", "SCOOP stop vs upper arm (touch)"),
              ("registration lug L", "deck plate", "lug vs deck (tiles at SCOOP handled by the plate level)")],
    "drop": [("elbow stop tab L", "forearm link L", "elbow tab vs forearm at DROP (gap)")],
    "place": [("forearm link L", "elbow stop tab L", "elbow stop: forearm on tab (touch)"),
              ("forearm link R", "elbow stop tab R", "elbow stop: forearm on tab, R (touch)"),
              ("registration lug L", "flower backstop", "lug fin vs backstop face (touch)"),
              ("registration lug R", "flower backstop", "lug fin vs backstop face, R (touch)"),
              ("head plate front L", "flower backstop", "front plate vs backstop (touch at |y| 1.95-2.0)"),
              ("guide prong L", "flower backstop", "guide prong vs backstop end (clearance)"),
              ("guide prong R", "flower backstop", "guide prong vs backstop end, R (clearance)"),
              ("NECTAR N1 lane", "stop wall", "seated NECTAR vs stop wall (touch)"),
              ("NECTAR N1 lane", "registration lug L", "seated NECTAR vs lug fin (clearance)"),
              ("NECTAR N1 lane", "guide prong L", "seated NECTAR vs guide prong (clearance)"),
              ("NECTAR N1 lane", "flower top ring", "seated NECTAR vs top ring (clearance, drop path)")],
}


def solid_at(name, pose):
    return lc.placed(lc.in_mm(parts[name]), {"moves": {k: lc.in_mm(t) for k, t in pose.get("moves", {}).items()}})


out = []
for pname, pairs in PAIRS.items():
    pose = data["poses"][pname]
    hidden = set(pose.get("hide", []))
    for a, b, label in pairs:
        if a in hidden or b in hidden or a not in parts or b not in parts:
            out.append(f"{pname:6s} {label}: not shown in this pose")
            continue
        d = solid_at(a, pose).distance_to(solid_at(b, pose)) / 25.4      # the solids are in mm
        out.append(f"{pname:6s} {d:6.3f} in  {label}")
print("\n".join(out))


# Sweep: the wrist moves in a straight line from HALF to PLACE, with the head level, and the elbow tab must not meet the
# forearm before PLACE. The arm's own IK (poses.py, branch of the larger elbow height) gives each step.
import math
import poses as P

S, E0, W0 = P.S, P.joints("start")["E"], P.joints("start")["W"]


def pose_at(wx, wz):
    j = P.joints_from(wx, wz)
    d_sh = j["alpha"] - P.joints("start")["alpha"]
    d_el = (j["beta"] - P.joints("start")["beta"]) - d_sh
    d_wr = -(j["beta"] - P.joints("start")["beta"])
    r = P.layout_rot({"shoulder": d_sh, "elbow": d_el, "wrist": d_wr})
    return {"moves": {"shoulder": {"rot": [0, round(r["shoulder"], 4), 0], "about": [0, 0, S[1]]},
                      "elbow": {"rot": [0, round(r["elbow"], 4), 0], "about": [E0[0], 0, E0[1]]},
                      "wrist": {"rot": [0, round(r["wrist"], 4), 0], "about": [W0[0], 0, W0[1]]}}}


h, q = P.POSES["half"][:2], P.POSES["place"][:2]
worst = []
for i in range(0, 21):
    t = i / 20
    wx, wz = h[0] + t * (q[0] - h[0]), h[1] + t * (q[1] - h[1])
    pose = pose_at(wx, wz)
    d = solid_at("elbow stop tab L", pose).distance_to(solid_at("forearm link L", pose)) / 25.4
    worst.append((round(t, 2), round(d, 3)))
print("elbow tab vs forearm along HALF -> PLACE (t, gap in):", worst)
