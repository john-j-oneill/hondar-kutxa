import pytest

from airprog.checks import Metric, compliance, integrity


def test_clean(data, build):
    assert integrity.check(build(data)).ok


def test_requirement_param_disagreement(data, build):
    data["requirements"]["requirements"][1]["limit"] = {"min": "300 g"}
    r = integrity.check(build(data))
    assert not r.ok
    assert "payload.mass" in r.findings[0].message and "REQ-PAY-001" in r.findings[0].message


def test_dangling_ref_in_interface(data, build):
    data["power_budget"]["segments"][1]["power"] = {"ref": "mission.p_cruise"}
    r = integrity.check(build(data))
    assert any("mission.p_cruise" in f.message for f in r.findings if f.level == "error")


def test_duplicate_and_malformed_ids(data, build):
    reqs = data["requirements"]["requirements"]
    reqs.append(dict(reqs[0]))
    reqs.append({"id": "R-1", "text": "x", "status": "baseline"})
    msgs = [f.message for f in integrity.check(build(data)).findings if f.level == "error"]
    assert any("duplicate" in m for m in msgs) and any("bad requirement id" in m for m in msgs)


def test_tbr_needs_a_decision(data, build):
    data["requirements"]["requirements"][0]["status"] = "tbr"
    assert not integrity.check(build(data)).ok


def _m(si, dim):
    return {"mass.auw_with_growth": Metric(si, dim, "kg"),
            "power.endurance": Metric(3600 * 2, "time", "min"),
            "cg.cases_outside_envelope": Metric(0, "dimensionless", "-")}


def verdicts(r):
    return {row["id"]: row["verdict"] for row in r.table}


def test_compliance_pass_and_fail(data, build):
    prog = build(data)
    r = compliance.check(prog, _m(0.9, "mass"))
    assert r.ok and verdicts(r)["REQ-MASS-001"] == "PASS"
    r = compliance.check(prog, _m(1.1, "mass"))
    assert not r.ok and verdicts(r)["REQ-MASS-001"] == "FAIL"


def test_tbr_failure_is_a_warning(data, build):
    req = data["requirements"]["requirements"][0]
    req["status"], req["tbr"] = "tbr", "DEC-999"
    r = compliance.check(build(data), _m(1.1, "mass"))
    assert r.ok
    assert any("DEC-999" in f.message for f in r.findings if f.level == "warning")


def test_strict_limit(data, build):
    data["requirements"]["requirements"][0]["strict"] = True
    assert not compliance.check(build(data), _m(1.0, "mass")).ok
    data["requirements"]["requirements"][0]["strict"] = False
    assert compliance.check(build(data), _m(1.0, "mass")).ok


def test_missing_metric_is_unverified_never_pass(data, build):
    r = compliance.check(build(data), {})
    assert verdicts(r)["REQ-MASS-001"] == "UNVERIFIED"


def test_dimension_mismatch_is_an_error(data, build):
    r = compliance.check(build(data), _m(0.9, "length"))
    assert not r.ok
