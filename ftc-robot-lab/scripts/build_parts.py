#!/usr/bin/env python3
"""Add up what a team owns: the parts and kits named in its brief.

    python3 scripts/build_parts.py teams/<TEAM>

Reads the "have" lines in brief.jsonl and the kits in inventory/kits/.
Writes teams/<TEAM>/parts.csv, with the vendor's description where a kit list has one. Exits 1 if a kit has no parts list yet.
"""
import csv, json, sys
from pathlib import Path


def main(team):
    kits = Path(__file__).resolve().parent.parent / "inventory" / "kits"
    parts, missing = {}, []
    vendor = {k["part_number"]: k for f in kits.glob("*.csv") for k in csv.DictReader(f.open()) if k["part_number"]}

    def add(number, name, category, qty, origin):
        row = parts.setdefault(number or name, [category, number or "?", name, 0, []])
        row[0] = row[0] or category
        row[3] += qty
        row[4].append(f"{qty} {origin}")

    for line in (team / "brief.jsonl").read_text().splitlines():
        r = json.loads(line) if line.strip() else {}
        if r.get("kind") != "have":
            continue
        if not r.get("kit"):
            v = vendor.get(r.get("part"), {})
            add(r.get("part"), v.get("description", r["what"]), v.get("category", ""), int(r["value"]), r["id"])
        elif not (f := kits / f"{r['kit']}.csv").exists():
            missing.append(r["kit"])
        else:
            for k in csv.DictReader(f.open()):
                add(k["part_number"], k["description"], k["category"],
                    int(k["qty"]) * int(r["value"]), f"{r['id']} {r['kit']}")
    with open(team / "parts.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("category", "part_number", "description", "qty", "from"))
        w.writerows((*p[:4], " + ".join(p[4])) for p in parts.values())
    print(f"{len(parts)} kinds of part")
    for k in missing:
        print(f"no parts list for kit: inventory/kits/{k}.csv")
    return bool(missing)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1])))
