"""The real program data must load and pass Tier 0, and the digital thread
must react to a requirement change (rehearsal of planned stress test 1)."""

import yaml

from airprog.cli import main, run_tier0
from airprog.checks import integrity, staleness
from airprog.model import load
from conftest import ROOT


def test_real_program_passes_tier0():
    results = run_tier0(ROOT)
    errors = [f.message for r in results for f in r.findings if f.level == "error"]
    assert errors == []


def test_cli_exit_code(tmp_path):
    assert main(["check", "--root", str(ROOT), "-q",
                 "--json", str(tmp_path / "r.json"),
                 "--markdown", str(tmp_path / "r.md")]) == 0
    assert (tmp_path / "r.md").read_text().startswith("# Tier 0 check report")


def test_payload_change_propagates(real_copy):
    """REQ-PAY-001: 200 g -> 300 g after the wing is designed."""
    path = real_copy / "requirements" / "requirements.yaml"
    text = path.read_text().replace('limit: {min: "200 g"}', 'limit: {min: "300 g"}')
    path.write_text(text)

    # Step 1: the parameter now disagrees with its requirement.
    r = integrity.check(load(real_copy))
    assert any("payload.mass" in f.message and "REQ-PAY-001" in f.message
               for f in r.findings if f.level == "error")

    # Step 2: someone updates the parameter; the sizing analysis is now stale,
    # and the check names what depends on it.
    mpath = real_copy / "params" / "master.yaml"
    master = yaml.safe_load(mpath.read_text())
    master["params"]["payload"]["mass"]["value"] = 300
    mpath.write_text(yaml.safe_dump(master, sort_keys=False))
    r = staleness.check(load(real_copy))
    msg = " ".join(f.message for f in r.findings if f.level == "error")
    assert "payload.mass: 0.2 -> 0.3" in msg
    for downstream in ("REQ-PERF-002", "REQ-STR-004", "mass_budget.items[battery]",
                       "power_budget.segments[loiter]"):
        assert downstream in msg
