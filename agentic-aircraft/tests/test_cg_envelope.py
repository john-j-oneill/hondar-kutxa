import pytest

from airprog.checks import cg_envelope


def test_all_cases_trim_inside(data, build):
    r = cg_envelope.check(build(data))
    assert r.ok
    assert r.metrics["cg.cases_outside_envelope"].si == 0
    # envelope: x_np 80 mm, MAC 200 mm, SM 10-20% -> 40..60 mm
    assert r.metrics["cg.forward_limit"].si == pytest.approx(0.040)
    assert r.metrics["cg.aft_limit"].si == pytest.approx(0.060)
    for row in r.table:
        assert row["inside"] and row["cg_mm"] == pytest.approx(50.0)


def test_battery_tray_too_short_fails_a_case(data, build):
    # Tray stuck far forward: the empty case cannot move the CG aft enough.
    p = data["master"]["params"]["battery"]
    p["x_min"]["value"], p["x_max"]["value"] = -300, -250
    r = cg_envelope.check(build(data))
    assert r.metrics["cg.cases_outside_envelope"].si >= 1
    assert any(row["battery_at_stop"] for row in r.table)


def test_invalid_static_margin(data, build):
    data["cg_envelope"]["static_margin"] = {"min": "20 %", "max": "10 %"}
    assert not cg_envelope.check(build(data)).ok
