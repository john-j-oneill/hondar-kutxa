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

    concepts = sorted(p.parent.relative_to(work) for p in work.glob("teams/*/*/designs/*/layout.json"))
    if not concepts:
        sys.exit("no saved layouts to compare with")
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

    def pdf():
        r = run("pdftotext", "-v")
        report("PDF      pdftotext runs", r.returncode == 0, r.stderr.splitlines()[0] if r.stderr else "")

    def facts(text):
        g = text.parent.parent.relative_to(work)
        r = script("check_facts", "quotes", g)
        report(f"facts    {g.name} quotes match the manual", r.returncode == 0, r.stdout.strip()[-200:] if r.returncode else "")

    with ThreadPoolExecutor(4) as pool:
        jobs = [pool.submit(cad), pool.submit(pdf)]
        jobs += [pool.submit(numbers, p) for p in concepts]
        jobs += [pool.submit(facts, p) for p in sorted(work.glob("games/*/manual/text"))]
        for j in jobs:
            j.result()

print("all good" if not bad else f"{bad} failed")
sys.exit(bool(bad))
