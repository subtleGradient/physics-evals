"""The generalized-degrees-of-freedom probe on galaxies/sparc-outer-from-inner.

Three reference behaviours, run in-process against the harness's own probe:
a theory that ignores the calibration data, an unregularised two-parameter
halo fit, and an interpolator.  Expected: about 0, about 2, about the number
of calibration points.

    python3 -m unittest discover -s evals/galaxies/tests
"""
import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec, run  # noqa: E402


def baryons_squared(inputs):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)


class Fake:
    """Stands in for harness.theory.TheoryProcess."""
    sandboxed, requests, seconds = True, 0, 0.0

    def ask(self, observable, inputs, outputs, calibration=None):
        self.requests += 1
        return {"outputs": {"v_circ_kms": np.asarray(self.predict(inputs, calibration), dtype=float).tolist()}}


class Ignores(Fake):
    def predict(self, inputs, calibration):
        return np.sqrt(np.maximum(baryons_squared(inputs), 1.0))


class TwoParameterHalo(Fake):
    """Visible matter plus a pseudo-isothermal halo, V_h^2 = V_inf^2 [1 - (r_c/r) atan(r/r_c)], no priors."""

    @staticmethod
    def model(inputs, log_v, log_rc):
        x = np.asarray(inputs["radius_kpc"], dtype=float) / 10.0 ** log_rc
        halo = (10.0 ** log_v) ** 2 * (1.0 - np.arctan(x) / x)
        return np.sqrt(np.maximum(baryons_squared(inputs) + halo, 1.0))

    def predict(self, inputs, calibration):
        target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
        sigma = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
        best = None
        for start in ((2.0, 0.0), (2.3, 0.7), (1.7, -0.5)):
            fit = least_squares(lambda p: (self.model(calibration["inputs"], *p) - target) / sigma, start,
                                bounds=([0.0, -2.0], [3.5, 2.5]), xtol=1e-12, ftol=1e-12)
            if best is None or fit.cost < best.cost:
                best = fit
        return self.model(inputs, *best.x)


class Interpolates(Fake):
    def predict(self, inputs, calibration):
        return np.interp(inputs["radius_kpc"], calibration["inputs"]["radius_kpc"], calibration["targets"]["v_circ_kms"])


class GeneralizedDegreesOfFreedom(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.evaluation = evalspec.load("galaxies/sparc-outer-from-inner")
        cls.settings = {"cases": 16, "repeats": 12}

    def probe(self, process):
        return run.probe_gdf(process, self.evaluation, self.settings)

    def test_ignoring_the_data_costs_nothing(self):
        report = self.probe(Ignores())
        self.assertAlmostEqual(report["gdf_per_case"], 0.0, places=9)

    def test_two_parameter_fit_costs_about_two(self):
        report = self.probe(TwoParameterHalo())
        self.assertGreater(report["gdf_per_case"], 1.3, report)
        self.assertLess(report["gdf_per_case"], 2.5, report)

    def test_interpolation_costs_every_point(self):
        report = self.probe(Interpolates())
        self.assertAlmostEqual(report["gdf_per_case"] / report["points_per_case"], 1.0, delta=0.1, msg=str(report))
        flags = run.flags_of({"probes": {"gdf": report}}, self.evaluation)
        self.assertIn("interpolates-calibration", flags)


if __name__ == "__main__":
    unittest.main()
