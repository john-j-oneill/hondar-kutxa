#!/usr/bin/env python3
"""Remove a finished team's working files, so only the chosen robot and its report are left.

    python3 scripts/tidy.py teams/<TEAM>/<GAME> [--do]

Without --do it only lists them. Keeps README.md, report.pdf, prices.csv, and the chosen design's cad/ and robot/ without their reviews.
The chosen design is the one with a robot/robot.json. Everything stays in Git's history, so --do refuses unless all of it
is committed and pushed. Then it lists what's left that still mentions a file that's gone.
"""
import re, shutil, subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if a != "--do"]
if len(args) != 1:
    sys.exit(__doc__)
home = Path(args[0]).resolve()


def git(*a):
    return subprocess.run(["git", "-C", str(LAB), *a], capture_output=True, text=True, check=True).stdout.strip()


chosen = [p.parent.parent for p in home.glob("designs/*/robot/robot.json")]
if len(chosen) != 1:
    sys.exit(f"expected one finished robot in {home}, found {len(chosen)}")
if not all((home / f).is_file() for f in ("README.md", "report.pdf")):
    sys.exit("write README.md and report.pdf first")
c = chosen[0]
top = Path(git("rev-parse", "--show-toplevel"))
files = [top / f for f in git("ls-files", "--full-name", str(home)).splitlines()]


def keep(f):
    if f.parent == home:
        return f.name in ("README.md", "report.pdf", "prices.csv")     # robot.py reads the prices
    if "reviews" in f.relative_to(home).parts:
        return False
    return (c / "cad") in f.parents or (c / "robot") in f.parents


go = [f for f in files if not keep(f)]
if "--do" not in sys.argv:
    seen = {}
    for f in go:
        r = f.relative_to(home)
        k = "/".join(r.parts[:2]) + "/" if r.parts[0] == "designs" and len(r.parts) > 2 and r.parts[1] != c.name else str(r)
        seen[k] = seen.get(k, 0) + 1
    print("\n".join(f"{n:4}  {k}" for k, n in seen.items()))
    print(f"would remove {len(go)} files, keep {len(files) - len(go)}")
    sys.exit()

if git("status", "--porcelain", "--", str(home)):
    sys.exit("commit first: there are changes that Git hasn't saved")
try:
    ahead = git("rev-list", "--count", "@{upstream}..HEAD")
except subprocess.CalledProcessError:
    sys.exit("push first: this branch isn't on the server")
if ahead != "0":
    sys.exit("push first: the server doesn't have the latest commit")
print("before tidying:", git("rev-parse", "--short", "HEAD"))
for i in range(0, len(go), 200):
    git("rm", "-q", "--", *map(str, go[i:i + 200]))
print(f"removed {len(go)} files, kept {len(files) - len(go)}")
for d in home.glob("designs/*/layout"):      # rebuilt files that Git ignores
    shutil.rmtree(d)
for d in home.glob("designs/*"):
    if d.is_dir() and not any(d.iterdir()):
        d.rmdir()

names = {p.name for p in LAB.rglob("*") if p.is_file() and ".git" not in p.parts}
gone = {f.name for f in go} - names
bad = 0
for f in files:
    if f.exists() and f.suffix in (".md", ".py", ".java", ".json"):
        for n, line in enumerate(f.read_text(errors="ignore").splitlines(), 1):
            for w in re.findall(r"[\w./-]+\.(?:md|json|csv|svg|jpg)\b", line):
                broken = f.suffix == ".md" and f"]({w})" in line and not (f.parent / w).exists()
                if broken or "reviews/" in w or Path(w).name in gone:
                    bad += 1
                    print(f"mentions {w}: {f.relative_to(home)}:{n}")
print(f"{bad} mentions of files that are gone")
sys.exit(bool(bad))
