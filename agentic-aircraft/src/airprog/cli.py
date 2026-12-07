"""Command line: `python -m airprog check` runs every Tier 0 check.

Exit codes: 0 all good (warnings allowed), 1 at least one error,
2 the repo data could not even be loaded.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import PROGRAM_ROOT
from .checks import CheckResult, cg_envelope, compliance, integrity, mass_budget, \
    power_budget, staleness
from .model import ModelError, load
from .units import UnitError

TIER0 = [integrity, staleness, mass_budget, cg_envelope, power_budget]
ICON = {"error": "ERROR", "warning": "warn ", "info": "info "}


def run_tier0(root: Path) -> list[CheckResult]:
    P = load(root)
    results = [mod.check(P) for mod in TIER0]
    metrics = {k: v for res in results for k, v in res.metrics.items()}
    results.append(compliance.check(P, metrics))
    return results


def to_markdown(results: list[CheckResult]) -> str:
    out = ["# Tier 0 check report", ""]
    n_err = sum(f.level == "error" for r in results for f in r.findings)
    out.append(f"**{'FAIL' if n_err else 'PASS'}**: {n_err} error(s)\n")
    for r in results:
        out.append(f"## {r.name}\n")
        for f in r.findings:
            out.append(f"- **{f.level}** {f.message}")
        if r.metrics:
            out.append("\n| metric | value |\n|---|---|")
            out += [f"| {k} | {m.display} |" for k, m in r.metrics.items()]
        if r.table:
            cols = list(r.table[0])
            out.append("\n| " + " | ".join(cols) + " |")
            out.append("|" + "---|" * len(cols))
            out += ["| " + " | ".join(str(row[c]) for c in cols) + " |" for row in r.table]
        out.append("")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="airprog")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="run all Tier 0 checks")
    c.add_argument("--root", type=Path, default=PROGRAM_ROOT)
    c.add_argument("--json", type=Path, help="write a machine-readable report")
    c.add_argument("--markdown", type=Path, help="write a markdown report")
    c.add_argument("-q", "--quiet", action="store_true", help="hide info lines")
    args = ap.parse_args(argv)

    try:
        results = run_tier0(args.root)
    except (ModelError, UnitError, KeyError, FileNotFoundError) as e:
        print(f"ERROR could not load program data: {e}", file=sys.stderr)
        return 2

    n_err = 0
    for r in results:
        print(f"[{'ok' if r.ok else 'FAIL'}] {r.name}")
        for f in r.findings:
            n_err += f.level == "error"
            if args.quiet and f.level == "info":
                continue
            print(f"    {ICON[f.level]} {f.message}")
    comp = results[-1]
    print("\nRequirement      Verdict     Value")
    for row in comp.table:
        print(f"  {row['id']:<14} {row['verdict']:<11} {row['value']}"
              f"{'  [' + row['status'] + ']' if row['status'] != 'baseline' else ''}")

    if args.json:
        args.json.write_text(json.dumps([{
            "name": r.name, "ok": r.ok,
            "findings": [f.__dict__ for f in r.findings],
            "metrics": {k: {"si": m.si, "dimension": m.dimension, "display": m.display}
                        for k, m in r.metrics.items()},
            "table": r.table} for r in results], indent=1, default=str) + "\n")
    if args.markdown:
        args.markdown.write_text(to_markdown(results))
    print(f"\n{'FAIL' if n_err else 'PASS'}: {n_err} error(s)")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
