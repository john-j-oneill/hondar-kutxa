"""Power budget: mission energy, endurance, and current limits.

Publishes:
    power.endurance          total mission time until only the reserve is left
    power.energy_usable      usable battery energy
    power.peak_current       worst peak load current at minimum loaded voltage
    power.current_margin     smallest (limit - peak current) over all limits
"""

from __future__ import annotations

from ..model import ModelError, Program
from . import CheckResult


def check(P: Program) -> CheckResult:
    r = CheckResult("power_budget")
    pb = P.interfaces["power_budget"]
    where = pb["_path"]
    try:
        bat = pb["battery"]
        e_nom = P.quantity(bat["energy_nominal"], "energy", "battery.energy_nominal")
        usable = P.quantity(bat["usable_fraction"], "dimensionless")
        v_min = P.quantity(bat["voltage_min_loaded"], "voltage")
        reserve = P.quantity(pb["reserve_fraction"], "dimensionless")
        p_cont = sum(P.quantity(c["power"], "power", f"continuous {c['id']}")
                     for c in pb.get("continuous_loads", []))
        segs = []
        for s in pb["segments"]:
            p = P.quantity(s["power"], "power", f"segment {s['id']}") + p_cont
            t = None if s["duration"] == "fill" else \
                P.quantity(s["duration"], "time", f"segment {s['id']}")
            segs.append((s["id"], p, t))
        peaks = [(pk["id"], P.quantity(pk["power"], "power", f"peak {pk['id']}") + p_cont)
                 for pk in pb.get("peak_loads", [])]
        limits = [(c["id"], P.quantity(c["current"], "current", f"limit {c['id']}"))
                  for c in pb.get("current_limits", [])]
    except (ModelError, KeyError) as e:
        r.error(f"cannot read power budget: {e}", where)
        return r

    if not (0 < usable <= 1 and 0 <= reserve < 1):
        r.error("usable_fraction must be in (0, 1] and reserve_fraction in [0, 1)", where)
        return r
    fills = [s for s in segs if s[2] is None]
    if len(fills) > 1:
        r.error("at most one segment may have duration: fill", where)
        return r

    e_usable = e_nom * usable
    e_avail = e_usable * (1 - reserve)
    e_fixed = sum(p * t for _, p, t in segs if t is not None)
    t_fixed = sum(t for _, _, t in segs if t is not None)
    endurance = t_fixed
    if e_fixed > e_avail:
        r.error(f"fixed-duration segments need {e_fixed/3600:.1f} Wh but only "
                f"{e_avail/3600:.1f} Wh is available above the reserve", where)
    elif fills:
        _, p_fill, _ = fills[0]
        endurance += (e_avail - e_fixed) / p_fill
    for sid, p, t in segs:
        t_seg = t if t is not None else endurance - t_fixed
        r.table.append({"segment": sid, "power_W": round(p, 1),
                        "duration_min": round(t_seg / 60, 1),
                        "energy_Wh": round(p * t_seg / 3600, 2)})

    r.metric("power.energy_usable", e_usable, "energy", "Wh")
    r.metric("power.endurance", endurance, "time", "min")

    worst_i = max((p / v_min for _, p in peaks), default=0.0)
    r.metric("power.peak_current", worst_i, "current", "A")
    if limits:
        margin = min(lim for _, lim in limits) - worst_i
        r.metric("power.current_margin", margin, "current", "A")
        for lid, lim in limits:
            if worst_i > lim:
                r.error(f"peak current {worst_i:.1f} A exceeds the {lid} limit "
                        f"{lim:.1f} A (derated)", where)

    # Cross-check: the sizing analysis computes the same mission independently.
    if "sizing.endurance_model" in P.params:
        model = P.si("sizing.endurance_model")
        if abs(model - endurance) > 0.01 * endurance:
            r.warn(f"power budget endurance {endurance/60:.1f} min differs from "
                   f"sizing.endurance_model {model/60:.1f} min by more than 1%", where)
        else:
            r.info("power budget agrees with sizing.endurance_model within 1%", where)
    r.info(f"usable {e_usable/3600:.1f} Wh, reserve {reserve:.0%}, endurance "
           f"{endurance/60:.1f} min, peak {worst_i:.1f} A", where)
    return r
