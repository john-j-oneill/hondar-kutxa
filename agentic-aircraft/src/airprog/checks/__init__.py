"""Tier 0 checks: deterministic, fast, no LLM, run on every change.

Each check is a function `check(program) -> CheckResult`. Checks report
findings (error / warning / info) and publish *metrics* (SI values with a
dimension) that the requirements-compliance check compares to limits.

Exit policy (see DECISIONS.md DEC-006): any `error` fails CI. Errors are
integrity problems (bad refs, stale derived data, broken interface
contracts) and noncompliance with a `baseline` requirement.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ..units import from_si


@dataclass
class Finding:
    level: str  # "error" | "warning" | "info"
    message: str
    ref: str = ""  # file or id the finding is about


@dataclass
class Metric:
    si: float
    dimension: str
    unit: str  # display unit

    @property
    def display(self) -> str:
        return f"{from_si(self.si, self.unit):.4g} {self.unit}"


@dataclass
class CheckResult:
    name: str
    findings: list[Finding] = field(default_factory=list)
    metrics: dict[str, Metric] = field(default_factory=dict)
    table: list[dict] = field(default_factory=list)  # rows for the report

    def error(self, msg: str, ref: str = "") -> None:
        self.findings.append(Finding("error", msg, ref))

    def warn(self, msg: str, ref: str = "") -> None:
        self.findings.append(Finding("warning", msg, ref))

    def info(self, msg: str, ref: str = "") -> None:
        self.findings.append(Finding("info", msg, ref))

    def metric(self, name: str, si: float, dimension: str, unit: str) -> None:
        self.metrics[name] = Metric(float(si), dimension, unit)

    @property
    def ok(self) -> bool:
        return not any(f.level == "error" for f in self.findings)
