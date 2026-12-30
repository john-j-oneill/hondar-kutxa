#!/usr/bin/env python3
"""Work out the scorecard's formula scores from figures.json and counts.json (the reviewer's counts).

    python3 teams/outreach/swerve-module/score_designs.py

Straight line between anchors, rounded to 0.5, then deductions, kept within 0 to 5. Deductions for
shoulds and the five C6 checks are judged, so they come from judged.json if it's there.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
W = json.loads((HERE / "weights.json").read_text())


def raw(x, a0, a3, a5):
    up = a5 > a0
    f = (lambda v: v) if up else (lambda v: -v)
    x, a0, a3, a5 = map(f, (x, a0, a3, a5))
    return 0 if x <= a0 else 5 if x >= a5 else 3 * (x - a0) / (a3 - a0) if x <= a3 else 3 + 2 * (x - a3) / (a5 - a3)


half = lambda v: int(v * 2 + 0.5) / 2
keep = lambda v: max(0, min(5, v))


def score(f, n, j):
    s = {}
    s["C1"] = half(raw(n["steps"], 150, 90, 60)) - 0.5 * max(0, n["hard"] - 3)
    hours = f["filament_g"] / 1.27 * 1000 / 12 / 3600
    s["C2"] = half((raw(n["lines"], 23, 17, 13) + raw(n["support"] + max(0, n["fits"] - 3), 8, 3, 1) + raw(hours, 35, 20, 12)) / 3)
    s["C3"] = half(raw(f["pointing_error_deg"], 4.5, 3.0, 2.0))
    s["C4"] = half(raw(f["t90_driving_s"] or 9, 0.80, 0.50, 0.36)) - (0 if f["holds_full_push"] else 1)
    s["C5"] = half(raw(f["square_mm"], 100, 94, 90)) - (1 if f["height_mm"] > 155 else 0)
    s["C6"] = sum(j.get("C6", []))
    return {k: keep(v - j.get("off", {}).get(k, 0)) for k, v in s.items()}


if __name__ == "__main__":
    counts = json.loads((HERE / "designs/counts.json").read_text())
    jp = HERE / "designs/judged.json"
    judged = json.loads(jp.read_text()) if jp.exists() else {}
    for d, n in counts.items():
        s = score(json.loads((HERE / "designs" / d / "figures.json").read_text())["figures"], n, judged.get(d, {}))
        print(f"{d:24}", "  ".join(f"{k} {v:.1f}" for k, v in s.items()), f"  total {sum(W[k] * v / 5 for k, v in s.items()):.1f}")
