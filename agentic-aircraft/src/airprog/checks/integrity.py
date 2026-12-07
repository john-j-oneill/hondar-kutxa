"""Integrity: ids, references, units and traceability across all files.

Unit *parsing* already happens in airprog.model.load (an unknown unit fails
loading). This check covers what loading cannot: references inside
interfaces and requirements, status rules and requirement/parameter
agreement.
"""

from __future__ import annotations

import re
from typing import Any

from ..model import ModelError, Program
from ..units import UnitError, dimension_of, parse
from . import CheckResult

REQ_ID = re.compile(r"^REQ-[A-Z]+-\d{3}$")
REQ_STATUSES = {"baseline", "tbr", "tbd", "proposed"}
UNCERTAIN_STATUSES = {"assumed", "estimated", "vendor"}


def _walk_refs(node: Any, path: str):
    """Yield (path, param id) for every {ref: ...} in a YAML tree."""
    if isinstance(node, dict):
        if "ref" in node and len(node) == 1:
            yield path, node["ref"]
        for k, v in node.items():
            yield from _walk_refs(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            name = v.get("id", i) if isinstance(v, dict) else i
            yield from _walk_refs(v, f"{path}[{name}]")


def check(P: Program) -> CheckResult:
    r = CheckResult("integrity")

    # -- requirements -----------------------------------------------------
    seen: set[str] = set()
    for req in P.requirements:
        rid = req.get("id", "?")
        if not REQ_ID.match(rid):
            r.error(f"bad requirement id {rid!r}", "requirements.yaml")
        if rid in seen:
            r.error(f"duplicate requirement id {rid}", "requirements.yaml")
        seen.add(rid)
        status = req.get("status")
        if status not in REQ_STATUSES:
            r.error(f"{rid}: status {status!r} not in {sorted(REQ_STATUSES)}", rid)
        if status == "tbr" and not str(req.get("tbr", "")).startswith("DEC-"):
            r.error(f"{rid}: status tbr needs `tbr: DEC-nnn` naming the open decision", rid)
        if "parent" in req and req["parent"] not in {x["id"] for x in P.requirements}:
            r.error(f"{rid}: parent {req['parent']} does not exist", rid)
        for side, node in req.get("limit", {}).items():
            if side not in ("min", "max"):
                r.error(f"{rid}: limit key {side!r} must be min or max", rid)
                continue
            try:
                parse(node)
            except UnitError as e:
                r.error(f"{rid}: limit {side}: {e}", rid)
        metric = req.get("metric")
        if metric and metric.startswith("param:"):
            pid = metric[len("param:"):]
            if pid not in P.params:
                r.error(f"{rid}: metric refers to unknown parameter {pid}", rid)
            elif "limit" in req:
                lim_dim = dimension_of(parse(next(iter(req["limit"].values())))[1])
                if P.params[pid].dimension != lim_dim:
                    r.error(f"{rid}: limit is a {lim_dim} but {pid} is a "
                            f"{P.params[pid].dimension}", rid)

    # -- parameters -------------------------------------------------------
    for pid, p in sorted(P.params.items()):
        if p.status in UNCERTAIN_STATUSES and not p.is_text and p.low_si is None:
            r.warn(f"{pid} is {p.status} but has no uncertainty range", p.origin)
        if p.status == "requirement":
            m = re.search(r"REQ-[A-Z]+-\d{3}", p.source)
            if not m:
                r.error(f"{pid}: status requirement but source names no REQ id", p.origin)
                continue
            try:
                req = P.requirement(m.group(0))
            except ModelError:
                r.error(f"{pid}: source {m.group(0)} does not exist", p.origin)
                continue
            limits = [P.quantity(v) for v in req.get("limit", {}).values()]
            if limits and not any(abs(p.si - lim) <= 1e-9 * max(1.0, abs(lim))
                                  for lim in limits):
                r.error(f"{pid} = {p.value} {p.unit} disagrees with {req['id']} limit "
                        f"{req['limit']}: update the parameter (and re-run analyses)",
                        p.origin)

    # -- interfaces: every ref must resolve -------------------------------
    for name, doc in P.interfaces.items():
        for path, pid in _walk_refs({k: v for k, v in doc.items() if k != "_path"}, name):
            if pid not in P.params:
                r.error(f"{path}: unknown parameter {pid!r}", doc["_path"])
        for rid in doc.get("requirement_refs", []):
            if rid not in seen:
                r.error(f"{name}: requirement_refs names unknown {rid}", doc["_path"])
        if "owner" not in doc:
            r.error(f"{name}: interface has no owner", doc["_path"])

    n_vendor = sum(1 for p in P.params.values() if p.status == "vendor")
    r.info(f"{len(P.requirements)} requirements, {len(P.params)} parameters "
           f"({n_vendor} untrusted vendor values), {len(P.interfaces)} interfaces")
    return r
