from airprog.checks import staleness
from airprog.model import load


def _with_derived(data):
    data["derived"] = {"toy": {
        "namespace": "toy", "generated_by": "analysis/toy.py",
        "inputs": {"wing.span": 1.0, "req:REQ-MASS-001/max": 1.0,
                   "iface:mass_budget/motor/mass": 0.1},
        "outputs": {"_owner": "aero",
                    "v_stall": {"value": 8.0, "unit": "m/s", "status": "derived"}}}}
    data["requirements"]["requirements"].append(
        {"id": "REQ-PERF-002", "text": "stall", "limit": {"max": "9 m/s"},
         "metric": "param:toy.v_stall", "status": "baseline"})
    return data


def test_current(data, build):
    r = staleness.check(build(_with_derived(data)))
    assert r.ok


def test_param_change_flags_downstream(data, build):
    d = _with_derived(data)
    d["master"]["params"]["wing"]["span"]["value"] = 1.2
    r = staleness.check(build(d))
    assert not r.ok
    msg = r.findings[0].message
    assert "wing.span" in msg and "REQ-PERF-002" in msg and "analysis/toy.py" in msg


def test_requirement_and_interface_changes_flag(data, build):
    d = _with_derived(data)
    d["requirements"]["requirements"][0]["limit"]["max"] = "1.2 kg"
    d["mass_budget"]["items"][2]["mass"] = "120 g"
    msg = staleness.check(build(d)).findings[0].message
    assert "req:REQ-MASS-001/max" in msg and "iface:mass_budget/motor/mass" in msg


def test_removed_input_is_stale(data, build):
    d = _with_derived(data)
    d["derived"]["toy"]["inputs"]["wing.chord"] = 0.2
    assert not staleness.check(build(d)).ok
