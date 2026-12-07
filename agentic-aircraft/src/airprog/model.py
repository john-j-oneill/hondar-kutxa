"""Load the program's digital thread from YAML into plain Python objects.

Files (all paths relative to the program root):

    requirements/requirements.yaml   what the CEO asked for
    params/master.yaml               the one master parameter set (inputs)
    params/derived/*.yaml            values computed by analyses (generated)
    interfaces/*.yaml                contracts between disciplines

A quantity may be written three ways anywhere a number is expected:

    "200 g"                          short form
    {value: 200, unit: g}            long form
    {ref: wing.span}                 a reference to a parameter

Loading never does design arithmetic; it only converts units and resolves
references, so every check sees SI floats.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from . import PROGRAM_ROOT
from .units import UnitError, dimension_of, lookup, parse, to_si

PARAM_STATUSES = {
    "requirement",  # flows straight from a requirement
    "decided",      # a design decision, see DECISIONS.md
    "proposed",     # a design value awaiting a gate
    "assumed",      # an engineering assumption, no data yet
    "estimated",    # from a model, handbook or similar aircraft
    "vendor",       # from a vendor listing: UNTRUSTED until inspected
    "measured",     # from our own test data
    "derived",      # computed by an analysis (params/derived only)
}
TRUSTED_STATUSES = {"requirement", "decided", "measured"}


class ModelError(ValueError):
    """The repo's data is structurally wrong (bad ref, bad unit, ...)."""


@dataclass
class Param:
    id: str
    value: Any
    unit: str
    dimension: str
    si: float | None
    owner: str
    status: str
    source: str = ""
    low_si: float | None = None
    high_si: float | None = None
    notes: str = ""
    origin: str = ""  # file it came from

    @property
    def is_text(self) -> bool:
        return self.dimension == "text"


@dataclass
class DerivedSet:
    namespace: str
    path: Path
    generated_by: str
    inputs: dict[str, Any]  # param id -> SI value (or text) seen by the analysis
    outputs: list[str]


@dataclass
class Program:
    root: Path
    requirements: list[dict]
    params: dict[str, Param]
    derived: list[DerivedSet]
    interfaces: dict[str, dict]
    raw: dict[str, Any] = field(default_factory=dict)
    # Everything read through the accessors below is recorded, so an analysis
    # can snapshot exactly the inputs it used (see airprog.checks.staleness).
    accessed_params: set[str] = field(default_factory=set)
    accessed_requirements: set[str] = field(default_factory=set)

    # -- parameter access -------------------------------------------------
    def param(self, pid: str) -> Param:
        try:
            p = self.params[pid]
        except KeyError:
            raise ModelError(f"unknown parameter {pid!r}") from None
        self.accessed_params.add(pid)
        return p

    def si(self, pid: str, expect: str | None = None) -> float:
        p = self.param(pid)
        if expect is not None and p.dimension != expect:
            raise UnitError(f"{pid} is a {p.dimension}, expected a {expect}")
        if p.si is None:
            raise UnitError(f"{pid} is text, not a number")
        return p.si

    def text(self, pid: str) -> str:
        p = self.param(pid)
        if not p.is_text:
            raise UnitError(f"{pid} is a number, not text")
        return str(p.value)

    def quantity(self, node: Any, expect: str | None = None, where: str = "") -> float:
        """Resolve any of the three quantity forms to an SI float."""
        try:
            if isinstance(node, str):
                value, unit = parse(node)
                return to_si(value, unit, expect)
            if isinstance(node, dict) and "ref" in node:
                return self.si(node["ref"], expect)
            if isinstance(node, dict) and "value" in node and "unit" in node:
                return to_si(node["value"], node["unit"], expect)
        except (UnitError, ModelError) as e:
            raise ModelError(f"{where}: {e}") from None
        raise ModelError(f"{where}: not a quantity: {node!r}")

    def requirement(self, rid: str) -> dict:
        for r in self.requirements:
            if r["id"] == rid:
                self.accessed_requirements.add(rid)
                return r
        raise ModelError(f"unknown requirement {rid!r}")


