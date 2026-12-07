import pytest

from airprog.units import UnitError, dimension_of, from_si, parse, to_si


def test_conversions():
    assert to_si(200, "g") == pytest.approx(0.2)
    assert to_si(4500, "mAh") == pytest.approx(16200)
    assert to_si(150, "Wh/kg") == pytest.approx(540000)
    assert to_si(13, "g/dm^2") == pytest.approx(1.3)
    assert from_si(2400, "min") == pytest.approx(40)
    assert to_si(10, "in") == pytest.approx(0.254)


def test_unknown_unit_is_an_error_not_a_guess():
    with pytest.raises(UnitError, match="unknown unit"):
        to_si(2200, "mah")


def test_dimension_is_enforced():
    with pytest.raises(UnitError, match="expected a mass"):
        to_si(5, "m", expect="mass")
    # load factor is not an acceleration
    assert dimension_of("g0") != dimension_of("m/s^2")


def test_parse_short_form():
    assert parse("1.3 kg") == (1.3, "kg")
    with pytest.raises(UnitError):
        parse("1.3kg")
    with pytest.raises(UnitError):
        parse("abc kg")
