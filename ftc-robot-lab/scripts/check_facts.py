#!/usr/bin/env python3
"""Check fact files (see pipeline/facts-format.md) against the split manual.

    check_facts.py brief    teams/<TEAM>   does brief.jsonl match the team's words?
    check_facts.py quotes   games/<GAME>   is each quote really on its page?
    check_facts.py coverage games/<GAME>   was every rule used or skipped with a reason?
    check_facts.py blind    games/<GAME>   write figure questions with the answers removed
    check_facts.py compare  games/<GAME>   compare the blind answers with the facts
    check_facts.py limits   games/<GAME>   does limits.json name real facts, in inches and counts?

Exits 1 if anything fails.
"""
import csv, json, re, sys
from pathlib import Path

NEEDED = ("id", "what", "value", "unit", "says", "kind", "page", "ref", "quote")
RULE_ID = re.compile(r"\b[A-Z]{1,3}\d{2,3}\b")


def read(path):
    rows = []
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                sys.exit(f"{path}:{n}: not valid JSON: {e}")
    return rows


def facts(game):
    files = sorted((game / "facts").glob("*.jsonl"))
    if not files:
        sys.exit(f"no fact files in {game / 'facts'}")
    return [(f.stem, row) for f in files for row in read(f)]


def flat(s):
    for a, b in (("“", '"'), ("”", '"'), ("’", "'"), ("‘", "'"), ("–", "-"), ("—", "-")):
        s = s.replace(a, b)
    return re.sub(r"\s+", "", s).lower()


def known_rules(game):
    with open(game / "manual" / "rules.csv") as f:
        return {r["rule"]: int(r["page"]) for r in csv.DictReader(f)}


def quotes(game):
    text = {}
    for kind in ("text", "raw"):
        for f in (game / "manual" / kind).glob("p*.txt"):
            text.setdefault(int(f.stem[1:]), []).append(flat(f.read_text()))
    rules, bad, seen, checked = known_rules(game), [], set(), 0
    for name, r in facts(game):
        if "skip" in r:
            continue
        where = f"{name}/{r.get('id')}"
        if missing := [k for k in NEEDED if k not in r]:
            bad.append(f"{where}: missing {', '.join(missing)}")
            continue
        if r["id"] in seen:
            bad.append(f"{where}: id used twice")
        seen.add(r["id"])
        for rule in RULE_ID.findall(str(r["ref"])):
            if rule not in rules:
                bad.append(f"{where}: {rule} isn't a rule in the manual")
        if r["page"] not in text:
            bad.append(f"{where}: no page {r['page']}")
        elif r["kind"] == "text":
            checked += 1
            q = flat(r["quote"])
            if len(q) < 8:
                bad.append(f"{where}: quote too short to check")
            elif not any(q in t for t in text[r["page"]]):
                real = [p for p in sorted(text) if any(q in t for t in text[p])]
                bad.append(f"{where}: quote not on page {r['page']}"
                           + (f", found on {real[:5]}" if real else " or any page"))
        elif r["kind"] != "figure":
            bad.append(f"{where}: kind must be text or figure")
    return f"{checked} quotes checked", bad


def coverage(game):
    plan = json.loads((game / "manual" / "reading_plan.json").read_text())
    rows, rules, bad, total = facts(game), known_rules(game), [], 0
    for topic in ("scoring", "match", "robot"):
        span = {p for a, b in plan[topic] for p in range(a, b + 1)}
        mine = [r for name, r in rows if name == topic]
        done = {r["skip"] for r in mine if "skip" in r and r.get("why")}
        done |= {x for r in mine if "skip" not in r for x in RULE_ID.findall(str(r.get("ref", "")))}
        for rule, page in rules.items():
            if page in span:
                total += 1
                if rule not in done:
                    bad.append(f"{topic}: {rule} (page {page}) not used or skipped")
    return f"{total} rules checked", bad