# -- loading ----------------------------------------------------------------

def _read_yaml(path: Path) -> Any:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _make_param(pid: str, node: dict, origin: str, default_owner: str = "") -> Param:
    unit = node.get("unit")
    if unit is None:
        raise ModelError(f"{origin}: {pid} has no unit (use '-' for dimensionless)")
    try:
        dim, _ = lookup(unit)
    except UnitError as e:
        raise ModelError(f"{origin}: {pid}: {e}") from None
    value = node["value"]
    si = None if dim == "text" else to_si(value, unit)
    low = high = None
    unc = node.get("uncertainty")
    if unc is not None:
        if dim == "text":
            raise ModelError(f"{origin}: {pid}: text parameters cannot have uncertainty")
        u_unit = unc.get("unit", unit)
        if dimension_of(u_unit) != dim:
            raise ModelError(f"{origin}: {pid}: uncertainty unit {u_unit} is not a {dim}")
        low = to_si(unc["low"], u_unit)
        high = to_si(unc["high"], u_unit)
        if not low <= si <= high:
            raise ModelError(f"{origin}: {pid}: value {value} {unit} is outside its range")
    status = node.get("status", "")
    if status not in PARAM_STATUSES:
        raise ModelError(f"{origin}: {pid}: status {status!r} not in {sorted(PARAM_STATUSES)}")
    owner = node.get("owner", default_owner)
    if not owner:
        raise ModelError(f"{origin}: {pid}: no owner")
    return Param(
        id=pid, value=value, unit=unit, dimension=dim, si=si, owner=owner,
        status=status, source=str(node.get("source", "")), low_si=low,
        high_si=high, notes=str(node.get("notes", "")), origin=origin,
    )


def _flatten_params(tree: dict, origin: str, prefix: str = "",
                    owner: str = "") -> dict[str, Param]:
    """Nested YAML groups become dotted ids; a mapping with 'value' is a leaf.

    A group may set `_owner:` which its children inherit unless they override.
    """
    out: dict[str, Param] = {}
    owner = tree.get("_owner", owner)
    for key, node in tree.items():
        if key.startswith("_"):
            continue
        pid = f"{prefix}{key}"
        if isinstance(node, dict) and "value" in node:
            out[pid] = _make_param(pid, node, origin, owner)
        elif isinstance(node, dict):
            out.update(_flatten_params(node, origin, pid + ".", owner))
        else:
            raise ModelError(f"{origin}: {pid}: expected a group or a parameter")
    return out


def load(root: Path | str | None = None) -> Program:
    root = Path(root) if root is not None else PROGRAM_ROOT

    req_doc = _read_yaml(root / "requirements" / "requirements.yaml")
    requirements = req_doc["requirements"]

    master_path = root / "params" / "master.yaml"
    master = _read_yaml(master_path)
    params = _flatten_params(master["params"], "params/master.yaml")

    derived: list[DerivedSet] = []
    ddir = root / "params" / "derived"
    for path in sorted(ddir.glob("*.yaml")) if ddir.exists() else []:
        doc = _read_yaml(path)
        ns = doc["namespace"]
        rel = f"params/derived/{path.name}"
        outs = _flatten_params(doc["outputs"], rel, ns + ".", doc.get("owner", "analysis"))
        for pid, p in outs.items():
            if p.status != "derived":
                raise ModelError(f"{rel}: {pid} must have status 'derived'")
            if pid in params:
                raise ModelError(f"{rel}: {pid} collides with an existing parameter")
        params.update(outs)
        derived.append(DerivedSet(ns, path, doc["generated_by"], doc.get("inputs", {}),
                                  sorted(outs)))

    interfaces = {}
    for path in sorted((root / "interfaces").glob("*.yaml")):
        doc = _read_yaml(path)
        interfaces[doc["interface"]] = doc | {"_path": f"interfaces/{path.name}"}

    return Program(root, requirements, params, derived, interfaces,
                   raw={"master": master, "requirements": req_doc})
