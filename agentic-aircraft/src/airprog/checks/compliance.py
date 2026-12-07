"""Requirements compliance: compare each requirement's limit to its metric.

Verdicts:
    PASS        metric exists and is within every limit
    FAIL        metric violates a limit
    UNVERIFIED  no metric yet (never reported as PASS)
    TBD         the requirement value itself is not set

A FAIL on a `baseline` requirement is an error (fails CI). A FAIL on a
`tbr` or `proposed` requirement is a warning that names the open decision.
"""

from __future__ import annotations

from ..model import ModelError, Program
from ..units import dimension_of, from_si, parse
from . import CheckResult, Metric


def check(P: Program, metrics: dict[str, Metric]) -> CheckResult:
    r = CheckResult("compliance")
    counts: dict[str, int] = {}
    for req in P.requirements:
        rid, status = req["id"], req["status"]
        limit = req.get("limit", {})
        metric_name = req.get("metric")
        verdict, value_txt = "UNVERIFIED", ""
        if status == "tbd":
            verdict = "TBD"
        elif metric_name and limit:
            m = None
            if metric_name.startswith("param:"):
                pid = metric_name[6:]
                if pid in P.params and not P.params[pid].is_text:
                    p = P.params[pid]
                    m = Metric(p.si, p.dimension, p.unit)
            else:
                m = metrics.get(metric_name)
            if m is None:
                r.warn(f"{rid}: metric {metric_name} was not produced", rid)
            else:
                verdict = "PASS"
                for side, node in limit.items():
                    lim_val, lim_unit = parse(node)
                    if dimension_of(lim_unit) != m.dimension:
                        r.error(f"{rid}: limit is {dimension_of(lim_unit)}, metric "
                                f"{metric_name} is {m.dimension}", rid)
                        verdict = "FAIL"
                        continue
                    lim = P.quantity(node)
                    strict = bool(req.get("strict"))
                    bad = (m.si > lim or (strict and m.si >= lim)) if side == "max" \
                        else (m.si < lim or (strict and m.si <= lim))
                    if bad:
                        verdict = "FAIL"
                value_txt = f"{from_si(m.si, lim_unit):.4g} {lim_unit}"
                if verdict == "FAIL":
                    msg = f"{rid} {req.get('title', '')}: {value_txt} violates {limit}"
                    if status == "baseline":
                        r.error(msg, rid)
                    else:
                        r.warn(msg + f" (status {status}"
                               + (f", open decision {req['tbr']}" if status == "tbr" else "")
                               + ")", rid)
        counts[verdict] = counts.get(verdict, 0) + 1
        r.table.append({"id": rid, "title": req.get("title", ""), "status": status,
                        "value": value_txt, "limit": limit, "verdict": verdict})
    r.info(", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return r


__all__ = ["check", "ModelError"]
