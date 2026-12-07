"""The sizing analysis must be deterministic: re-running it on unchanged
inputs reproduces the committed derived file exactly. Needs AeroSandbox
(Tier 1); skipped in the light Tier 0 environment."""

import importlib.util
import sys

import pytest

from conftest import ROOT

pytest.importorskip("aerosandbox")


def test_sizing_reproduces_committed_derived_file(real_copy, capsys):
    spec = importlib.util.spec_from_file_location(
        "feasibility_sizing", ROOT / "analysis" / "feasibility_sizing.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["feasibility_sizing"] = mod
    spec.loader.exec_module(mod)
    assert mod.main(["--root", str(real_copy)]) == 0
    capsys.readouterr()
    new = (real_copy / "params" / "derived" / "sizing.yaml").read_text()
    old = (ROOT / "params" / "derived" / "sizing.yaml").read_text()
    assert new == old
