import pytest

from airprog.checks import power_budget


def test_endurance(data, build):
    r = power_budget.check(build(data))
    assert r.ok
    avail_j = 100 * 3600 * 0.8 * 0.9
    climb_j = 100 * 60
    expected = 60 + (avail_j - climb_j) / 50
    assert r.metrics["power.endurance"].si == pytest.approx(expected)
    assert r.metrics["power.peak_current"].si == pytest.approx(15.0)
    assert r.metrics["power.current_margin"].si == pytest.approx(5.0)


def test_continuous_load_is_added(data, build):
    data["master"]["params"]["mission"]["p_avionics"]["value"] = 10
    r = power_budget.check(build(data))
    avail_j = 100 * 3600 * 0.8 * 0.9
    expected = 60 + (avail_j - 110 * 60) / 60
    assert r.metrics["power.endurance"].si == pytest.approx(expected)


def test_peak_current_over_limit_is_an_error(data, build):
    data["master"]["params"]["mission"]["p_peak"]["value"] = 250  # 25 A at 10 V
    r = power_budget.check(build(data))
    assert not r.ok and "exceeds the battery limit" in r.findings[0].message


def test_two_fill_segments_rejected(data, build):
    data["power_budget"]["segments"][0]["duration"] = "fill"
    assert not power_budget.check(build(data)).ok


def test_unit_mistake_caught(data, build):
    # someone writes a current where a power belongs
    data["power_budget"]["segments"][1]["power"] = "5 A"
    r = power_budget.check(build(data))
    assert not r.ok and "expected a power" in r.findings[0].message
