#!/usr/bin/env python3
"""Add up the tokens a run used, from Claude Code's logs or OpenCode's database.

    python3 scripts/tokens.py LOGS TEAM OUT.json [STAGES.json]

LOGS is the run's folder under ~/.claude/projects/, or OpenCode's ~/.local/share/opencode/opencode.db, where only
sessions started in this lab's folder count. Only usage numbers and agents' short descriptions are read.
An agent belongs to a stage and team if its description starts like "S4 rookie:"; without a team it is shared.
STAGES.json covers runs that weren't named that way: a list of [pattern, stage, team or ""], first match wins.
"""
import collections, json, re, sqlite3, sys
from pathlib import Path

if len(sys.argv) < 4:
    sys.exit(__doc__)
logs, team, out = Path(sys.argv[1]).expanduser(), sys.argv[2], Path(sys.argv[3])
table = json.loads(Path(sys.argv[4]).read_text()) if len(sys.argv) > 4 else []
STAGE = {"1": "Understanding the game", "2": "Concepts", "3": "Kill round", "4": "Riskiest mechanism", "5": "Full robot", "6": "Robot code",
         "7": "Report and tidying"}


def place(text):
    if m := re.match(r"S(\d)\s*([\w-]*):", text):
        return m[1], m[2]
    return next(((s, t) for p, s, t in table if re.search(p, text)), ("?", ""))


best = {}     # a reply is logged several times while it is written: keep its last and largest count
if logs.suffix == ".db":
    here = str(Path(__file__).resolve().parent.parent)
    for i, parent, text, *n in sqlite3.connect(f"file:{logs}?mode=ro", uri=True).execute(
            "select id, parent_id, title, tokens_input + tokens_cache_write, tokens_cache_read, tokens_output + tokens_reasoning from session where directory = ?", (here,)):
        best[i] = (n, (*place(text), i, text) if parent else ("main", "", i, ""))
for f in logs.rglob("*.jsonl") if logs.is_dir() else []:
    meta = f.with_suffix("").with_suffix(".meta.json")
    text = json.loads(meta.read_text()).get("description", "") if meta.exists() else ""
    who = (*place(text), f.name, text) if "subagents" in f.parts else ("main", "", f.name, "")
    for line in f.open(errors="ignore"):
        if '"usage"' not in line:
            continue
        try:
            d = json.loads(line)
            u = d["message"]["usage"]
            n = [u.get("input_tokens", 0) + (u.get("cache_creation_input_tokens") or 0), u.get("cache_read_input_tokens") or 0, u.get("output_tokens", 0)]
        except (ValueError, KeyError, TypeError):
            continue
        k = d["message"].get("id") or d.get("uuid")
        if k not in best or n[2] >= best[k][0][2]:
            best[k] = (n, who)
if not best:
    sys.exit(f"no usage found in {logs}")

rows = collections.defaultdict(lambda: [0, 0, 0, set()])
unknown = set()
for n, (stage, t, name, text) in best.values():
    if stage == "?":
        unknown.add(text)
    if stage == "main":
        key = "main"
    elif t in ("", team):
        key = "shared" if not t else stage
    else:
        key = "other"
    for i in range(3):
        rows[key][i] += n[i]
    rows[key][3].add(name)
for t in sorted(unknown):
    print("no stage for:", t)
order = [*STAGE, "?", "shared", "main", "other"]
label = {**STAGE, "?": "Not sorted", "shared": "Shared by every team", "main": "Main session (every team)", "other": "Other teams"}
result = [{"what": label[k], "agents": None if k == "main" else len(rows[k][3]), "read": rows[k][0], "reread": rows[k][1], "written": rows[k][2],
           "total": sum(rows[k][:3]), "counted": k != "other"} for k in order if k in rows]
out.write_text(json.dumps(result, indent=1) + "\n")
for r in result:
    print(f"{r['what']:28}{r['agents'] or '':>5}{r['total'] / 1e6:9.1f}M  written {r['written'] / 1e6:.2f}M")
sys.exit(bool(unknown))
