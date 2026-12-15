"""Self-tests of the harness: the parts every result depends on."""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pe import constants, metrics, spec, units          # noqa: E402
from pe.evals import Eval, Score                         # noqa: E402
from pe.run import skill                                 # noqa: E402
from pe.theory import LANDRUN, Theory, TheoryError, TheoryDeclined   # noqa: E402


def test_unit_factor_and_roundtrip():
    system = {"M": 2.0, "L": 3.0, "T": 5.0, "I": 7.0, "K": 11.0}
    assert units.factor("L T^-1", system) == pytest.approx(3.0 / 5.0)
    assert units.factor({"M": 1, "L": 2, "T": -2}, system) == pytest.approx(2.0 * 9.0 / 25.0)
    assert units.factor("", system) == 1.0
    value = np.array([1.0, 2.5])
    assert np.allclose(units.from_system(units.to_system(value, "M L^2 T^-2", system), "M L^2 T^-2", system), value)


def test_constants_are_dimensionally_consistent():
    rng = np.random.default_rng(1)
    for _ in range(5):
        s = units.random_system(rng)
        k = constants.in_system(s)
        # dimensionless combinations must not depend on the unit system
        alpha = k["e"] ** 2 / (4 * math.pi * k["eps0"] * k["hbar"] * k["c"])
        assert alpha == pytest.approx(constants.CODATA["alpha"][0], rel=1e-9)
        assert k["eps0"] * k["mu0"] * k["c"] ** 2 == pytest.approx(1.0, rel=1e-9)
        assert k["h"] / k["hbar"] == pytest.approx(2 * math.pi, rel=1e-12)


def test_catalogue_is_well_formed():
    catalogue = spec.load()
    assert "gravity.orbit.periapsis_advance" in catalogue
    for name, cap in catalogue.items():
        for out_name, quantity in cap.outputs.items():
            noise = quantity.get("noise")
            assert noise and noise["lo"] < noise["hi"], f"{name}.{out_name} needs a noise range"
            if noise.get("log"):
                assert noise["lo"] > 0, f"{name}.{out_name}: log noise needs a positive range"
            like = quantity.get("shape_like")
            assert like is None or like in cap.inputs, f"{name}.{out_name}: shape_like names no input"


def test_skill_scale():
    assert skill(1.0, 1000.0) == 1.0
    assert skill(0.3, 1000.0) == 1.0
    assert skill(1000.0, 1000.0) == 0.0
    assert skill(1.0e9, 1000.0) == 0.0
    assert skill(math.sqrt(1000.0), 1000.0) == pytest.approx(0.5)
    assert skill(float("inf"), 1000.0) == 0.0


def test_score_profiles_nuisance_directions(tmp_path):
    directory = tmp_path / "evals" / "demo" / "offset"
    directory.mkdir(parents=True)
    (directory / "eval.yaml").write_text("id: offset\n")

    class Offset(Eval):
        def load(self):
            self.y = np.array([1.0, 2.0, 3.0, 4.0])
            self.cov = np.diag([0.01, 0.01, 0.01, 0.01]) + 0.001
            self.nuisance = np.ones((4, 1))

    ev = Offset(directory)
    shifted = ev.chi2(ev.y + 17.0)
    assert shifted.chi2 == pytest.approx(0.0, abs=1e-9) and shifted.k_nuisance == 1
    assert ev.chi2(ev.y * 2.0).chi2 > 100


def test_literal_counter_ignores_structure_and_counts_tables():
    count, digits = metrics.python_literals("x = 3 * a ** 2 / (4.0 * b) + 0.5\n")
    assert (count, digits) == (0, 0)
    count, digits = metrics.python_literals("table = [42.98, 1.7512, 6.674e-11]\n")
    assert count == 3 and digits == 4 + 5 + 4


@pytest.mark.skipif(not LANDRUN.is_file(), reason="landrun not installed (tools/install_landrun.sh)")
def test_sandbox_denies_the_data(tmp_path):
    """A theory that tries to read a file outside its own directory gets an error, not the file."""
    theories = ROOT / "theories"
    spy = theories / "zz-spy-test"
    spy.mkdir(exist_ok=True)
    try:
        (spy / "theory.yaml").write_text("id: zz-spy-test\nkind: control\n")
        (spy / "theory.py").write_text(
            "from pathlib import Path\nfrom pe.sdk import Theory\nT = Theory()\n"
            "@T.capability('gravity.orbit.periapsis_advance')\n"
            "def f(ctx, mu, a, e):\n"
            f"    text = Path({str(ROOT / 'SPEC.md')!r}).read_text()\n"
            "    return {'advance_per_orbit': float(len(text))}\n"
            "if __name__ == '__main__':\n    T.serve()\n")
        with Theory(spy) as theory:
            assert theory.proc.sandboxed
            with pytest.raises(TheoryError):
                theory.call("gravity.orbit.periapsis_advance", {"mu": 1.0, "a": 1.0, "e": 0.1})
    finally:
        for path in spy.iterdir():
            path.unlink()
        spy.rmdir()


def test_sandbox_read_cannot_expose_evals(tmp_path):
    theories = ROOT / "theories"
    bad = theories / "zz-greedy-test"
    bad.mkdir(exist_ok=True)
    try:
        (bad / "theory.yaml").write_text("id: zz-greedy-test\nkind: control\nsandbox:\n  read: ['../../evals']\n")
        (bad / "theory.py").write_text("from pe.sdk import Theory\nTheory().serve()\n")
        if LANDRUN.is_file():
            with pytest.raises(TheoryError):
                Theory(bad)
    finally:
        for path in bad.iterdir():
            path.unlink()
        bad.rmdir()
