"""A deliberately small, explicit unit table.

Every quantity in the repo is written as a value plus a unit string. Units
must appear in UNITS below (a typo such as "mah" is an error, not a guess),
and every consumer asks for a *dimension*, so a mass can never be read where
a length was meant. Values are converted to SI on load; all arithmetic in
checks and analyses is done in SI.

Why not pint? See DECISIONS.md (DEC-005): a whitelist we can read in one
screen is easier to audit, and we never need offsets or exotic units.
"""

from __future__ import annotations

from dataclasses import dataclass

# unit -> (dimension, factor to SI)
UNITS: dict[str, tuple[str, float]] = {
    # dimensionless
    "-": ("dimensionless", 1.0),
    "%": ("dimensionless", 0.01),
    "text": ("text", 1.0),  # non-numeric parameters (airfoil names, ...)
    # length
    "m": ("length", 1.0),
    "cm": ("length", 0.01),
    "mm": ("length", 0.001),
    "in": ("length", 0.0254),
    # area
    "m^2": ("area", 1.0),
    "dm^2": ("area", 0.01),
    "cm^2": ("area", 1e-4),
    "mm^2": ("area", 1e-6),
    # mass
    "kg": ("mass", 1.0),
    "g": ("mass", 0.001),
    # time
    "s": ("time", 1.0),
    "min": ("time", 60.0),
    "h": ("time", 3600.0),
    # speed, acceleration
    "m/s": ("speed", 1.0),
    "km/h": ("speed", 1 / 3.6),
    "m/s^2": ("acceleration", 1.0),
    # load factor is its own dimension so it cannot be mixed up with m/s^2
    "g0": ("load_factor", 1.0),
    # angle
    "rad": ("angle", 1.0),
    "deg": ("angle", 3.141592653589793 / 180),
    # force, moment, stress
    "N": ("force", 1.0),
    "gf": ("force", 0.00980665),
    "N*m": ("moment", 1.0),
    "Pa": ("stress", 1.0),
    "MPa": ("stress", 1e6),
    "GPa": ("stress", 1e9),
    # electrical
    "W": ("power", 1.0),
    "Wh": ("energy", 3600.0),
    "J": ("energy", 1.0),
    "V": ("voltage", 1.0),
    "A": ("current", 1.0),
    "Ah": ("charge", 3600.0),
    "mAh": ("charge", 3.6),
    "C": ("c_rate", 1.0),  # battery C-rating, 1/h relative to capacity
    "rpm/V": ("kv", 1.0),
    # densities
    "kg/m^3": ("density", 1.0),
    "g/cm^3": ("density", 1000.0),
    "kg/m^2": ("areal_density", 1.0),
    "g/dm^2": ("areal_density", 0.1),
    "kg/m": ("linear_density", 1.0),
    "g/m": ("linear_density", 0.001),
    "Wh/kg": ("specific_energy", 3600.0),
    "m^2/s": ("kinematic_viscosity", 1.0),
    # money and rates (cost model)
    "USD": ("money", 1.0),
    "USD/h": ("money_rate", 1 / 3600),
    "USD/kg": ("money_per_mass", 1.0),
}


class UnitError(ValueError):
    """A unit is unknown, or has the wrong dimension for where it is used."""


@dataclass(frozen=True)
class Quantity:
    """A value already converted to SI, with the unit it was written in."""

    si: float
    unit: str
    dimension: str

    def to(self, unit: str) -> float:
        dim, factor = lookup(unit)
        if dim != self.dimension:
            raise UnitError(f"cannot express {self.dimension} in {unit!r} ({dim})")
        return self.si / factor


def lookup(unit: str) -> tuple[str, float]:
    try:
        return UNITS[unit]
    except KeyError:
        raise UnitError(f"unknown unit {unit!r}; add it to airprog/units.py if real") from None


def dimension_of(unit: str) -> str:
    return lookup(unit)[0]


def to_si(value: float, unit: str, expect: str | None = None) -> float:
    dim, factor = lookup(unit)
    if expect is not None and dim != expect:
        raise UnitError(f"expected a {expect}, got {unit!r} which is a {dim}")
    if dim == "text":
        raise UnitError("text values have no SI value")
    return float(value) * factor


def from_si(si: float, unit: str) -> float:
    return si / lookup(unit)[1]


def parse(text: str) -> tuple[float, str]:
    """Parse the short form "200 g" into (200.0, "g")."""
    parts = str(text).strip().split()
    if len(parts) != 2:
        raise UnitError(f"expected '<number> <unit>', got {text!r}")
    try:
        return float(parts[0]), parts[1]
    except ValueError:
        raise UnitError(f"not a number in {text!r}") from None
