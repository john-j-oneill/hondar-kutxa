#!/usr/bin/env python3
"""Check a job's fact file against its requirements list (see pipeline/requirements-job.md). Knows nothing about any product.

    python3 scripts/check_requirements.py games/<JOB>

requirements.md holds the list as tables: | ID | Must or Should | text |. Every ID needs exactly one line in facts/requirements.jsonl,
with the same level and a quote that is really in that row. Exits 1 on a problem.
"""
import json, re, sys
from pathlib import Path

LEVELS, SCOPES, CHECKS = ("must", "should"), ("now", "later", "process"), ("script", "review", "test")


def flat(s):
    return re.sub(r"[\s*`]+", " ", s).strip().lower()


def main(job):
    text = (job / "requirements.md").read_text()
    want = {m[1]: (m[2].lower(), flat(m[3])) for m in re.finditer(r"^\| ([A-Z]+\d+) \| (Must|Should) \| (.*) \|$", text, re.M)}
    if not want:
        sys.exit("requirements.md has no | ID | Must | text | rows")
    rows = [json.loads(l) for l in (job / "facts/requirements.jsonl").read_text().splitlines() if l.strip()]
    ids, bad = [r.get("id") for r in rows], []
    bad += [f"{i}: missing" for i in want if i not in ids]
    bad += [f"{i}: listed {ids.count(i)} times" for i in dict.fromkeys(ids) if ids.count(i) > 1]
    for r in rows:
        i = r.get("id")
        if i not in want:
            bad.append(f"{i}: not in requirements.md")
            continue
        level, body = want[i]
        for k, allowed in (("level", LEVELS), ("scope", SCOPES), ("check", CHECKS)):
            if r.get(k) not in allowed:
                bad.append(f"{i}: {k} is {r.get(k)!r}, not one of {', '.join(allowed)}")
        if r.get("level") != level:
            bad.append(f"{i}: the list says {level}")
        if not r.get("says"):
            bad.append(f"{i}: says is empty")
        for n in r.get("numbers", []):
            if not {"what", "op", "value", "unit", "quote"} <= n.keys():
                bad.append(f"{i}: a number needs what, op, value, unit and quote")
            elif flat(n["quote"]) not in body:
                bad.append(f"{i}: quote not in that row: {n['quote']}")
            elif n["op"] not in ("max", "min", "equals", "about", "one of"):
                bad.append(f"{i}: op {n['op']!r}")
    count = lambda k, v: sum(r.get(k) == v for r in rows)
    print(f"{len(rows)} of {len(want)} requirements; " + ", ".join(f"{count('scope', s)} {s}" for s in SCOPES) + "; checked by " + ", ".join(f"{count('check', c)} {c}" for c in CHECKS))
    print("\n".join(bad) or "0 problems")
    return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1])))
