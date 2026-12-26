#!/usr/bin/env python3
"""Rebuild layout.json for flower-claim v2.3 from analysis/layout_v22_input.json and analysis/poses.py.

    python3 analysis/make_layout.py [concept folder]

The head (the wrist group) moves to the new STOW wrist. The arm is rebuilt: two links and two forks at
y = +/-4.5 (outside the 8.4 in head), pins across them, one wrist servo outside each fork, two shoulder
posts at the arm sides, the shoulder motor above the posts, and elbow gears between the motor and the arms.
The rear axle is two stubs so the folded head can pass between them. The poses come from poses.py.
Run scripts/layout.py afterwards: it reports what is still wrong.
"""
import copy, json, math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import poses as P

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent
spec = json.loads((HERE / "layout_v22_input.json").read_text())
parts = copy.deepcopy(spec["parts"])
byname = {p["name"]: p for p in parts}
OLD_W = (4.214, 4.99)                        # wrist in the v2.2 layout
W0 = P.W_START
dW = (W0[0] - OLD_W[0], W0[1] - OLD_W[1])
YA = P.Y_ARM
S = P.S
j0 = P.joints("start")
E0, W_ = j0["E"], j0["W"]
ARM_LEN = P.L1
FA_Y = 5.0           # forearm sides, outboard of the upper arm (4.5) so the links fold past each other at STOW


def at3(x, y, z):
    return [round(x, 4), round(y, 4), round(z, 4)]


def remove(name):
    parts[:] = [p for p in parts if p["name"] != name]
    byname.pop(name, None)


def add_like(src, name, **changes):
    q = copy.deepcopy(byname[src])
    q.update(name=name, **changes)
    parts.append(q)
    byname[name] = q


# head: everything in the wrist group moves to the new wrist, except what is rebuilt below
rebuilt = {"wrist pin", "wrist fork L", "wrist fork R"}
for p in parts:
    mv = p.get("moves", [])
    mv = [mv] if isinstance(mv, str) else mv
    if "wrist" in mv and p["name"] not in rebuilt:
        x, y, z = p["at"]
        p["at"] = at3(x + dW[0], y, z + dW[1])

# arm sides
ua_mid = ((S[0] + E0[0]) / 2, (S[1] + E0[1]) / 2)
fa_mid = ((E0[0] + W_[0]) / 2, (E0[1] + W_[1]) / 2)
for side, y in (("L", YA), ("R", -YA)):
    byname[f"upper arm link {side}"].update(size=[ARM_LEN, 0.3, 0.8], at=at3(ua_mid[0], y, ua_mid[1]),
                                          rot=[0, round(-j0["alpha"], 4), 0], moves=["shoulder"])
    byname[f"forearm link {side}"].update(size=[ARM_LEN, 0.3, 0.8], at=at3(fa_mid[0], FA_Y * (1 if y > 0 else -1), fa_mid[1]),
                                        rot=[0, round(-j0["beta"], 4), 0], moves=["elbow", "shoulder"])
    byname[f"wrist fork {side}"].update(size=[0.4, 0.3, 3.6], at=at3(W_[0] + 1.2, FA_Y * (1 if y > 0 else -1), W_[1] - 1.8),
                                        moves=["wrist", "elbow", "shoulder"], basis="assumed")

ARM_PIN = 2 * FA_Y + 0.6
byname["shoulder axle"].update(at=at3(0, 0, S[1]), len=2 * YA + 0.4, moves=["shoulder"])
byname["elbow pin"].update(at=at3(E0[0], 0, E0[1]), len=ARM_PIN, moves=["elbow", "shoulder"])
byname["wrist pin"].update(at=at3(W_[0], 0, W_[1]), len=ARM_PIN, moves=["wrist", "elbow", "shoulder"])
byname["wrist pin"]["ok_with"] = {"wrist fork L": "pin through fork", "wrist fork R": "pin through fork",
                                  "forearm link L": "pin through link", "forearm link R": "pin through link"}
byname["elbow pin"]["ok_with"] = {"upper arm link L": "pin through link", "upper arm link R": "pin through link",
                                  "forearm link L": "pin through link", "forearm link R": "pin through link",
                                  "elbow motor": "motor shaft drives the pin"}
byname["shoulder axle"]["ok_with"] = {"shoulder tower": "axle through post top",
                                      "shoulder tower R": "axle through post top",
                                      "upper arm link L": "axle through link", "upper arm link R": "axle through link"}

byname["upper arm link L"]["ok_with"] = {"shoulder axle": "axle through link", "elbow pin": "pin through link",
                                        "shoulder tower": "link pivots on post top"}
byname["upper arm link R"]["ok_with"] = {"shoulder axle": "axle through link", "elbow pin": "pin through link",
                                        "shoulder tower R": "link pivots on post top"}
