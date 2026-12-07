"""Shared fixtures: a tiny synthetic program, and a copy of the real one."""

from __future__ import annotations

import copy
import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from airprog.model import load  # noqa: E402


def P(value, unit, status="decided", owner="pm", **kw):
    return {"value": value, "unit": unit, "status": status, "owner": owner, **kw}


BASE = {
    "requirements": {"schema_version": 1, "requirements": [
        {"id": "REQ-MASS-001", "text": "AUW", "limit": {"max": "1.0 kg"},
         "metric": "mass.auw_with_growth", "status": "baseline"},
        {"id": "REQ-PAY-001", "text": "payload", "limit": {"min": "100 g"},
         "metric": "param:payload.mass", "status": "baseline"},
        {"id": "REQ-PERF-003", "text": "endurance", "limit": {"min": "60 min"},
         "metric": "power.endurance", "status": "baseline"},
        {"id": "REQ-PAY-002", "text": "cg", "limit": {"max": "0 -"},
         "metric": "cg.cases_outside_envelope", "status": "baseline"},
    ]},
    "master": {"schema_version": 1, "params": {
        "payload": {"mass": P(100, "g", "requirement", source="REQ-PAY-001"),
                    "x": P(50, "mm"), "half": P(20, "mm")},
        "wing": {"span": P(1.0, "m"), "mac": P(200, "mm"), "x_np": P(80, "mm")},
        "battery": {"mass": P(200, "g", "measured"), "x": P(-50, "mm"),
                    "x_min": P(-150, "mm"), "x_max": P(100, "mm"),
                    "energy": P(100, "Wh", "measured"), "usable": P(0.8, "-"),
                    "v_min": P(10, "V"), "i_max": P(20, "A")},
        "mission": {"reserve": P(0.1, "-"), "climb_time": P(60, "s"),
                    "p_climb": P(100, "W", "estimated", uncertainty={"low": 80, "high": 150}),
                    "p_loiter": P(50, "W", "estimated", uncertainty={"low": 40, "high": 70}),
                    "p_peak": P(150, "W"), "p_avionics": P(0, "W")},
    }},
    "mass_budget": {
        "interface": "mass_budget", "owner": "pm", "limit_requirement": "REQ-MASS-001",
        "requirement_refs": ["REQ-MASS-001"],
        "growth_allowance": {"requirement": 0.0, "measured": 0.02, "decided": 0.05,
                             "vendor": 0.10, "estimated": 0.15, "assumed": 0.25,
                             "derived": 0.15, "proposed": 0.15},
        "items": [
            {"id": "payload", "group": "payload", "owner": "pm",
             "mass": {"ref": "payload.mass"}, "x": {"ref": "payload.x"}},
            {"id": "battery", "group": "energy", "owner": "prop",
             "mass": {"ref": "battery.mass"}, "x": {"ref": "battery.x"}, "trim": True},
            {"id": "motor", "group": "prop", "owner": "prop", "mass": "100 g",
             "maturity": "vendor", "x": "-200 mm"},
            {"id": "airframe", "group": "airframe", "owner": "str", "mass": "200 g",
             "maturity": "estimated", "x": "150 mm"},
        ]},
    "cg_envelope": {
        "interface": "cg_envelope", "owner": "aero", "requirement_refs": ["REQ-PAY-002"],
        "mac": {"ref": "wing.mac"}, "x_mac_le": "0 mm", "x_np": {"ref": "wing.x_np"},
        "static_margin": {"min": "10 %", "max": "20 %"},
        "payload": {"mass_item": "payload", "cg_ref": {"ref": "payload.x"},
                    "cg_half_range": {"ref": "payload.half"}},
        "battery": {"mass_item": "battery", "x_min": {"ref": "battery.x_min"},
                    "x_max": {"ref": "battery.x_max"}},
        "loading_cases": [
            {"id": "empty", "payload_mass": "0 g", "payload_x": "ref"},
            {"id": "full_fwd", "payload_mass": {"ref": "payload.mass"}, "payload_x": "fwd"},
            {"id": "full_aft", "payload_mass": {"ref": "payload.mass"}, "payload_x": "aft"},
        ]},
    "power_budget": {
        "interface": "power_budget", "owner": "prop", "requirement_refs": ["REQ-PERF-003"],
        "battery": {"energy_nominal": {"ref": "battery.energy"},
                    "usable_fraction": {"ref": "battery.usable"},
                    "max_continuous_current": {"ref": "battery.i_max"},
                    "voltage_min_loaded": {"ref": "battery.v_min"}},
        "reserve_fraction": {"ref": "mission.reserve"},
        "continuous_loads": [{"id": "avionics", "power": {"ref": "mission.p_avionics"}}],
        "segments": [
            {"id": "climb", "duration": {"ref": "mission.climb_time"},
             "power": {"ref": "mission.p_climb"}},
            {"id": "loiter", "duration": "fill", "power": {"ref": "mission.p_loiter"}}],
        "peak_loads": [{"id": "full", "power": {"ref": "mission.p_peak"}}],
        "current_limits": [{"id": "battery", "current": {"ref": "battery.i_max"}}]},
}


def write_program(root: Path, data: dict) -> Path:
    for sub in ("requirements", "params/derived", "interfaces"):
        (root / sub).mkdir(parents=True, exist_ok=True)

    def dump(rel, obj):
        with open(root / rel, "w") as f:
            yaml.safe_dump(obj, f, sort_keys=False)

    dump("requirements/requirements.yaml", data["requirements"])
    dump("params/master.yaml", data["master"])
    for name in ("mass_budget", "cg_envelope", "power_budget"):
        dump(f"interfaces/{name}.yaml", data[name])
    for name, doc in data.get("derived", {}).items():
        dump(f"params/derived/{name}.yaml", doc)
    return root


@pytest.fixture
def data():
    """A deep copy of the synthetic program; edit it, then call `build`."""
    return copy.deepcopy(BASE)


@pytest.fixture
def build(tmp_path):
    def _build(d):
        return load(write_program(tmp_path / "prog", d))
    return _build


@pytest.fixture
def real_copy(tmp_path):
    """A writable copy of the real program's data files."""
    dst = tmp_path / "real"
    for sub in ("requirements", "params", "interfaces"):
        shutil.copytree(ROOT / sub, dst / sub)
    return dst
