#!/usr/bin/env python3
"""Check that this computer's tools give the same results as the saved ones.

    python3 scripts/selfcheck.py

Reruns saved work in a temporary copy, so nothing here changes. Exits 1 on a difference.
"""
import json, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bad = 0


def report(name, ok, why=""):
    global bad
    bad += not ok
    print(("ok    " if ok else "FAIL  ") + name + (f": {why}" if why else ""))


def run(*cmd):
    try:
        return subprocess.run([str(c) for c in cmd], cwd=work, capture_output=True, text=True)
    except OSError as e:
        return subprocess.CompletedProcess(cmd, 127, "", str(e))


def script(name, *args):
    return run(sys.executable, f"scripts/{name}.py", *args)


with tempfile.TemporaryDirectory() as t:
    work = Path(t) / "lab"
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("layout", ".git", ".opencode", "*_3d.html"))
    print("python", sys.version.split()[0], "| build123d", version("build123d"), "| node", run("node", "--version").stdout.strip())

    concepts = sorted(p.parent.relative_to(work) for p in work.glob("teams/*/*/designs/*/layout.json")
                      if (p.parents[1] / "stage3.md").exists())      # a run that stopped halfway has unfinished layouts
    robots = sorted(work.glob("teams/*/*/designs/*/cad/report.json"))[-1:]
    if not concepts and not robots:
        sys.exit("no saved CAD to compare with")
    if concepts:
        c = concepts[0]
        saved = json.loads((work / c / "clashes.json").read_text())
        (work / c / "clashes.json").unlink()

    def numbers(p):
        r = script("check_concept", p, f"games/{p.parts[2]}")
        report(f"numbers  {p.parts[1]}/{p.name}", r.returncode == 0, (r.stdout + r.stderr).strip()[-300:] if r.returncode else "")

    def cad():
        r = script("layout", c, f"games/{c.parts[2]}")
        new = work / c / "clashes.json"
        report(f"CAD      {c.name} gives the saved overlaps", new.exists() and json.loads(new.read_text()) == saved, "" if new.exists() else r.stderr[-300:])
        report("CAD      STEP files written", any((work / c / "layout").glob("*.step")))
        r = script("layout_view", f"games/{c.parts[2]}", "view.html", c, "--shots", "shots")
        report("viewer   pictures drawn", r.returncode == 0 and any((work / "shots").glob("*.png")), r.stderr.strip()[-300:])

    def mechanism(folder):
        old = json.loads((folder / "report.json").read_text())
        r = script("cad", folder.parent.relative_to(work))
        new = json.loads((folder / "report.json").read_text())
        same = all(old[k] == new[k] for k in ("problems", "notes"))
        report(f"CAD      {folder.parent.name} mechanism gives the saved overlaps", same, "" if same else (r.stdout + r.stderr).strip()[-300:])
        a, b = old["total"]["grams"], new["total"].get("grams", 0)
        report(f"slicer   {folder.parent.name} filament within 2% of the saved {a} g", abs(a - b) <= a * 0.02, f"{b} g")
        r = script("cad_view", "cad.html", folder.parent.relative_to(work), "--clean", "cadshots")
        report("viewer   CAD picture drawn", r.returncode == 0 and any((work / "cadshots").glob("*.png")), r.stderr.strip()[-300:])

    def strength():
        r = run("ccx", "-v")
        report("FEA      CalculiX runs", "Version" in r.stdout, r.stdout.strip() or r.stderr[-200:])
        r = run(sys.executable, "-c", "import gmsh; gmsh.initialize(); gmsh.model.occ.addBox(0,0,0,1,1,1); gmsh.model.occ.synchronize(); gmsh.model.mesh.generate(3)")
        report("FEA      gmsh meshes a box", r.returncode == 0, r.stderr.strip()[-200:])

    def code():
        r = script("code", "scripts/ftcsim/example")
        report("Java     compiles against the FTC SDK and runs on the pretend robot", r.returncode == 0, (r.stdout + r.stderr).strip()[-300:] if r.returncode else "")

    def flight():
        r = script("flight", "--test")
        report("flight   matches sums done by hand", r.returncode == 0, r.stdout.strip()[-300:] if r.returncode else "")

    def launch():
        r = script("launch", "--test")
        report("launch   good and bad launchers are told apart", r.returncode == 0, r.stdout.strip()[-300:] if r.returncode else "")

    def pdf():
        r = run("pdftotext", "-v")
        report("PDF      pdftotext runs", r.returncode == 0, r.stderr.splitlines()[0] if r.stderr else "")

    def facts(text):
        g = text.parent.parent.relative_to(work)
        r = script("check_facts", "quotes", g)
        report(f"facts    {g.name} quotes match the manual", r.returncode == 0, r.stdout.strip()[-200:] if r.returncode else "")

    with ThreadPoolExecutor(4) as pool:
        jobs = [pool.submit(pdf), pool.submit(flight), pool.submit(launch), pool.submit(code), pool.submit(strength)] + ([pool.submit(cad)] if concepts else [])
        jobs += [pool.submit(mechanism, p.parent) for p in robots]
        jobs += [pool.submit(numbers, p) for p in concepts]
        jobs += [pool.submit(facts, p) for p in sorted(work.glob("games/*/manual/text"))]
        for j in jobs:
            j.result()

print("all good" if not bad else f"{bad} failed")
sys.exit(bool(bad))