byname["forearm link L"]["ok_with"] = {"wrist pin": "pin through link", "elbow pin": "pin through link"}
byname["forearm link R"]["ok_with"] = {"wrist pin": "pin through link", "elbow pin": "pin through link"}

# shoulder: two posts at the arm sides (the head passes over y = 0, so no tower there)
byname["shoulder tower"].update(at=at3(0, YA, 5.625), size=[0.59, 0.59, 3.25],
                                ok_with={"shoulder axle": "axle through post top", "upper arm link L": "link pivots on post top"})
add_like("shoulder tower", "shoulder tower R", at=at3(0, -YA, 5.625),
         ok_with={"shoulder axle": "axle through post top", "upper arm link R": "link pivots on post top"})
remove("shoulder bracket")
remove("elbow bracket")
byname["shoulder motor"].update(at=at3(0, 0, 8.6), size=[1.44, 3.94, 1.36])
# shoulder: two 30T:60T stages in series, 4:1. Stage a is static at the tower's front; stage b puts its 60T on the
# shoulder axle, so that gear moves with the arm.
byname["shoulder pinion 30T a"]["at"] = at3(-1.6, 2.3, 6.0)
byname["shoulder gear 60T a"]["at"] = at3(-1.6, 2.3, 7.33)
byname["shoulder pinion 30T b"]["at"] = at3(-1.6, 2.8, 7.33)
byname["shoulder gear 60T b"].update(at=at3(0, 2.8, S[1]), moves=["shoulder"])

# elbow motor and gears on the upper arm, between the arm sides
byname["elbow motor"].update(at=at3(E0[0], 0, E0[1]), size=[1.44, 3.94, 1.36], moves=["shoulder"])
for name, dx, dy, dia in (("elbow pinion 30T a", -0.7, 2.6, 0.97), ("elbow gear 60T a", 0.7, 2.6, 1.85)):
    byname[name].update(at=at3(E0[0] + dx, dy, E0[1] - 0.4), d=dia, moves=["shoulder"])
remove("elbow pinion 30T b")
remove("elbow gear 60T b")

# wrist servo: outside each fork, on the wrist axis; its ears above it
byname["wrist servo"].update(at=at3(W_[0], 5.7, W_[1]), moves=["elbow", "shoulder"])
byname["wrist servo ears"].update(at=at3(W_[0], 5.7, W_[1] + 0.91), moves=["elbow", "shoulder"], ok_with={})

# chassis: rear wheels and axle stubs at -7.0; rails and deck to match
RA = P.REAR_AXLE
for name, dy in (("rear wheel L", 6.3), ("rear wheel R", -6.3)):
    byname[name]["at"] = at3(RA, dy, 1.77)
byname["rear axle"].update(at=at3(RA, 5.55, 1.77), len=2.1,
                           ok_with={"left rail": "axle through rail bearing", "rear wheel L": "axle through hub"})
add_like("rear axle", "rear axle R", at=at3(RA, -5.55, 1.77),
         ok_with={"right rail": "axle through rail bearing", "rear wheel R": "axle through hub"})
for name in ("left rail", "right rail"):
    byname[name].update(size=[13.75, 0.5, 3.0], at=at3(-0.375, byname[name]["at"][1], 2.5))
byname["deck plate"].update(size=[13.75, 11.0, 0.2], at=at3(-0.375, 0, 3.9))

for name in ("blade pusher", "blade rail L", "blade rail R", "blade servo", "blade servo ears",
             "NECTAR N2 lane", "NECTAR N2 tile", "NECTAR N2 flower"):
    remove(name)
# switch: off the centre line, below the head's sweep, clear of the front motors and the battery
byname["switch and bracket"]["at"] = at3(3.5, -3.6, 2.5)

# stop wall: 2.1 in above the floor, so a seated max NECTAR (centre 1.88 above the floor) cannot ride over it
WALL_TOP = 2.1
byname["stop wall"].update(size=[0.07, 8.4, WALL_TOP], at=at3(W0[0] + 3.73, 0, W0[1] - 3.2 + WALL_TOP / 2))

# rear shelf: the rack balls sit on it, 1 in past the rear deck edge, bolted to the deck plate (0.2 in overlap)
add_like("deck plate", "rear shelf", size=[1.2, 11.0, 0.2], at=at3(-7.65, 0, 3.9), basis="assumed", moves=[],
         ok_with={"deck plate": "shelf bolted to the deck plate edge"})
byname["deck plate"]["ok_with"] = {"rear shelf": "shelf bolted to the deck plate edge"}

