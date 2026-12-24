#!/usr/bin/env python3
"""Download vendors' part models and drawings, and measure them.

    python3 scripts/library.py                    everything in inventory/library.csv
    python3 scripts/library.py REV-31-1387 ...    only these
    python3 scripts/library.py --add REV-41-1431 1309-0016-2005
                                                  add REV or goBILDA parts, if the vendor has files, then fetch

Files land in inventory/library/, which Git ignores: they belong to the vendor. A file you put there
yourself, named <part number>.STEP or .pdf, is used as it is. Each model is measured into <part number>.json:
its size and every round hole and boss, in the model's own axes. Exits 1 if a file is missing or has changed.
"""
import csv, hashlib, io, json, re, subprocess, sys, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

INV = Path(__file__).resolve().parent.parent / "inventory"
LIST, LIB = INV / "library.csv", INV / "library"
COLS = ["part_number", "file", "url", "inside_zip", "sha256"]
REV = "https://www.revrobotics.com/content"
GOBILDA = "https://www.gobilda.com/content/step_files"


def get(url):
    r = subprocess.run(["curl", "-sfL", "-A", "Mozilla/5.0", "-m", "60", url], capture_output=True)
    return r.stdout if r.returncode == 0 else b""


def real(data, name):
    return data[:4] == b"%PDF" if name.lower().endswith("pdf") else data[:9] == b"ISO-10303"


def offered(n):
    """The files a vendor has for a part number: (file name here, url, name inside the zip)."""
    if re.fullmatch(r"\d{4}-\d{4}-\d{4}", n):
        data = get(url := f"{GOBILDA}/{n}.zip")
        if data[:2] != b"PK":
            return []
        inside = [i for i in zipfile.ZipFile(io.BytesIO(data)).namelist() if i.lower().endswith((".step", ".stp"))]
        inside = [i for i in inside if "joined" not in i] or inside     # "joined" is the same part as one lump
        if len(inside) == 1:
            return [(f"{n}.STEP", url, inside[0])]
        return [(f"{n}_{Path(i).stem.replace(' assembly', '').replace(' ', '-')}.STEP", url, i) for i in inside]
    urls = (f"{n}.STEP", f"{REV}/cad/{n}.STEP"), (f"{n}.pdf", f"{REV}/docs/{n}-DR.pdf")
    return [(f, u, "") for f, u in urls if real(get(u), f)]


def fetch(row):
    """Returns (row, problem)."""
    f = LIB / row["file"]
    data = f.read_bytes() if f.exists() else b""
    if not data:
        data = get(row["url"]) if row["url"] else b""
        if row["inside_zip"] and data:
            data = zipfile.ZipFile(io.BytesIO(data)).read(row["inside_zip"])
        if not real(data, row["file"]):
            return row, f"{row['file']}: can't get it from {row['url'] or 'anywhere: add it by hand'}"
        f.write_bytes(data)
    h = hashlib.sha256(data).hexdigest()
    if row["sha256"] and h != row["sha256"]:
        return row, f"{row['file']}: not the file measured before. Check the sizes taken from it, then clear its sha256"
    return row | {"sha256": h}, None


def measure(f):
    from build123d import GeomType, import_step
    out = f.with_suffix(".json")
    if out.exists() and out.stat().st_mtime > f.stat().st_mtime:
        return
    s = import_step(str(f))
    size = lambda b: {"min": [round(v, 2) for v in b.min], "max": [round(v, 2) for v in b.max], "size": [round(v, 2) for v in b.size]}
    seen = {}
    for x in s.faces().filter_by(GeomType.CYLINDER):
        ax, b = x.axis_of_rotation, x.bounding_box()
        d = [abs(v) for v in ax.direction]
        if max(d) < 0.999:
            continue   # not along a main axis
        i = d.index(max(d))
        mid = [round(v, 1) for v in ax.position]
        mid[i] = None
        u, v = 0.5, 0.5
        p = x.position_at(u, v)
        out_ = [tuple(p)[k] - tuple(ax.position)[k] for k in range(3)]
        n = tuple(x.normal_at(p))
        hole = sum(a * c for k, (a, c) in enumerate(zip(n, out_)) if k != i) < 0
        k = ("hole" if hole else "boss", round(2 * x.radius, 2), "XYZ"[i], tuple(mid))
        lo, hi = tuple(b.min)[i], tuple(b.max)[i]
        a = seen.setdefault(k, [lo, hi, 0.0])
        a[0], a[1], a[2] = min(a[0], lo), max(a[1], hi), a[2] + x.area
    # a fillet or a rounded corner is also a cylinder: keep those that go most of the way round
    round_ = [{"kind": k[0], "diameter": k[1], "along": k[2], "at": list(k[3]), "from": round(a[0], 2), "to": round(a[1], 2)}
              for k, a in seen.items() if a[2] > 0.6 * 3.1416 * k[1] * max(a[1] - a[0], 0.01)]
    solids = sorted(s.solids(), key=lambda x: -x.volume)
    out.write_text(json.dumps({"file": f.name, "overall": size(s.bounding_box()), "solids": len(solids),
                               "largest": [size(x.bounding_box()) | {"volume_mm3": round(x.volume)} for x in solids[:12]],
                               "round": sorted(round_, key=lambda r: (r["kind"], r["along"], -r["diameter"], str(r["at"])))}, indent=1) + "\n")


def main(args):
    LIB.mkdir(exist_ok=True)
    rows = list(csv.DictReader(LIST.open())) if LIST.exists() else []
    if "--add" in args:
        args.remove("--add")
        with ThreadPoolExecutor(4) as pool:
            for n, found in zip(args, pool.map(offered, args)):
                rows += [dict(zip(COLS, (n, f, u, i, ""))) for f, u, i in found if not any(r["file"] == f for r in rows)]
                if not any(r["part_number"] == n for r in rows):
                    print(f"{n}: got no files for that number. The vendor has none, or the network refuses its site")
    want = [r for r in rows if not args or r["part_number"] in args]
    with ThreadPoolExecutor(6) as pool:
        got = list(pool.map(fetch, want))
    new = {r["file"]: r for r, _ in got}
    rows = [new.get(r["file"], r) for r in rows]
    with LIST.open("w", newline="") as f:
        w = csv.DictWriter(f, COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r["file"]))
    names = [LIB / r["file"] for r, p in got if not p and r["file"].endswith("STEP")]
    names += [f for f in LIB.glob("*.STEP") if f not in names and (not args or f.stem in args)]
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(measure, names))
    bad = [p for _, p in got if p]
    print("\n".join(bad) or f"{len(got)} files, {len(names)} models measured")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
