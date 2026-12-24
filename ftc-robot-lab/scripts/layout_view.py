#!/usr/bin/env python3
"""Put 3D layouts into one web page that works offline.

    python3 scripts/layout_view.py games/<GAME> OUT.html teams/<TEAM>/<GAME>/designs/<concept> ...

Run scripts/layout.py on each first. Optional, both need node and Playwright: --shots DIR saves pictures of
every pose; --clean DIR saves one plain picture per concept, for the report.
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHOT = """const {chromium}=require('playwright');(async()=>{const [page,dir,...jobs]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:760},deviceScaleFactor:2});for(const j of jobs){const [n,h]=j.split('|');await p.goto('about:blank');await p.goto('file://'+page+'#'+h);await p.waitForTimeout(400);await p.screenshot({path:dir+'/'+n+'.png'})}await b.close()})()"""


def main(args):
    shots = clean = None
    for flag in ("--shots", "--clean"):
        if flag in args:
            i = args.index(flag)
            shots, clean = Path(args[i + 1]).resolve(), flag == "--clean"
            del args[i:i + 2]
    game, out, folders = Path(args[0]), Path(args[1]), [Path(a).resolve() for a in args[2:]]
    facts = {r["id"]: r.get("value") for f in (game / "facts").glob("*.jsonl")
             for r in map(json.loads, filter(str.strip, f.read_text().splitlines())) if "id" in r}
    limits = json.loads((game / "limits.json").read_text())
    data = [json.loads((f / "layout.json").read_text()) | {"label": f"{f.parents[2].name.capitalize()}: {f.name.replace('-', ' ')}"}
            | {"clashes": json.loads((f / "clashes.json").read_text())}
            | {k: [facts.get(i, i) for i in limits[k]] for k in ("start_in", "max_in")} for f in folders]
    page = (HERE / "layout_view.html").read_text()
    page = page.replace("/*DATA*/", json.dumps(data).replace("</", "<\\/"))
    page = page.replace("/*BUNDLE*/", (HERE / "vendor" / "three-bundle.js").read_text().replace("</script", "<\\/script"))
    out.write_text(page)
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
        jobs = [f"{f.parents[2].name}-{f.name}-{p}-{v}|r={i}&p={p}&v={v}" for i, (f, d) in enumerate(zip(folders, data))
                for p in d["poses"] for v in ("corner", "side")]
        if clean:
            jobs = [f"{f.name}|r={i}&p=start&v=corner&n=1" for i, f in enumerate(folders)]
        subprocess.run(["node", "-e", SHOT, "x", str(out.resolve()), str(shots), *jobs], check=True)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(sys.argv[1:])