# hard stop, from the STOW arm: the upper arm rests on a block at each post at STOW and SCOOP.
# No stop at PLACE: the arm passes through vertical on the way from DROP, so a stop there would block the sweep.
ua_under = lambda x: S[1] + x * math.tan(math.radians(j0["alpha"])) - 0.4 / abs(math.cos(math.radians(j0["alpha"])))
st_x0, st_x1 = -2.6, -1.0
st_top = ua_under(-1.0)   # the flat top touches the underside at its front edge, x -1.0
add_like("shoulder tower", "shoulder stop L", size=[st_x1 - st_x0, 0.6, st_top - S[1]],
         at=at3((st_x0 + st_x1) / 2, YA, S[1] + (st_top - S[1]) / 2), basis="assumed", moves=[],
         ok_with={})
add_like("shoulder tower", "shoulder stop R", size=[st_x1 - st_x0, 0.6, st_top - S[1]],
         at=at3((st_x0 + st_x1) / 2, -YA, S[1] + (st_top - S[1]) / 2), basis="assumed", moves=[],
         ok_with={})
byname["shoulder tower"]["ok_with"] = {"shoulder axle": "axle through post top", "upper arm link L": "link pivots on post top"}
byname["shoulder tower R"]["ok_with"] = {"shoulder axle": "axle through post top", "upper arm link R": "link pivots on post top"}

# rack: on the deck at the rear, clear of the head and the mouth wedge
byname["ball B rack"]["at"] = at3(-6.6, 5.1, 5.4)
byname["ball C rack"]["at"] = at3(-6.6, -5.1, 5.4)
byname["ball A rack"]["at"] = at3(-6.6, 0, 5.4)

# trap and blade servos: long axis across the robot, so the rear end stays behind the blade's rest face
for name in ("trap servo",):
    byname[name].update(size=[0.79, 1.58, 1.72], at=at3(W0[0] - 5.2, byname[name]["at"][1], byname[name]["at"][2]))
for name in ("trap servo ears",):
    byname[name].update(size=[0.79, 2.15, 0.1], at=at3(W0[0] - 5.2, byname[name]["at"][1], byname[name]["at"][2]))

# SCOOP: the one NECTAR waits on the LZ tile, behind the mouth (N1 is the only capture)
# SCOOP capture balls: on the tiles, just behind the mouth wedge, not under the folded head
xs = P.POSES["scoop"][0]
byname["NECTAR N1 tile"]["at"] = at3(xs - 8.0, 0, 1.8)


def pose_moves(name):
    r = P.layout_rot(P.deltas(name))
    return {"shoulder": {"rot": [0, round(r["shoulder"], 4), 0], "about": [0, 0, S[1]]},
            "elbow": {"rot": [0, round(r["elbow"], 4), 0], "about": at3(E0[0], 0, E0[1])},
            "wrist": {"rot": [0, round(r["wrist"], 4), 0], "about": at3(W_[0], 0, W_[1])}}


poses = {}
for name in P.POSES:
    old = spec["poses"][name]
    new = {}
    if name != "start":
        new["moves"] = pose_moves(name)
        for trap in ("trapL", "trapR"):
            if trap in old.get("moves", {}):
                new["moves"][trap] = old["moves"][trap]
    # hand-overs, one ball state per pose: D lane -> D tile (drop); N1 LZ tile -> N1 lane (capture) -> N1 flower (release)
    FLOWER = ["flower backstop", "flower top ring", "flower middle ring", "flower lower ring", "NECTAR N1 flower"]
    hide = {
        "start": FLOWER + ["NECTAR N1 lane", "NECTAR N1 tile", "POLLEN D tile"],
        "drop": FLOWER + ["POLLEN D lane", "NECTAR N1 lane", "NECTAR N1 tile"],
        "half": FLOWER + ["POLLEN D lane", "NECTAR N1 lane", "NECTAR N1 tile"],
        "scoop": FLOWER + ["POLLEN D lane", "NECTAR N1 lane"],
        "place": ["NECTAR N1 tile", "POLLEN D lane", "NECTAR N1 flower", "POLLEN D tile"],
        "score": ["NECTAR N1 lane", "NECTAR N1 tile", "POLLEN D lane", "POLLEN D tile"],
    }[name]
    new["hide"] = hide
    poses[name] = new

# ok_with only names parts that exist, and only real joints: drop entries left over from v2.2
names = {p["name"] for p in parts} | {"wrist servo", "forearm link L"}
for p in parts:
    if p.get("ok_with"):
        p["ok_with"] = {k: v for k, v in p["ok_with"].items() if k in {q["name"] for q in parts} | {"front", "frame", "shaft"} and "bracket" not in v and "elbow bracket" not in k}
    if p["name"].startswith("forearm link"):
        p["ok_with"] = {k: v for k, v in p.get("ok_with", {}).items() if k != "wrist servo"}
out = {"concept": spec["concept"], "parts": parts, "poses": poses}
(folder / "layout.json").write_text(json.dumps(out, indent=1) + "\n")
print("wrote", folder / "layout.json", len(parts), "parts,", len(poses), "poses")
