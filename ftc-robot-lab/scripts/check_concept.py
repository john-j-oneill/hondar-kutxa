#!/usr/bin/env python3
"""Check a robot concept's numbers against the game's limits and the team's.

    python3 scripts/check_concept.py teams/<TEAM>/<GAME>/designs/<concept> games/<GAME>

games/<GAME>/limits.json says which fact holds each limit, for example
{"motors": "robot-01", "start_in": ["robot-02", "robot-03", "robot-04"]}.
Sizes are width, length, height in inches; a plain number stands for a limit the game doesn't set. Limits in the brief come from its "must" lines.
Exits 1 if anything is over a limit or missing.
"""
import json, sys
from pathlib import Path

FILES = ("concept.md", "sketch.svg", "notes.md")
KEYS = ("strategy", "start_in", "max_in", "holds", "motors", "servos", "path", "bought", "printed", "airborne", "software")


def lines(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def main(folder, game):
    bad = [f"missing {f}" for f in FILES if not (folder / f).exists()]
    try:
        c = json.loads((folder / "concept.json").read_text())
    except (OSError, ValueError) as e:
        sys.exit(f"concept.json: {e}")
    if gone := [k for k in KEYS if k not in c]:
        sys.exit(f"concept.json has no {', '.join(gone)}")

    facts = {r["id"]: r["value"] for f in (game / "facts").glob("*.jsonl") for r in lines(f) if "id" in r}
    limits = json.loads((game / "limits.json").read_text())
    value = lambda ref: [facts.get(i, i) for i in ref] if isinstance(ref, list) else facts[ref]
    count = {k: sum(x["qty"] for x in c[k]) for k in ("motors", "servos")} | {"holds": c["holds"]}
    for k, n in count.items():
        caps = [(value(limits[k]), "game")] if k in limits else []
        caps += [(r["value"], r["id"]) for r in lines(folder.parents[2] / "brief.jsonl")
                 if r["kind"] == "must" and r.get("op") == "max" and r.get("unit") == k]
        for cap, who in caps:
            print(f"{k}: {n} of {cap} ({who})")
            if n > cap:
                bad.append(f"{k}: {n} is over {cap} ({who})")
    for k in ("start_in", "max_in"):
        cap, size = value(limits[k]), c[k]
        flat = lambda s: sorted(s[:2]) + [s[2]]  # width and length can swap; height can't
        print(f"{k}: {size} in {cap}")
        if any(a > b for a, b in zip(flat(size), flat(cap))):
            bad.append(f"{k}: {size} doesn't fit in {cap}")
    if any(a > b for a, b in zip(c["start_in"], c["max_in"])):
        bad.append("max_in is smaller than start_in")
    if c["airborne"] and not (folder / "flight.json").exists():
        bad.append("a game piece flies, so flight.json is needed: see scripts/flight.py")
    for x in c["bought"]:
        if not x.get("source"):
            bad.append(f"bought part with no source: {x.get('what')}")
    print(f"path: {len(c['path'])} steps; printed: {sum(p['qty'] * p['grams'] for p in c['printed'])} g")
    print("\n".join(bad) or "0 problems")
    return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
