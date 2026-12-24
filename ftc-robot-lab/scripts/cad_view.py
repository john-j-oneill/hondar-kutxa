#!/usr/bin/env python3
"""Put mechanisms' CAD into one web page that works offline.

    python3 scripts/cad_view.py OUT.html teams/<TEAM>/<GAME>/designs/<concept> ... [--shots DIR [--poses A,B] | --clean DIR]

Run scripts/cad.py on each first. --shots also saves pictures of every pose (needs node and Playwright), and
--poses only of those whose name contains A or B. A picture takes a few seconds. --clean DIR saves one plain picture
of each folder's first pose instead, for the report.
"""
import json, subprocess, sys
from pathlib import Path

from layout_view import HERE, SHOT


def label(f):
    team, _, _, *rest = f.parts[f.parts.index("teams") + 1:]
    return f"{team.capitalize()}: {', '.join(rest).replace('-', ' ')}"


a = sys.argv[1:]
shots = clean = None
for flag in ("--shots", "--clean"):
    if flag in a:
        i = a.index(flag)
        shots, clean = Path(a[i + 1]).resolve(), flag == "--clean"
        del a[i:i + 2]
want = [""]
if "--poses" in a:
    i = a.index("--poses")
    want = a[i + 1].split(",")
    del a[i:i + 2]
if len(a) < 2:
    sys.exit(__doc__)
out, folders = Path(a[0]), [Path(f).resolve() for f in a[1:]]
data = [json.loads((f / "cad/view.json").read_text()) | {"label": label(f)} for f in folders]
page = (HERE / "cad_view.html").read_text().replace("/*DATA*/", json.dumps(data).replace("</", "<\\/"))
out.write_text(page.replace("/*BUNDLE*/", (HERE / "vendor/three-bundle.js").read_text().replace("</script", "<\\/script")))
if shots:
    shots.mkdir(parents=True, exist_ok=True)
    jobs = [f"{f.name}-{p.replace('/', '-')}-{v}|r={i}&p={p}&v={v}" + ("&s=1" if v == "cut" else "") for i, (f, d) in enumerate(zip(folders, data))
            for p in d["poses"] if any(w in p for w in want) for v in ("corner", "back", "cut")]
    if clean:
        jobs = [f"{label(f).split(': ')[1].replace(', ', '-').replace(' ', '-')}|r={i}&p={next(iter(d['poses']))}&v=corner&n=1" for i, (f, d) in enumerate(zip(folders, data))]
    subprocess.run(["node", "-e", SHOT, "x", str(out.resolve()), str(shots), *jobs], check=True)
