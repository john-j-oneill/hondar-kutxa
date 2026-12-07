"""CG envelope: every loading case must be trimmable into the envelope.

For each case the payload mass and position are set, the battery is moved
inside its tray to bring the CG as close as possible to the middle of the
envelope (REQ-PAY-002: battery position is the only trim), and the result
must lie inside [forward limit, aft limit].

Publishes:
    cg.cases_outside_envelope   count of failing cases (REQ-PAY-002)
    cg.forward_limit, cg.aft_limit, cg.min_margin (closest approach to a limit)
"""

from __future__ import annotations

from ..model import ModelError, Program
from . import CheckResult
from .mass_budget import items


def check(P: Program) -> CheckResult:
    r = CheckResult("cg_envelope")
    cg = P.interfaces["cg_envelope"]
    where = cg["_path"]
    try:
        its = items(P)
        mac = P.quantity(cg["mac"], "length", "cg_envelope.mac")
        x_le = P.quantity(cg["x_mac_le"], "length", "cg_envelope.x_mac_le")
        x_np = P.quantity(cg["x_np"], "length", "cg_envelope.x_np")
        sm_min = P.quantity(cg["static_margin"]["min"], "dimensionless")
        sm_max = P.quantity(cg["static_margin"]["max"], "dimensionless")
        pay = cg["payload"]
        x_pref = P.quantity(pay["cg_ref"], "length", "cg_envelope.payload.cg_ref")
        half = P.quantity(pay["cg_half_range"], "length", "cg_envelope.payload.cg_half_range")
        bat = cg["battery"]
        bx_min = P.quantity(bat["x_min"], "length")
        bx_max = P.quantity(bat["x_max"], "length")
    except (ModelError, KeyError) as e:
        r.error(f"cannot read CG envelope: {e}", where)
        return r

    if not 0 <= sm_min < sm_max:
        r.error(f"static margin range [{sm_min}, {sm_max}] is not valid", where)
        return r
    if bx_min >= bx_max:
        r.error("battery x_min must be forward of x_max", where)
        return r

    by_id = {i.id: i for i in its}
    try:
        payload = by_id[pay["mass_item"]]
        battery = by_id[bat["mass_item"]]
    except KeyError as e:
        r.error(f"mass item {e} named in cg_envelope is not in the mass budget", where)
        return r

    fwd = x_np - sm_max * mac
    aft = x_np - sm_min * mac
    mid = (fwd + aft) / 2
    r.metric("cg.forward_limit", fwd, "length", "mm")
    r.metric("cg.aft_limit", aft, "length", "mm")

    rest = [i for i in its if i.id not in (payload.id, battery.id)]
    m0 = sum(i.mass for i in rest)
    M0 = sum(i.mass * i.x for i in rest)
    mb = battery.mass

    def pct_mac(x: float) -> float:
        return (x - x_le) / mac * 100

    outside, min_margin = 0, float("inf")
    for case in cg["loading_cases"]:
        cid = case["id"]
        try:
            mp = P.quantity(case["payload_mass"], "mass", f"cg case {cid}")
        except ModelError as e:
            r.error(str(e), where)
            continue
        pos = case["payload_x"]
        xp = {"ref": x_pref, "fwd": x_pref - half, "aft": x_pref + half}.get(pos)
        if xp is None:
            r.error(f"case {cid}: payload_x must be fwd, ref or aft", where)
            continue
        m = m0 + mp + mb
        xb_ideal = (mid * m - M0 - mp * xp) / mb
        xb = min(max(xb_ideal, bx_min), bx_max)
        x_cg = (M0 + mp * xp + mb * xb) / m
        margin = min(x_cg - fwd, aft - x_cg)
        min_margin = min(min_margin, margin)
        inside = margin >= 0
        outside += not inside
        r.table.append({
            "case": cid, "payload_g": round(mp * 1000), "payload_x_mm": round(xp * 1000),
            "battery_x_mm": round(xb * 1000, 1), "battery_at_stop": xb != xb_ideal,
            "cg_mm": round(x_cg * 1000, 1), "cg_pct_mac": round(pct_mac(x_cg), 1),
            "inside": inside,
        })
        if not inside:
            r.warn(f"case {cid}: CG {pct_mac(x_cg):.1f}% MAC is outside "
                   f"[{pct_mac(fwd):.1f}, {pct_mac(aft):.1f}]% MAC even with the "
                   f"battery at {xb*1000:.0f} mm", where)

    r.metric("cg.cases_outside_envelope", outside, "dimensionless", "-")
    r.metric("cg.min_margin", min_margin, "length", "mm")
    r.info(f"envelope {pct_mac(fwd):.1f}-{pct_mac(aft):.1f}% MAC "
           f"({fwd*1000:.0f} to {aft*1000:.0f} mm); "
           f"{len(cg['loading_cases']) - outside}/{len(cg['loading_cases'])} cases inside",
           where)
    return r