def brief(team):
    words, rows, bad = flat((team / "brief.md").read_text()), read(team / "brief.jsonl"), []
    left = [True] * len(words)      # letters no quote has covered yet
    for r in rows:
        i, q = r.get("id"), flat(r.get("quote", ""))
        if r.get("kind") not in ("goal", "must", "prefer", "have", "context", "unclear"):
            bad.append(f"{i}: unknown kind")
        if r.get("kind") == "have" and type(r.get("value")) is not int:
            bad.append(f"{i}: have needs a whole number as its value")
        if not r.get("what") or not r.get("says"):
            bad.append(f"{i}: needs what and says")
        if "op" in r and (r["op"] not in ("max", "min", "equals") or "value" not in r):
            bad.append(f"{i}: op must be max, min or equals, with a value")
        at = words.find(q) if q else -1
        if at < 0:
            bad.append(f"{i}: quote isn't in the brief")
        while q and at >= 0:
            left[at:at + len(q)] = [False] * len(q)
            at = words.find(q, at + 1)
    if len({r.get("id") for r in rows}) != len(rows):
        bad.append("an id is missing or used twice")
    missed = re.findall(r"\w{5,}", "".join(c if keep else " " for c, keep in zip(words, left)))
    bad += [f"nothing quotes this part of the brief: {m}" for m in missed]
    return f"{len(rows)} brief lines checked", bad


def figure_facts(game):
    return {r["id"]: r for _, r in facts(game) if r.get("kind") == "figure"}


def blind(game):
    d = game / "checks"
    d.mkdir(exist_ok=True)
    rows = figure_facts(game)
    bad = [f"{i}: 'what' gives away the value" for i, r in rows.items()
           if re.search(rf"(?<![\d.]){re.escape(str(r['value']))}(?![\d.])", r["what"])]
    (d / "figure_questions.jsonl").write_text("".join(
        json.dumps({k: r[k] for k in ("id", "what", "unit", "page", "ref")}) + "\n"
        for r in rows.values()))
    return f"{len(rows)} questions written", bad


def same(a, b):
    try:
        return abs(float(a) - float(b)) < 1e-6
    except (TypeError, ValueError):
        return flat(str(a)) == flat(str(b))


def compare(game):
    rows = figure_facts(game)
    got = {r["id"]: r.get("value") for r in read(game / "checks" / "figure_answers.jsonl")}
    bad = []
    for i, r in rows.items():
        if i not in got:
            bad.append(f"{i}: not answered")
        elif not same(r["value"], got[i]):
            bad.append(f"{i}: page {r['page']}, {r['what']}: first {r['value']}, second {got[i]}")
    return f"{len(rows)} figure facts compared", bad


def limits(game):
    known = {r["id"]: r for _, r in facts(game) if "id" in r}
    lim = json.loads((game / "limits.json").read_text())
    bad = [f"no {k}: three facts, or plain numbers if the game sets no limit" for k in ("start_in", "max_in") if len(lim.get(k, [])) != 3]
    bad += [f"unknown limit {k}" for k in set(lim) - {"start_in", "max_in", "motors", "servos", "holds"}]
    for k, v in lim.items():
        for i in v if isinstance(v, list) else [v]:
            r = known.get(i, {"value": i, "unit": "in", "what": "no limit"})
            print(f"{k}: {r['value']} {r['unit']} ({r['what']})")
            if not isinstance(r["value"], (int, float)):
                bad.append(f"{k}: {i} is not a fact with a number")
            elif k.endswith("_in") and r["unit"] != "in":
                bad.append(f"{k}: {i} is in {r['unit'] or 'no unit'}, not in")
    return f"{len(lim)} limits", bad


if __name__ == "__main__":
    jobs = dict(limits=limits, brief=brief, quotes=quotes, coverage=coverage, blind=blind, compare=compare)
    if len(sys.argv) != 3 or sys.argv[1] not in jobs:
        sys.exit(__doc__)
    note, bad = jobs[sys.argv[1]](Path(sys.argv[2]))
    print(*bad, sep="\n", end="\n" if bad else "")
    print(f"{note}, {len(bad)} problems")
    sys.exit(bool(bad))
