#!/usr/bin/env python3
"""Work out points from a match model. Knows nothing about any particular game.

    python3 scripts/match_model.py games/<GAME>/match_model.json

{
 "periods": {"auto": 30, "driver": 120},
 "parameters": {
   "cycle_s": {"low": 15, "mid": 10, "high": 7, "status": "assumed", "why": "..."},
   "goal_pts": {"value": 3, "status": "sourced", "source": "score-04"}},
 "plan": [
   {"period": "driver", "action": "cycles", "seconds": "6*cycle_s",
    "points": "6*goal_pts"}],
 "pieces": [
   {"name": "ball", "used": "6", "from": [
     {"what": "pre-loaded", "count": "1", "status": "sourced", "source": "score-10"},
     {"what": "staged on our side", "count": "5", "status": "sourced", "source": "score-06"}]}]
}

Points may include success chances, so a total is the average over many matches
played that way, not a score one match could have.

"low" is the pessimistic case, even if the number is bigger. "seconds" and
"points" may use parameter names, + - * / // %, min, max, floor and ceil.
A step may give "let": {"name": "expression"} to name a result for later steps.
"pieces" says where every game piece the plan uses comes from: "used" is how many it picks up, holds at the start
or sends, each time counted, and "from" lists where they are. A piece used again after scoring or a miss is its own
line, "assumed". "used" and "count" may use names from the plan. A plan that needs no pieces has "pieces": [].
Prints each case, then how far each uncertain parameter moves the middle case.
Exits 1 if a case runs over time, a parameter never reaches the seconds or points,
or the plan uses more pieces than it says where to find.
"""
import ast, json, math, operator as op, sys

OPS = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv,
       ast.FloorDiv: op.floordiv, ast.Mod: op.mod, ast.USub: op.neg}
FUNCS = dict(min=min, max=max, floor=math.floor, ceil=math.ceil)


def calc(expr, names):
    def go(n):
        if isinstance(n, ast.Constant) and type(n.value) in (int, float):
            return n.value
        if isinstance(n, ast.Name):
            if n.id not in names:
                raise ValueError(f"unknown name {n.id!r}")
            return names[n.id]
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](go(n.left), go(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS:
            return OPS[type(n.op)](go(n.operand))
        if isinstance(n, ast.Call) and getattr(n.func, "id", None) in FUNCS and not n.keywords:
            return FUNCS[n.func.id](*map(go, n.args))
        raise ValueError("not allowed")
    try:
        return go(ast.parse(str(expr), mode="eval").body)
    except (ValueError, SyntaxError, ZeroDivisionError) as e:
        sys.exit(f"can't work out {expr!r}: {e}")


def run(model, values):
    names, rows = dict(values), []
    used = dict.fromkeys(model["periods"], 0)
    for step in model["plan"]:
        for k, e in step.get("let", {}).items():
            names[k] = calc(e, names)
        s, p = calc(step["seconds"], names), calc(step["points"], names)
        if s < 0:
            sys.exit(f"{step['action']}: negative time")
        used[step["period"]] += s
        rows.append((step["period"], step["action"], s, p))
    return rows, used, sum(r[3] for r in rows), names


def unused(model):
    """Parameters that reach no step's seconds or points, even through a let."""
    names = lambda e: {n.id for n in ast.walk(ast.parse(str(e), mode="eval")) if isinstance(n, ast.Name)}
    lets, live = {}, set()
    for step in model["plan"]:
        live |= names(step["seconds"]) | names(step["points"])
        for k, e in step.get("let", {}).items():
            lets.setdefault(k, set()).update(names(e))
    for x in model.get("pieces", []):
        for e in (x["used"], *(f["count"] for f in x["from"])):
            live |= names(e)
    todo = list(live)
    while todo:
        new = lets.get(todo.pop(), set()) - live
        live |= new
        todo += new
    return [k for k in model["parameters"] if k not in live]


def main(path):
    with open(path) as f:
        model = json.load(f)
    P = model["parameters"]
    for k, v in P.items():
        if v.get("status") not in ("measured", "sourced", "assumed"):
            sys.exit(f"{k}: status must be measured, sourced or assumed")
        if not v.get("why" if v["status"] == "assumed" else "source"):
            sys.exit(f"{k}: say why it's assumed, or give its source")
        if "value" not in v and not {"low", "mid", "high"} <= v.keys():
            sys.exit(f"{k}: needs value, or low, mid and high")
    if "pieces" not in model:
        sys.exit('no "pieces" list: say where every game piece the plan uses comes from')
    for x in model["pieces"]:
        for f in x["from"]:
            if f.get("status") not in ("measured", "sourced", "assumed") or not f.get("why" if f["status"] == "assumed" else "source"):
                sys.exit(f"{x['name']}, {f['what']}: needs a status, and a source or why")
    case = lambda c: {k: v["value"] if "value" in v else v[c] for k, v in P.items()}
    over = short = False
    for c in ("low", "mid", "high"):
        rows, used, total, names = run(model, case(c))
        print(f"\n## {c}: {total:.1f} points on average\n")
        print("| Period | Action | Seconds | Points | Points/s |\n|---|---|---|---|---|")
        for per, act, s, p in rows:
            print(f"| {per} | {act} | {s:.1f} | {p:.1f} | {f'{p / s:.2f}' if s else '-'} |")
        for per, s in used.items():
            late = s > model["periods"][per] + 1e-9
            over |= late
            print(f"\n{per}: {s:.1f} of {model['periods'][per]} s used" + (" **OVER TIME**" if late else ""))
        for x in model["pieces"]:
            n = calc(x["used"], names)
            have = [(calc(f["count"], names), f) for f in x["from"]]
            sure, all_ = sum(h for h, f in have if f["status"] != "assumed"), sum(h for h, f in have)
            print(f"\n{x['name']}: uses {n:g}, from " + ", ".join(f"{h:g} {f['what']} ({f['status']})" for h, f in have)
                  + (f". **{n - all_:g} FROM NOWHERE**" if n > all_ + 1e-9 else
                     f". {n - sure:g} of them rest on assumed supply" if n > sure + 1e-9 else ""))
            short |= n > all_ + 1e-9
    mid, base = case("mid"), run(model, case("mid"))[2]
    swings = []
    for k, v in P.items():
        if "value" not in v:
            a, b = (run(model, {**mid, k: v[c]})[2] for c in ("low", "high"))
            swings.append((max(a, b, base) - min(a, b, base), k, a, b, v["status"]))
    print(f"\n## What matters most (middle case is {base:.1f})\n\nOne parameter changes at a time. Time limits aren't checked here.\n"
          "\n| Parameter | At low | At high | Swing | Status |\n|---|---|---|---|---|")
    for sw, k, a, b, st in sorted(swings, reverse=True):
        print(f"| {k} | {a:.1f} | {b:.1f} | {sw:.1f} | {st} |")
    idle = unused(model)
    if idle:
        print(f"\n**NOT USED:** {', '.join(idle)}. The plan ignores these, so the totals do too. Put each one "
              "in the plan. Remove one only if it can't change the time or points.")
    return over or short or bool(idle)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
