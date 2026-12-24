#!/usr/bin/env python3
"""Write OpenCode's version of the agents from .claude/agents/, which stays the master copy.

    python3 scripts/build_opencode.py

Writes .opencode/agents/*.md and opencode.json. Git ignores both, so run it again after
changing an agent or a model. The container runs it at every start.

Models come from environment variables, written provider/model:
    LAB_MODEL_MAIN    the session you talk to
    LAB_MODEL_SMALL   agents marked haiku
    LAB_MODEL_MEDIUM  agents marked sonnet
    LAB_MODEL_LARGE   agents marked opus
Any left unset use the model picked in OpenCode.
"""
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIZE = {"haiku": "SMALL", "sonnet": "MEDIUM", "opus": "LARGE"}
TOOL = {"Read": "read", "Grep": "grep", "Glob": "glob", "Bash": "bash", "Write": "edit", "Edit": "edit",
        "WebSearch": "websearch", "WebFetch": "webfetch"}
ASK = {"websearch", "webfetch"}
# OpenCode can't change a model for one run, so an agent that needs a second size gets a copy.
COPIES = {"fact-checker": ("fact-checker-figures", "sonnet")}


def model(size):
    return os.environ.get("LAB_MODEL_" + size, "").strip()


def write(name, head, body, size):
    unknown = [t for t in head["tools"].split(", ") if t not in TOOL]
    if unknown or size not in SIZE:
        sys.exit(f"{name}: don't know tools {unknown} or model {size!r}")
    lines = ["---", "description: " + json.dumps(head["description"]), "mode: subagent"]
    if m := model(SIZE[size]):
        lines.append("model: " + json.dumps(m))
    # The last matching rule wins, so refuse everything first.
    lines += ["permission:", '  "*": deny']
    for p in sorted({TOOL[t] for t in head["tools"].split(", ")}):
        lines.append(f"  {p}: {'ask' if p in ASK else 'allow'}")
    lines += ["  external_directory:", '    "*": deny', '    "/tmp/*": allow', "---", "", body.strip(), ""]
    (OUT / f"{name}.md").write_text("\n".join(lines))


OUT = ROOT / ".opencode/agents"
OUT.mkdir(parents=True, exist_ok=True)
for old in OUT.glob("*.md"):
    old.unlink()
for f in sorted((ROOT / ".claude/agents").glob("*.md")):
    _, top, body = f.read_text().split("---\n", 2)
    head = dict(l.split(": ", 1) for l in top.strip().splitlines())
    write(head["name"], head, body, head["model"])
    if head["name"] in COPIES:
        write(COPIES[head["name"]][0], head, body, COPIES[head["name"]][1])

config = {"$schema": "https://opencode.ai/config.json", "autoupdate": False, "share": "disabled",
          "permission": {p: "ask" for p in sorted(ASK)}}
if m := model("MAIN"):
    config["model"] = m
(ROOT / "opencode.json").write_text(json.dumps(config, indent=2) + "\n")
print(f"wrote {len(list(OUT.glob('*.md')))} agents")
for s in ("MAIN", "SMALL", "MEDIUM", "LARGE"):
    print(f"  {s.lower():7}{model(s) or 'picked in OpenCode'}")
