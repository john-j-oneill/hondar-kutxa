import pytest

from airprog.checks import mass_budget


def test_totals_and_growth(data, build):
    r = mass_budget.check(build(data))
    assert r.ok
    m = r.metrics
    # payload 100 (requirement, 0%), battery 200 (measured, 2%),
    # motor 100 (vendor, 10%), airframe 200 (estimated, 15%)
    assert m["mass.auw_cbe"].si == pytest.approx(0.600)
    assert m["mass.growth"].si == pytest.approx(0.004 + 0.010 + 0.030)
    assert m["mass.auw_with_growth"].si == pytest.approx(0.644)
    assert m["mass.margin_with_growth"].si == pytest.approx(1.0 - 0.644)
    x = (0.1 * 0.05 + 0.2 * -0.05 + 0.1 * -0.2 + 0.2 * 0.15) / 0.6
    assert m["mass.x_cg_nominal"].si == pytest.approx(x)


def test_unknown_maturity_is_an_error(data, build):
    data["mass_budget"]["items"][2]["maturity"] = "hopeful"
    r = mass_budget.check(build(data))
    assert not r.ok and "growth allowance" in r.findings[0].message


def test_ref_items_must_not_override_maturity(data, build):
    data["mass_budget"]["items"][0]["maturity"] = "measured"
    assert not mass_budget.check(build(data)).ok


def test_duplicate_item(data, build):
    data["mass_budget"]["items"].append(dict(data["mass_budget"]["items"][2]))
    assert not mass_budget.check(build(data)).ok


def test_over_limit_at_cbe_warns(data, build):
    data["mass_budget"]["items"][3]["mass"] = "900 g"
    r = mass_budget.check(build(data))
    assert any(f.level == "warning" and "even at CBE" in f.message for f in r.findings)
