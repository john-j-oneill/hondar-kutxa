#!/usr/bin/env python3
"""Check action_values.json with the pipeline's own match_model code.

1. Parameter rules: same conditions as scripts/match_model.py main().
2. Every action's seconds/points expressions (and its plan_template step, if
   any) evaluate under mm.calc in all three cases. Template let chains are
   evaluated first, so dependent actions (cell_residue, cell_free_given_up)
   resolve names like remaining and tips_k the way a plan would.
3. No dead weight: a synthetic model whose plan is one step per action, using
   each action's own expressions, must leave no parameter unused under
   mm.unused(). The union of all actions is NOT a time-feasible plan (the
   driver period alone would overflow at pessimistic times); time feasibility
   belongs to the family harnesses run through scripts/match_model.py.

Usage: python3 teams/rookie-qwen4-haiku/biobuzz/scratch/check_action_values.py
"""
import json, sys
sys.path.insert(0, "scripts")
import match_model as mm

path = "teams/rookie-qwen4-haiku/biobuzz/action_values.json"
model = json.load(open(path))
P, A = model["parameters"], model["actions"]
problems = []

# 1. parameter rules (same conditions as match_model.main)
for k, v in P.items():
    if v.get("status") not in ("measured", "sourced", "assumed"):
        problems.append(f"{k}: bad status {v.get('status')!r}")
    elif not v.get("why" if v["status"] == "assumed" else "source"):
        problems.append(f"{k}: missing {'why' if v['status'] == 'assumed' else 'source'}")
    if "value" not in v and not {"low", "mid", "high"} <= v.keys():
        problems.append(f"{k}: needs value, or low, mid and high")


def safe_calc(expr, names):
    try:
        return mm.calc(expr, names)
    except SystemExit as e:
        problems.append(f"can't evaluate {expr!r}: {e}")
        return None


# 2. expressions evaluate in every case; template lets first
for c in ("low", "mid", "high"):
    names = {k: v["value"] if "value" in v else v[c] for k, v in P.items()}
    for name, a in A.items():
        tpl = a.get("plan_template")
        if tpl:
            for lk, le in tpl["let"].items():
                val = safe_calc(le, names)
                if val is not None:
                    names[lk] = val
            safe_calc(tpl["seconds"], names)
            safe_calc(tpl["points"], names)
        safe_calc(a["seconds"], names)
        safe_calc(a["points"], names)

# 3. no dead weight: synthetic one-step-per-action plan under mm.unused()
steps = []
for name, a in A.items():
    step = {"period": a["period"], "action": name,
            "seconds": a["seconds"], "points": a["points"]}
    if a.get("plan_template"):
        step["let"] = a["plan_template"]["let"]
    steps.append(step)
idle = mm.unused({"periods": model["periods"], "parameters": P, "plan": steps})
if idle:
    problems.append("NOT USED in synthetic union plan: " + ", ".join(idle))

print(f"parameters: {len(P)}, actions: {len(A)}, cases evaluated: low/mid/high")
if problems:
    print("PROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("PASS: parameter rules ok; every expression evaluates in all three cases; no unused parameter")
