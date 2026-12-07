#!/usr/bin/env python3
"""Phase 0 feasibility sizing against the v0 requirements.

Reads params/master.yaml and interfaces/mass_budget.yaml; writes

    params/derived/sizing.yaml          derived values for the baseline design
                                        (consumed by the Tier 0 checks)
    analysis/reports/feasibility_sizing.md   trade tables for humans
    analysis/reports/feasibility_sizing.json same numbers, machine-readable

Model (deliberately simple; every coefficient is a master parameter):
  * Airfoil: NeuralFoil polar for the chosen airfoil, fitted as a quadratic
    drag polar cd(cl) at a reference Re and scaled with Re**re_drag_exponent.
  * Wing: tapered, unswept leading edge; induced drag CL^2/(pi e AR).
  * Everything else: one drag area (aero.nonwing_drag_area).
  * Mass: areal densities for wing and tail, spar tube, fixed items from the
    mass budget. Battery mass fills what the AUW limit leaves.
  * Power: D V / (eta_prop eta_motor eta_esc) + avionics.
  * Mission: climb, then loiter at max(min-power speed, k * V_stall) until
    only the energy reserve is left.

Run:  python analysis/feasibility_sizing.py          (about a minute)
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as onp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import aerosandbox as asb  # noqa: E402
import aerosandbox.numpy as np  # noqa: E402

from airprog.model import Program, load  # noqa: E402
from airprog.units import from_si, to_si  # noqa: E402

SEED = 20261207
N_MC = 4000

# Inputs are not listed by hand: airprog.model.Program records every
# parameter, requirement and mass-budget item this script reads, and the
# snapshot goes into params/derived/sizing.yaml for the staleness check.
FIXED_ITEMS_READ: set[str] = set()

# Uncertain inputs, and which end of their range HURTS endurance/stall.
# Used for the optimistic/pessimistic corner cases and the Monte Carlo.
UNFAVOURABLE = {
    "environment.rho": "low",
    "wing.span_efficiency": "low",
    "aero.clmax_3d_factor": "low",
    "aero.profile_drag_factor": "high",
    "aero.nonwing_drag_area": "high",
    "propulsion.eta_prop": "low",
    "propulsion.eta_motor": "low",
    "propulsion.eta_esc": "low",
    "mass_model.wing_areal_density": "high",
    "mass_model.tail_areal_density": "high",
    "mass_model.fuselage_mass": "high",
    "material.cf_tube.density": "high",
    "battery.usable_fraction": "low",
    "battery.cell_capacity": "low",
    "battery.pack_overhead_mass": "high",
    "trade.lipo_specific_energy": "low",
    "trade.lipo_usable_fraction": "low",
    "trade.liion_specific_energy": "low",
    "trade.liion_usable_fraction": "low",
    "avionics.power": "high",
}


# ---------------------------------------------------------------------------
# Assumptions
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Assumptions:
    """All uncertain numbers the model uses, in SI."""

    rho: float
    g: float
    nu: float
    e: float
    clmax_factor: float
    k_profile: float
    f_nonwing: float
    re_exp: float
    np_frac: float
    k_loiter: float
    eta: float  # prop * motor * esc
    sigma_wing: float
    sigma_tail: float
    m_fuse: float
    rho_cf: float
    p_avionics: float
    e_spec: float        # pack specific energy, J/kg (trade studies only)
    usable: float        # usable fraction for the chemistry in e_spec
    m_fixed_cbe: float   # fixed mass-budget items, CBE
    m_fixed_growth: float  # growth allowance on those items

    @staticmethod
    def from_program(P: Program, chemistry: str = "liion", case: str = "nominal",
                     overrides: dict[str, float] | None = None) -> "Assumptions":
        def v(pid: str) -> float:
            if overrides and pid in overrides:
                return overrides[pid]
            p = P.param(pid)
            if case == "nominal" or pid not in UNFAVOURABLE:
                return p.si
            bad = UNFAVOURABLE[pid]
            if case == "pessimistic":
                return p.low_si if bad == "low" else p.high_si
            if case == "optimistic":
                return p.high_si if bad == "low" else p.low_si
            raise ValueError(case)

        chem = {"lipo": "trade.lipo", "liion": "trade.liion"}[chemistry]
        m_fixed, m_growth = fixed_mass(P)
        return Assumptions(
            rho=v("environment.rho"), g=v("environment.g"), nu=v("environment.nu"),
            e=v("wing.span_efficiency"), clmax_factor=v("aero.clmax_3d_factor"),
            k_profile=v("aero.profile_drag_factor"), f_nonwing=v("aero.nonwing_drag_area"),
            re_exp=v("aero.re_drag_exponent"), np_frac=v("aero.np_frac_mac"),
            k_loiter=v("aero.loiter_speed_factor"),
            eta=v("propulsion.eta_prop") * v("propulsion.eta_motor") * v("propulsion.eta_esc"),
            sigma_wing=v("mass_model.wing_areal_density"),
            sigma_tail=v("mass_model.tail_areal_density"),
            m_fuse=v("mass_model.fuselage_mass"), rho_cf=v("material.cf_tube.density"),
            p_avionics=v("avionics.power"),
            e_spec=v(chem + "_specific_energy"), usable=v(chem + "_usable_fraction"),
            m_fixed_cbe=m_fixed, m_fixed_growth=m_growth,
        )


def fixed_mass(P: Program) -> tuple[float, float]:
    """CBE and growth of mass-budget items that this model does not size.

    Skips payload, battery, fuselage (a model input) and anything that refers
    to the sizing namespace, i.e. everything this script computes itself.
    """
    mb = P.interfaces["mass_budget"]
    growth_table = mb["growth_allowance"]
    cbe = growth = 0.0
    for item in mb["items"]:
        node = item["mass"]
        if item["id"] in ("payload", "battery", "fuselage"):
            continue
        if isinstance(node, dict) and str(node.get("ref", "")).startswith("sizing."):
            continue
        m = P.quantity(node, "mass", where=f"mass_budget.{item['id']}")
        FIXED_ITEMS_READ.add(item["id"])
        maturity = P.param(node["ref"]).status if isinstance(node, dict) and "ref" in node \
            else item["maturity"]
        cbe += m
        growth += m * growth_table[maturity]
    return cbe, growth


# ---------------------------------------------------------------------------
# Airfoil polar
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Polar:
    name: str
    re_ref: float
    n_crit: float
    clmax: float
    coeffs: tuple[float, float, float]  # cd = c0 + c1 cl + c2 cl^2 at re_ref
    fit_rms: float
    cl_fit_range: tuple[float, float]

    def cd(self, cl, re, re_exp):
        c0, c1, c2 = self.coeffs
        return (c0 + c1 * cl + c2 * cl ** 2) * (re / self.re_ref) ** re_exp


def make_polar(airfoil: str, re_ref: float, n_crit: float) -> Polar:
    af = asb.Airfoil(airfoil)
    alpha = onp.linspace(-4, 18, 221)
    aero = af.get_aero_from_neuralfoil(alpha=alpha, Re=re_ref, n_crit=n_crit,
                                       model_size="large")
    cl, cd = onp.asarray(aero["CL"]), onp.asarray(aero["CD"])
    i_max = int(onp.argmax(cl))
    clmax = float(cl[i_max])
    lo, hi = 0.1, 0.85 * clmax
    m = (cl >= lo) & (cl <= hi) & (onp.arange(len(cl)) < i_max)
    c2, c1, c0 = onp.polyfit(cl[m], cd[m], 2)
    rms = float(onp.sqrt(onp.mean((onp.polyval([c2, c1, c0], cl[m]) - cd[m]) ** 2)))
    return Polar(airfoil, re_ref, n_crit, clmax, (float(c0), float(c1), float(c2)),
                 rms, (lo, hi))


# ---------------------------------------------------------------------------
# Aircraft model (works on floats, numpy arrays and asb.Opti variables)
# ---------------------------------------------------------------------------

def geometry(b, S, taper):
    c_root = 2 * S / (b * (1 + taper))
    mac = 2 / 3 * c_root * (1 + taper + taper ** 2) / (1 + taper)
    return c_root, mac, b ** 2 / S


def airframe_mass(a: Assumptions, b, S, taper, tail_arm, vh, vv, spar_lin_density):
    _, mac, _ = geometry(b, S, taper)
    s_tail = vh * S * mac / tail_arm + vv * S * b / tail_arm
    m_wing = a.sigma_wing * S
    m_tail = a.sigma_tail * s_tail
    m_spar = spar_lin_density * (b - 0.10)  # spar stops 50 mm short of each tip
    return m_wing, m_tail, m_spar, s_tail


def stall_speed(a: Assumptions, polar: Polar, W, S):
    return np.sqrt(2 * W / (a.rho * S * a.clmax_factor * polar.clmax))


def prop_power(a: Assumptions, polar: Polar, W, b, S, taper, V, climb_rate=0.0):
    """Electrical power to the propulsion system (no avionics), W."""
    _, mac, AR = geometry(b, S, taper)
    q = 0.5 * a.rho * V ** 2
    CL = W / (q * S)
    re = V * mac / a.nu
    cd_wing = a.k_profile * polar.cd(CL, re, a.re_exp) + CL ** 2 / (np.pi * a.e * AR)
    D = q * (S * cd_wing + a.f_nonwing)
    return (D * V + W * climb_rate) / a.eta, CL, D


def full_throttle_power(W, t_w, d_prop, fom, rho, eta_motor_esc):
    """Electrical power for static thrust t_w*W (momentum theory / FoM)."""
    T = t_w * W
    A = np.pi * d_prop ** 2 / 4
    return T ** 1.5 / np.sqrt(2 * rho * A) / fom / eta_motor_esc


@dataclass(frozen=True)
class Mission:
    t_climb: float
    climb_rate: float
    reserve: float


def endurance(a: Assumptions, polar: Polar, mission: Mission, W, b, S, taper,
              e_usable, V_loiter):
    p_loiter, _, _ = prop_power(a, polar, W, b, S, taper, V_loiter)
    p_climb, _, _ = prop_power(a, polar, W, b, S, taper, V_loiter, mission.climb_rate)
    e_flight = e_usable * (1 - mission.reserve)
    e_climb = (p_climb + a.p_avionics) * mission.t_climb
    t = mission.t_climb + (e_flight - e_climb) / (p_loiter + a.p_avionics)
    return t, p_loiter, p_climb


def best_loiter_speed(a, polar, W, b, S, taper):
    """Numeric: min-power speed, but never below k_loiter * V_stall."""
    vs = stall_speed(a, polar, W, S)
    V = onp.linspace(1.0, 2.5, 301)[:, None] * onp.atleast_1d(vs)[None, :]
    P, _, _ = prop_power(a, polar, W, b, S, taper, V)
    V_mp = V[onp.argmin(P, axis=0), onp.arange(V.shape[1])]
    out = onp.maximum(V_mp, a.k_loiter * onp.atleast_1d(vs))
    return out if onp.ndim(vs) else float(out[0])


# ---------------------------------------------------------------------------
# Trade studies (asb.Opti)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Fixed:
    """Design choices held fixed during the trade studies."""

    taper: float
    tail_arm: float
    vh: float
    vv: float
    spar_lin_density: float
    payload: float
    b_max: float
    auw_max: float
    v_stall_max: float


_DEFAULT = object()


def optimise(a: Assumptions, polar: Polar, mission: Mission, fx: Fixed, *,
             objective="max_endurance", auw_max=None, b_max=None, v_stall_max=_DEFAULT,
             v_loiter=None, endurance_min=None, payload=None, growth=False):
    """Size S (and battery) for max endurance, or min AUW for an endurance.

    Battery mass is what the AUW limit leaves (max_endurance), or what the
    endurance needs (min_auw). Returns a dict of results in SI.
    """
    auw_max = fx.auw_max if auw_max is None else auw_max
    b_max = fx.b_max if b_max is None else b_max
    v_stall_max = fx.v_stall_max if v_stall_max is _DEFAULT else v_stall_max  # None = no limit
    payload = fx.payload if payload is None else payload

    opti = asb.Opti()
    b = opti.variable(init_guess=b_max, upper_bound=b_max, lower_bound=0.6)
    S = opti.variable(init_guess=0.28, lower_bound=0.08, upper_bound=0.8)
    m_batt = opti.variable(init_guess=0.25, lower_bound=0.02, upper_bound=2.0)
    V = opti.variable(init_guess=11.0, lower_bound=5.0, upper_bound=30.0) \
        if v_loiter is None else v_loiter

    m_wing, m_tail, m_spar, _ = airframe_mass(a, b, S, fx.taper, fx.tail_arm, fx.vh, fx.vv,
                                              fx.spar_lin_density)
    m_air = m_wing + m_tail + m_spar + a.m_fuse
    m_other = a.m_fixed_cbe + payload
    if growth:  # same growth fractions as the mass budget (derived/estimated: 15%)
        m_air = m_air * 1.15
        m_other = m_other + a.m_fixed_growth
    auw = m_air + m_other + m_batt
    W = auw * a.g
    vs = stall_speed(a, polar, W, S)
    t, p_loiter, _ = endurance(a, polar, mission, W, b, S, fx.taper,
                               m_batt * a.e_spec * a.usable, V)

    if v_stall_max is not None:
        opti.subject_to(vs <= v_stall_max)
    if v_loiter is None:
        opti.subject_to(V >= a.k_loiter * vs)
    else:
        opti.subject_to(v_loiter >= a.k_loiter * vs)
    if objective == "max_endurance":
        opti.subject_to(auw <= auw_max)
        opti.minimize(-t / 60)
    elif objective == "min_auw":
        opti.subject_to(t >= endurance_min)
        opti.minimize(auw)
    else:
        raise ValueError(objective)
    try:
        sol = opti.solve(verbose=False)
    except RuntimeError:
        return {"feasible": False}
    _, mac, AR = geometry(sol(b), sol(S), fx.taper)
    return {
        "feasible": True, "b": sol(b), "S": sol(S), "AR": AR, "mac": mac,
        "m_batt": sol(m_batt), "auw": sol(auw), "v_stall": sol(vs),
        "v_loiter": sol(V) if v_loiter is None else v_loiter,
        "p_loiter": sol(p_loiter), "endurance": sol(t),
        "wing_loading": sol(auw) / sol(S),
        "m_airframe": sol(m_air),
    }


# ---------------------------------------------------------------------------
# Baseline point design (from master params) + Monte Carlo
# ---------------------------------------------------------------------------

def baseline(P: Program, polar_for, mission: Mission, samples=None, auw_max=None):
    """Evaluate the master-parameter design. `samples` maps param ids to arrays."""
    s = samples or {}

    def v(pid):
        return s.get(pid, P.si(pid))

    b, c_root, taper = v("wing.span"), v("wing.root_chord"), v("wing.taper_ratio")
    S = b * c_root * (1 + taper) / 2
    _, mac, AR = geometry(b, S, taper)
    a = Assumptions.from_program(P, "liion", "nominal",
                                 overrides={k: s[k] for k in s})
    od, idd = v("spar.outer_diameter"), v("spar.inner_diameter")
    spar_lin = a.rho_cf * onp.pi / 4 * (od ** 2 - idd ** 2)
    spar_len = v("spar.length")
    m_wing, m_tail, _, s_tail = airframe_mass(a, b, S, taper, v("tail.arm"),
                                              v("tail.h_volume_coeff"),
                                              v("tail.v_volume_coeff"), spar_lin)
    m_spar = spar_lin * spar_len

    # battery pack from cells
    ns, npar = v("battery.cells_series"), v("battery.cells_parallel")
    cap = v("battery.cell_capacity")  # coulombs
    e_nom = ns * npar * v("battery.cell_voltage_nominal") * cap  # J
    m_batt = ns * npar * v("battery.cell_mass") + v("battery.pack_overhead_mass")
    i_batt = npar * v("battery.cell_max_continuous_current") * v("battery.current_derate")
    v_min = ns * v("battery.cell_voltage_min_loaded")

    auw = a.m_fixed_cbe + v("payload.mass") + a.m_fuse + m_wing + m_tail + m_spar + m_batt
    W = auw * a.g
    polar = polar_for(P.si("aero.n_crit"))
    # REQ-PERF-002 is "at maximum weight": the AUW limit, or the CBE if heavier.
    W_max = onp.maximum(W, auw_max * a.g) if auw_max is not None else W
    vs = stall_speed(a, polar, W_max, S)
    vs_cbe = stall_speed(a, polar, W, S)
    V_l = best_loiter_speed(a, polar, W, b, S, taper)
    t, p_loiter, p_climb = endurance(a, polar, mission, W, b, S, taper,
                                     e_nom * a.usable, V_l)
    p_cruise, cl_cruise, _ = prop_power(a, polar, W, b, S, taper, 15.0)
    t_cruise, _, _ = endurance(a, polar, mission, W, b, S, taper, e_nom * a.usable, 15.0)
    _, cl_loiter, D_loiter = prop_power(a, polar, W, b, S, taper, V_l)

    eta_me = v("propulsion.eta_motor") * v("propulsion.eta_esc")
    tw = v("propulsion.static_thrust_to_weight")
    p_full = full_throttle_power(W, tw, v("propulsion.prop_diameter"),
                                 v("propulsion.figure_of_merit"), a.rho, eta_me)

    # Spar: all bending in the tube (printed skin ignored: conservative).
    n_ult = v("loads.n_limit") * v("loads.ultimate_factor")
    m_wing_total = m_wing + m_spar
    half_lift = n_ult * (auw - m_wing_total) * a.g / 2  # wing inertia relief
    y_ell = 4 / (3 * onp.pi) * b / 2
    y_trap = b / 2 * (1 + 2 * taper) / (3 * (1 + taper))
    y_c = (y_ell + y_trap) / 2  # Schrenk
    M_root = half_lift * y_c
    I = onp.pi / 64 * (od ** 4 - idd ** 4)
    sigma = M_root * (od / 2) / I
    ms = v("material.cf_tube.design_allowable") / sigma - 1
    t_root = 0.14 * c_root  # SD7062 thickness; tube must fit (checked in report)
    t_tip_spar = 0.14 * c_root * (1 + (taper - 1) * spar_len / b)

    x_np = v("aero.np_frac_mac") * mac  # MAC LE at x = 0 (unswept LE)
    return {
        "S": S, "mac": mac, "AR": AR, "c_root": c_root, "auw": auw, "W": W,
        "m_wing": m_wing, "m_tail": m_tail, "m_spar": m_spar, "m_batt": m_batt,
        "s_tail": s_tail, "e_nom": e_nom, "i_batt": i_batt, "v_min": v_min,
        "v_stall": vs, "v_stall_cbe": vs_cbe, "v_loiter": V_l, "cl_loiter": cl_loiter, "ld_loiter": W / D_loiter,
        "p_loiter": p_loiter, "p_climb": p_climb, "p_cruise": p_cruise,
        "cl_cruise": cl_cruise, "endurance": t, "endurance_at_15": t_cruise,
        "p_full": p_full, "i_full": p_full / v_min,
        "i_esc": v("propulsion.esc_current_rating") * v("propulsion.esc_current_derate"),
        "M_root": M_root, "sigma_spar": sigma, "spar_ms": ms,
        "t_root": t_root, "t_spar_end": t_tip_spar, "od": od,
        "x_np": x_np, "x_wing_cg": 0.42 * mac, "x_spar": 0.25 * c_root,
        "x_tail": 0.25 * mac + v("tail.arm"),
        "static_thrust": tw * W, "wing_loading": auw / S,
    }


def monte_carlo(P: Program, polar_for, mission, auw_max, n=N_MC, seed=SEED):
    """Triangular(low, nominal, high) on every uncertain input. Inputs independent."""
    rng = onp.random.default_rng(seed)
    samples = {}
    for pid in sorted(P.accessed_params):
        p = P.params[pid]
        if pid.startswith("sizing.") or pid.startswith("trade."):
            continue
        if p.low_si is None or p.high_si is None or p.high_si == p.low_si:
            continue
        if pid == "aero.n_crit":
            continue  # folded into profile_drag_factor (one polar per run)
        samples[pid] = rng.triangular(p.low_si, p.si, p.high_si, size=n)
    return baseline(P, polar_for, mission, samples, auw_max), sorted(samples)


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def q(value, unit, status="derived", low=None, high=None, source=""):
    node = {"value": float(round(from_si(value, unit), 4)), "unit": unit, "status": status}
    if low is not None:
        lo, hi = float(round(from_si(low, unit), 4)), float(round(from_si(high, unit), 4))
        lo, hi = min(lo, node["value"]), max(hi, node["value"])
        node["uncertainty"] = {"low": lo, "high": hi}
    if source:
        node["source"] = source
    return node


def input_snapshot(P: Program) -> dict:
    """Every input this run read, in SI. Keys: param id, req:<ID>/<min|max>,
    iface:mass_budget/<item>/mass. Checked by airprog.checks.staleness."""
    snap = {}
    for pid in sorted(P.accessed_params):
        if pid.startswith("sizing."):
            continue
        p = P.params[pid]
        snap[pid] = p.value if p.is_text else float(p.si)
    for rid in sorted(P.accessed_requirements):
        for side, node in P.requirement(rid).get("limit", {}).items():
            snap[f"req:{rid}/{side}"] = float(P.quantity(node))
    items = {i["id"]: i for i in P.interfaces["mass_budget"]["items"]}
    for iid in sorted(FIXED_ITEMS_READ):
        snap[f"iface:mass_budget/{iid}/mass"] = float(P.quantity(items[iid]["mass"]))
    return snap


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--no-write", action="store_true", help="print only")
    args = ap.parse_args(argv)

    root = Path(args.root)
    P = load(root)
    g = P.si("environment.g")
    mission = Mission(P.si("mission.climb_time"), P.si("mission.climb_rate"),
                      P.si("mission.energy_reserve_fraction"))
    airfoil = P.text("wing.airfoil")

    # Polar at the loiter Reynolds number of a ~0.2 m chord at ~11 m/s.
    re_ref = 1.5e5
    polars: dict[float, Polar] = {}

    def polar_for(n_crit: float) -> Polar:
        if n_crit not in polars:
            polars[n_crit] = make_polar(airfoil, re_ref, n_crit)
        return polars[n_crit]

    p_nom = polar_for(P.si("aero.n_crit"))
    p_bad = polar_for(P.param("aero.n_crit").high_si)  # high n_crit: later transition, lower clmax? see report
    p_good = polar_for(P.param("aero.n_crit").low_si)
    polar_case = {"nominal": p_nom,
                  "pessimistic": min((p_bad, p_good), key=lambda p: p.clmax),
                  "optimistic": max((p_bad, p_good), key=lambda p: p.clmax)}

    od, idd = P.si("spar.outer_diameter"), P.si("spar.inner_diameter")
    fx = Fixed(
        taper=P.si("wing.taper_ratio"), tail_arm=P.si("tail.arm"),
        vh=P.si("tail.h_volume_coeff"), vv=P.si("tail.v_volume_coeff"),
        spar_lin_density=P.si("material.cf_tube.density") * onp.pi / 4 * (od ** 2 - idd ** 2),
        payload=P.si("payload.mass"),
        b_max=P.quantity(P.requirement("REQ-GEO-001")["limit"]["max"], "length"),
        auw_max=P.quantity(P.requirement("REQ-MASS-001")["limit"]["max"], "mass"),
        v_stall_max=P.quantity(P.requirement("REQ-PERF-002")["limit"]["max"], "speed"),
    )
    t_req = P.quantity(P.requirement("REQ-PERF-003")["limit"]["min"], "time")

    results: dict = {"trades": {}, "polars": {}}
    for k, p in polars.items():
        results["polars"][f"n_crit={k:g}"] = {
            "clmax_2d": p.clmax, "cd_coeffs": p.coeffs, "fit_rms": p.fit_rms,
            "re_ref": p.re_ref}

    # 1. Max endurance at the v0 limits, per chemistry and assumption corner.
    for chem in ("lipo", "liion"):
        for case in ("optimistic", "nominal", "pessimistic"):
            a = Assumptions.from_program(P, chem, case)
            for growth in (False, True):
                key = f"max_endurance/{chem}/{case}/{'growth' if growth else 'cbe'}"
                results["trades"][key] = optimise(a, polar_case[case], mission, fx,
                                                  growth=growth)

    a_nom = Assumptions.from_program(P, "liion", "nominal")
    a_nom_lipo = Assumptions.from_program(P, "lipo", "nominal")
    T = results["trades"]
    # 2. Same, but the loiter is flown at the 15 m/s cruise speed.
    T["max_endurance_at_15ms/liion/nominal/cbe"] = optimise(a_nom, p_nom, mission, fx,
                                                            v_loiter=15.0)
    # 3. What AUW would 40 min need (mass limit removed)?
    for chem, a in (("liion", a_nom), ("lipo", a_nom_lipo)):
        for growth in (False, True):
            T[f"min_auw_for_40min/{chem}/nominal/{'growth' if growth else 'cbe'}"] = optimise(
                a, p_nom, mission, fx, objective="min_auw", auw_max=10.0,
                endurance_min=t_req, growth=growth)
    # 4. Relax the stall limit: what does the endurance optimum want?
    T["max_endurance_no_stall_limit/liion/nominal/cbe"] = optimise(
        a_nom, p_nom, mission, fx, v_stall_max=None)
    # 5. Relax span to 1.8 m (AUW kept): does span buy the 40 min?
    T["max_endurance_span_1.8m/liion/nominal/cbe"] = optimise(a_nom, p_nom, mission, fx,
                                                              b_max=1.8)
    # 6. Preview of planned stress test 1: payload 300 g.
    T["max_endurance_payload_300g/liion/nominal/cbe"] = optimise(
        a_nom, p_nom, mission, fx, payload=0.300)
    # 7. Without flight-test instrumentation (FC, GPS, airspeed, power module).
    instr = sum(P.quantity(i["mass"], "mass") for i in P.interfaces["mass_budget"]["items"]
                if i.get("group") == "instrumentation")
    a_noinst = replace(a_nom, m_fixed_cbe=a_nom.m_fixed_cbe - instr)
    T["max_endurance_no_instrumentation/liion/nominal/cbe"] = optimise(a_noinst, p_nom,
                                                                       mission, fx)

    # Baseline point design + Monte Carlo.
    B = baseline(P, polar_for, mission, auw_max=fx.auw_max)
    MC, mc_inputs = monte_carlo(P, polar_for, mission, fx.auw_max)
    pct = {k: (float(onp.percentile(MC[k], 5)), float(onp.percentile(MC[k], 95)))
           for k in ("auw", "v_stall", "endurance", "p_loiter", "spar_ms", "m_wing",
                     "endurance_at_15")}
    med = {k: float(onp.median(MC[k]))
           for k in ("auw", "v_stall", "endurance", "p_loiter", "spar_ms", "m_wing",
                     "endurance_at_15")}
    prob = {
        "auw_le_limit": float(onp.mean(MC["auw"] <= fx.auw_max)),
        "stall_lt_limit": float(onp.mean(MC["v_stall"] < fx.v_stall_max)),
        "endurance_ge_req": float(onp.mean(MC["endurance"] >= t_req)),
        "endurance_at_15_ge_req": float(onp.mean(MC["endurance_at_15"] >= t_req)),
        "all_three": float(onp.mean((MC["auw"] <= fx.auw_max)
                                    & (MC["v_stall"] < fx.v_stall_max)
                                    & (MC["endurance"] >= t_req))),
        "spar_ms_ge_0": float(onp.mean(MC["spar_ms"] >= 0)),
    }
    results["baseline"] = {k: float(v) for k, v in B.items()}
    results["monte_carlo"] = {"n": N_MC, "seed": SEED, "inputs": mc_inputs,
                              "p5_p95": pct, "median": med,
                              "probability": prob}
    results["fixed"] = fx.__dict__ | {"endurance_required": t_req}

    report = render_report(results, P, airfoil)
    print(report)
    if args.no_write:
        return 0

    rdir = root / "analysis" / "reports"
    rdir.mkdir(parents=True, exist_ok=True)
    (rdir / "feasibility_sizing.md").write_text(report, encoding="utf-8")
    (rdir / "feasibility_sizing.json").write_text(
        json.dumps(results, indent=1, default=float) + "\n", encoding="utf-8")

    src = "analysis/feasibility_sizing.py (baseline; 5-95% from Monte Carlo)"
    outputs = {
        "_owner": "aero",
        "wing_area": q(B["S"], "m^2"),
        "mac": q(B["mac"], "mm"),
        "aspect_ratio": q(B["AR"], "-"),
        "x_mac_le": q(0.0, "mm", source="unswept leading edge"),
        "x_np": q(B["x_np"], "mm"),
        "x_wing_cg": q(B["x_wing_cg"], "mm", source="0.42 MAC, typical for a built-up wing"),
        "x_spar": q(B["x_spar"], "mm", source="spar at 25% root chord"),
        "x_tail": q(B["x_tail"], "mm"),
        "tail_area": q(B["s_tail"], "m^2"),
        "m_wing_structure": q(B["m_wing"], "g", low=pct["m_wing"][0], high=pct["m_wing"][1],
                              source=src),
        "m_spar": q(B["m_spar"], "g"),
        "m_tail": q(B["m_tail"], "g"),
        "m_battery": q(B["m_batt"], "g"),
        "auw_cbe": q(B["auw"], "g", low=pct["auw"][0], high=pct["auw"][1], source=src),
        "v_stall": q(B["v_stall"], "m/s", low=pct["v_stall"][0], high=pct["v_stall"][1],
                     source=src + "; at max weight = max(AUW limit, CBE)"),
        "v_loiter": q(B["v_loiter"], "m/s"),
        "p_prop_loiter": q(B["p_loiter"], "W", low=pct["p_loiter"][0], high=pct["p_loiter"][1],
                           source=src + "; excludes avionics"),
        "p_prop_climb": q(B["p_climb"], "W", source="excludes avionics"),
        "p_prop_cruise_15": q(B["p_cruise"], "W", source="excludes avionics"),
        "p_elec_full_throttle": q(B["p_full"], "W"),
        "battery_energy_nominal": q(B["e_nom"], "Wh"),
        "battery_max_current_derated": q(B["i_batt"], "A"),
        "battery_voltage_min_loaded": q(B["v_min"], "V"),
        "esc_current_derated": q(B["i_esc"], "A"),
        "static_thrust_required": q(B["static_thrust"], "N"),
        "endurance_model": q(B["endurance"], "min", low=pct["endurance"][0],
                             high=pct["endurance"][1],
                             source=src + "; Tier 0 power budget recomputes this"),
        "spar_root_moment_ultimate": q(B["M_root"], "N*m"),
        "spar_margin_of_safety": q(B["spar_ms"], "-", low=pct["spar_ms"][0],
                                   high=pct["spar_ms"][1], source=src),
    }
    derived = {
        "namespace": "sizing",
        "owner": "aero",
        "generated_by": "analysis/feasibility_sizing.py",
        "note": "GENERATED FILE - do not edit. Re-run the generator instead.",
        "inputs": input_snapshot(P),
        "outputs": outputs,
    }
    import yaml
    path = root / "params" / "derived" / "sizing.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("# GENERATED by analysis/feasibility_sizing.py - do not edit by hand.\n")
        yaml.safe_dump(derived, f, sort_keys=False, width=100)
    print(f"\nwrote {path.relative_to(root)} and analysis/reports/feasibility_sizing.*")
    return 0


def render_report(R: dict, P: Program, airfoil: str) -> str:
    fx = R["fixed"]
    t_req = fx["endurance_required"]
    L = []
    w = L.append
    w("# Phase 0 feasibility sizing (generated)\n")
    w("Generated by `analysis/feasibility_sizing.py`. Do not edit; re-run it.\n")
    w(f"Limits used: span <= {fx['b_max']:.2f} m, AUW <= {fx['auw_max']*1000:.0f} g, "
      f"stall <= {fx['v_stall_max']:.1f} m/s, endurance >= {t_req/60:.0f} min, "
      f"payload {fx['payload']*1000:.0f} g.\n")
    w(f"Airfoil {airfoil}; NeuralFoil polars at Re = 1.5e5:\n")
    w("| n_crit | 2D clmax | drag-polar fit rms |\n|---|---|---|")
    for k, p in R["polars"].items():
        w(f"| {k.split('=')[1]} | {p['clmax_2d']:.2f} | {p['fit_rms']:.5f} |")
    w("")
    w("## Trade studies (asb.Opti)\n")
    w("CBE = current best estimate masses. growth = mass-growth allowance "
      "added to airframe and fixed items (battery gets what is left).\n")
    w("| case | S m^2 | AR | AUW g | battery g | V_stall m/s | V_loiter m/s | "
      "P_loiter W | endurance min |")
    w("|---|---|---|---|---|---|---|---|---|")
    for key, r in R["trades"].items():
        if not r.get("feasible"):
            w(f"| {key} | infeasible | | | | | | | |")
            continue
        w(f"| {key} | {r['S']:.3f} | {r['AR']:.1f} | {r['auw']*1000:.0f} | "
          f"{r['m_batt']*1000:.0f} | {r['v_stall']:.2f} | {r['v_loiter']:.1f} | "
          f"{r['p_loiter']:.1f} | {r['endurance']/60:.1f} |")
    w("")
    B = R["baseline"]
    w("## Baseline point design (params/master.yaml)\n")
    w("| quantity | value |\n|---|---|")
    rows = [
        ("wing area", f"{B['S']:.3f} m^2 (root chord {B['c_root']*1000:.0f} mm, "
                      f"MAC {B['mac']*1000:.0f} mm, AR {B['AR']:.1f})"),
        ("wing loading", f"{B['wing_loading']*10:.1f} g/dm^2 at CBE mass"),
        ("AUW (CBE)", f"{B['auw']*1000:.0f} g"),
        ("wing / spar / tail / battery", f"{B['m_wing']*1000:.0f} / {B['m_spar']*1000:.0f} / "
                                         f"{B['m_tail']*1000:.0f} / {B['m_batt']*1000:.0f} g"),
        ("battery energy (nominal)", f"{B['e_nom']/3600:.1f} Wh"),
        ("stall speed at max weight / at CBE", f"{B['v_stall']:.2f} / {B['v_stall_cbe']:.2f} m/s"),
        ("loiter speed / CL / L/D", f"{B['v_loiter']:.1f} m/s / {B['cl_loiter']:.2f} / "
                                    f"{B['ld_loiter']:.1f}"),
        ("propulsion power at loiter (elec)", f"{B['p_loiter']:.1f} W"),
        ("propulsion power at 15 m/s (elec)", f"{B['p_cruise']:.1f} W (CL {B['cl_cruise']:.2f})"),
        ("endurance, loiter at V_loiter", f"{B['endurance']/60:.1f} min"),
        ("endurance, loiter at 15 m/s", f"{B['endurance_at_15']/60:.1f} min"),
        ("full-throttle power / current", f"{B['p_full']:.0f} W / {B['i_full']:.1f} A"),
        ("battery / ESC derated current", f"{B['i_batt']:.1f} A / {B['i_esc']:.1f} A"),
        ("spar root moment (ultimate)", f"{B['M_root']:.1f} N m"),
        ("spar stress / MS", f"{B['sigma_spar']/1e6:.0f} MPa / {B['spar_ms']:+.2f}"),
        ("airfoil depth at root / spar end", f"{B['t_root']*1000:.0f} / "
                                             f"{B['t_spar_end']*1000:.0f} mm "
                                             f"(tube {B['od']*1000:.0f} mm)"),
    ]
    for k, v in rows:
        w(f"| {k} | {v} |")
    w("")
    MC = R["monte_carlo"]
    w(f"## Baseline uncertainty (Monte Carlo, n = {MC['n']}, seed {MC['seed']})\n")
    w("Triangular(low, nominal, high) on every uncertain master parameter, "
      "sampled independently.\n")
    w("Nominal values sit above the median where ranges are lopsided (e.g. "
      "eta_prop 0.45-0.60-0.68): the nominal case is optimistic.\n")
    w("| quantity | 5% | median | 95% |\n|---|---|---|---|")
    units = {"auw": ("g", 1000), "v_stall": ("m/s", 1), "endurance": ("min", 1 / 60),
             "endurance_at_15": ("min", 1 / 60), "p_loiter": ("W", 1), "spar_ms": ("-", 1),
             "m_wing": ("g", 1000)}
    for k, (lo, hi) in MC["p5_p95"].items():
        u, f = units[k]
        w(f"| {k} ({u}) | {lo*f:.2f} | {MC['median'][k]*f:.2f} | {hi*f:.2f} |")
    w("")
    w("| probability | value |\n|---|---|")
    for k, v in MC["probability"].items():
        w(f"| {k} | {v:.0%} |")
    w("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    sys.exit(main())
