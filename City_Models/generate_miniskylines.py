"""Generate MiniSkylines workspace files from the Map2Model location configs.

Map2Model (map2model.com) shut down, so this converts each hexagon in
Locations/*.json into a workspace for MiniSkylines (miniskyline.com/map).
MiniSkylines selects a rectangle, so each hexagon becomes its bounding box
(optionally grown by --scale). All model settings come from the template,
a workspace exported from the MiniSkylines app.

Usage: python generate_miniskylines.py [--src DIR] [--template FILE]
                                       [--out DIR] [--scale FACTOR]
"""
import argparse
import copy
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ring_bounds(ring):
    lons = [p[0] for p in ring]
    lats = [p[1] for p in ring]
    return min(lats), min(lons), max(lats), max(lons)


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def build(template, name, south, west, north, east):
    doc = copy.deepcopy(template)
    doc["createdAt"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    ws = doc["workspace"]
    ws["bounds"] = {"south": south, "west": west, "north": north, "east": east}
    ws["mapView"]["center"] = {"lat": (south + north) / 2, "lng": (west + east) / 2}
    ws["outputName"] = slug(name)
    # Keep the edit history's selection in step with the new bounds.
    for rev in ws.get("advancedEdits", {}).get("revisions", []):
        sel = rev.get("baseSourceIdentity", {}).get("selectionIdentity", {})
        if "boundsE7" in sel:
            sel["boundsE7"] = {k: round(v * 1e7) for k, v in ws["bounds"].items()}
    return doc


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--src", default=HERE / "Locations", type=Path)
    ap.add_argument("--template", default=HERE / "miniskylines_template.json", type=Path)
    ap.add_argument("--out", default=HERE / "MiniSkylines", type=Path)
    ap.add_argument("--scale", default=1.0, type=float,
                    help="grow each box about its center by this factor")
    args = ap.parse_args()

    template = json.loads(args.template.read_text())
    args.out.mkdir(parents=True, exist_ok=True)
    for src in sorted(args.src.glob("*.json")):
        ring = json.loads(src.read_text())["areaPolygon"]["coordinates"][0]
        s, w, n, e = ring_bounds(ring)
        cy, cx = (s + n) / 2, (w + e) / 2
        hy, hx = (n - s) / 2 * args.scale, (e - w) / 2 * args.scale
        doc = build(template, src.stem, cy - hy, cx - hx, cy + hy, cx + hx)
        dest = args.out / f"{slug(src.stem)}.miniskylines.json"
        dest.write_text(json.dumps(doc, indent=2) + "\n")
        print(f"{src.name} -> {dest.name}")


if __name__ == "__main__":
    main()
