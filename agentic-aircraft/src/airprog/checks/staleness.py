"""Staleness: are derived values still computed from the current inputs?

Each params/derived/*.yaml file stores a snapshot of every input its
generator read. If any input has changed since, the derived values are
stale and so is everything that consumes them. This is the automatic
downstream flagging of principle 5: change a requirement or parameter and
this check names the analysis to re-run and the requirements and interface
entries that depend on it.

Snapshot keys:
    <param id>                       a master parameter (SI value or text)
    req:<REQ-ID>/<min|max>           a requirement limit (SI)
    iface:<interface>/<item>/<field> an interface item field (SI)
"""

from __future__ import annotations

import math

from ..model import ModelError, Program
from . import CheckResult
from .integrity import _walk_refs


def current_value(P: Program, key: str):
    if key.startswith("req:"):
        rid, side = key[4:].split("/")
        return P.quantity(P.requirement(rid)["limit"][side])
    if key.startswith("iface:"):
        iface, item_id, fld = key[6:].split("/")
        for item in P.interfaces[iface]["items"]:
            if item["id"] == item_id:
                return P.quantity(item[fld])
        raise ModelError(f"no item {item_id} in {iface}")
    p = P.param(key)
    return p.value if p.is_text else p.si


def _same(a, b) -> bool:
    if isinstance(a, str) or isinstance(b, str):
        return str(a) == str(b)
    return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-12)


def consumers(P: Program, outputs: set[str]) -> list[str]:
    """Requirements and interface entries that reference any of `outputs`."""
    found = []
    for req in P.requirements:
        m = req.get("metric", "") or ""
        if m.startswith("param:") and m[6:] in outputs:
            found.append(req["id"])
    for name, doc in P.interfaces.items():
        for path, pid in _walk_refs({k: v for k, v in doc.items() if k != "_path"}, name):
            if pid in outputs:
                found.append(path)
    return found


def check(P: Program) -> CheckResult:
    r = CheckResult("staleness")
    for ds in P.derived:
        changed = []
        for key, snap in ds.inputs.items():
            try:
                now = current_value(P, key)
            except (ModelError, KeyError) as e:
                changed.append(f"{key} (gone: {e})")
                continue
            if not _same(now, snap):
                changed.append(f"{key}: {snap} -> {now}")
        rel = f"params/derived/{ds.path.name}"
        if changed:
            affected = consumers(P, set(ds.outputs))
            r.error(
                f"{rel} is STALE: {len(changed)} input(s) changed since "
                f"{ds.generated_by} last ran: " + "; ".join(changed)
                + ". Re-run it. Affected downstream: " + (", ".join(affected) or "none"),
                rel)
        else:
            r.info(f"{rel} is current ({len(ds.inputs)} inputs)", rel)
        r.table.append({"derived": rel, "stale": bool(changed), "changed": changed})
    return r
