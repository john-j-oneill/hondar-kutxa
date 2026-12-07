"""Mass budget: totals, growth allowance, and compliance inputs.

Publishes:
    mass.auw_cbe            sum of current best estimates
    mass.growth             sum of growth allowances (by maturity)
    mass.auw_with_growth    the number REQ-MASS-001 is judged on
    mass.margin_with_growth limit - auw_with_growth (negative = over)
    mass.x_cg_nominal       CG with the battery at its nominal position
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from ..model import ModelError, Program
from . import CheckResult


@dataclass
class Item:
    id: str
    group: str
    owner: str
    mass: float
    x: float
    maturity: str
    growth: float
    trim: bool


def items(P: Program, r: CheckResult | None = None) -> list[Item]:
    """Resolve every mass-budget item. Shared with the CG check."""
    mb = P.interfaces["mass_budget"]
    table = mb["growth_allowance"]
    out, seen = [], set()
    for raw in mb["items"]:
        iid = raw.get("id", "?")
        where = f"mass_budget.{iid}"
        if iid in seen:
            raise ModelError(f"{where}: duplicate item id")
        seen.add(iid)
        for key in ("group", "owner", "mass", "x"):
            if key not in raw:
                raise ModelError(f"{where}: missing {key}")
        node = raw["mass"]
        mass = P.quantity(node, "mass", where)
        x = P.quantity(raw["x"], "length", where + ".x")
        if isinstance(node, dict) and "ref" in node:
            maturity = P.param(node["ref"]).status
            if "maturity" in raw:
                raise ModelError(f"{where}: maturity comes from the referenced parameter; "
                                 "remove the item's maturity field")
        else:
            maturity = raw.get("maturity")
        if maturity not in table:
            raise ModelError(f"{where}: maturity {maturity!r} has no growth allowance")
        if mass < 0:
            raise ModelError(f"{where}: negative mass")
        out.append(Item(iid, raw["group"], raw["owner"], mass, x, maturity,
                        mass * table[maturity], bool(raw.get("trim", False))))
    return out


def check(P: Program) -> CheckResult:
    r = CheckResult("mass_budget")
    mb = P.interfaces["mass_budget"]
    try:
        its = items(P, r)
    except ModelError as e:
        r.error(str(e), mb["_path"])
        return r

    req = P.requirement(mb["limit_requirement"])
    limit = P.quantity(req["limit"]["max"], "mass", req["id"])
    cbe = sum(i.mass for i in its)
    growth = sum(i.growth for i in its)
    total = cbe + growth
    x_cg = sum(i.mass * i.x for i in its) / cbe

    r.metric("mass.auw_cbe", cbe, "mass", "g")
    r.metric("mass.growth", growth, "mass", "g")
    r.metric("mass.auw_with_growth", total, "mass", "g")
    r.metric("mass.margin_with_growth", limit - total, "mass", "g")
    r.metric("mass.margin_cbe", limit - cbe, "mass", "g")
    r.metric("mass.x_cg_nominal", x_cg, "length", "mm")

    groups: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])
    for i in its:
        groups[i.group][0] += i.mass
        groups[i.group][1] += i.growth
    for g, (m, gr) in sorted(groups.items(), key=lambda kv: -kv[1][0]):
        r.table.append({"group": g, "cbe_g": round(m * 1000, 1),
                        "growth_g": round(gr * 1000, 1),
                        "share": round(m / cbe, 3)})

    untrusted = sum(i.mass for i in its if i.maturity == "vendor")
    r.info(f"AUW {cbe*1000:.0f} g CBE + {growth*1000:.0f} g growth = {total*1000:.0f} g "
           f"vs {limit*1000:.0f} g limit; {untrusted*1000:.0f} g rests on untrusted vendor "
           "numbers", mb["_path"])
    if limit - cbe < 0:
        r.warn(f"over the mass limit even at CBE by {(cbe-limit)*1000:.0f} g", mb["_path"])
    return r
