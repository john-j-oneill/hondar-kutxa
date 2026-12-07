import pytest

from airprog.model import ModelError
from conftest import P


def test_flatten_owner_and_quantity_forms(data, build):
    data["master"]["params"]["wing"]["_owner"] = "aero"
    data["master"]["params"]["wing"]["span"].pop("owner")
    prog = build(data)
    assert prog.param("wing.span").owner == "aero"
    assert prog.si("payload.mass", "mass") == pytest.approx(0.1)
    assert prog.quantity("5 mm", "length") == pytest.approx(0.005)
    assert prog.quantity({"value": 5, "unit": "mm"}) == pytest.approx(0.005)
    assert prog.quantity({"ref": "wing.mac"}, "length") == pytest.approx(0.2)


def test_access_is_recorded(data, build):
    prog = build(data)
    prog.si("wing.span")
    prog.requirement("REQ-MASS-001")
    assert "wing.span" in prog.accessed_params
    assert "REQ-MASS-001" in prog.accessed_requirements


@pytest.mark.parametrize("bad, match", [
    (P(1, "furlongs"), "unknown unit"),
    (P(1, "m", status="guessed"), "status"),
    (P(5, "m", "assumed", uncertainty={"low": 1, "high": 2}), "outside its range"),
    ({"value": 1, "unit": "m", "status": "decided"}, "no owner"),
    ({"value": 1, "status": "decided", "owner": "x"}, "no unit"),
])
def test_bad_parameters_fail_loading(data, build, bad, match):
    data["master"]["params"]["wing"]["bad"] = bad
    with pytest.raises(ModelError, match=match):
        build(data)


def test_wrong_dimension_on_read(data, build):
    prog = build(data)
    with pytest.raises(ModelError, match="expected a mass"):
        prog.quantity({"ref": "wing.span"}, "mass", where="test")
