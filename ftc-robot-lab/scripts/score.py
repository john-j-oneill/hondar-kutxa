#!/usr/bin/env python3
"""Check scorecard weights, or add up scorecard totals. Knows nothing about any particular game.

    python3 scripts/score.py teams/<TEAM>/<GAME>/weights.json           stage 1: {"A": 25, ...}
    python3 scripts/score.py teams/<TEAM>/<GAME>/designs/scores.json    stage 3

{"weights": {"A": 25, ...},
 "round": 1,                         optional: decimals for each score after the share
 "shared": ["C5"], "share": {...},   optional: criteria multiplied by a concept's share
 "scores": {"concept": {"A": 4, ...}},
 "what_if": {"label": {"concept": {"A": 3}}}}    changed scores only

Total = sum of weight x score / 5. Exits 1 if the weights don't add up to 100, or if
scores.json's weights differ from the frozen weights.json.
"""
import json, sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit(__doc__)
path = Path(sys.argv[1])
d = json.loads(path.read_text())
W = d["weights"] if "weights" in d else d
if not W or not all(type(w) in (int, float) and w > 0 for w in W.values()):
    sys.exit("every weight must be a number above 0")
if abs(sum(W.values()) - 100) > 1e-6:
    sys.exit(f"the weights add up to {sum(W.values()):g}, not 100: " + ", ".join(f"{k} {w:g}" for k, w in W.items()))
if "scores" not in d:
    print(f"{len(W)} weights, adding up to 100")
    sys.exit()
frozen = path.resolve().parent.parent / "weights.json"
if frozen.exists() and json.loads(frozen.read_text()) != W:
    sys.exit(f"these weights differ from the frozen ones in {frozen}")
S = d["scores"]


def total(c, s):
    if set(s) != set(W):
        sys.exit(f"{c}: scores {sorted(s)} don't match the weights {sorted(W)}")
    out = {}
    for k, v in s.items():
        if not 0 <= v <= 5:
            sys.exit(f"{c} {k}: {v} is outside 0 to 5")
        if k in d.get("shared", []):
            v = round(v * d["share"][c] + 1e-9, d.get("round", 1))
        out[k] = v
    return out, sum(W[k] * v / 5 for k, v in out.items())


print("| Concept | " + " | ".join(f"{k} ({w})" for k, w in W.items()) + " | Total |")
print("|---" * (len(W) + 2) + "|")
for c, (s, t) in sorted(((c, total(c, s)) for c, s in S.items()), key=lambda x: -x[1][1]):
    print(f"| {c} | " + " | ".join(f"{s[k]:g}" for k in W) + f" | **{t:.1f}** |")
for label, ch in d.get("what_if", {}).items():
    print(f"\n{label}")
    for c, x in ch.items():
        print(f"  {c}: {total(c, S[c])[1]:.1f} -> {total(c, {**S[c], **x})[1]:.1f}")
