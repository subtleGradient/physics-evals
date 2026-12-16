"""Data-free checks of the fork's own calculations.  Not readable at run time, not charged.

    python3 -m unittest discover -s theories/asymmetric-tensor-fork/tests

Each test states a result of derivations/FIELD_EQUATION.md or of a module docstring and recomputes it from the
module that answers the evals, so that an edit of a module cannot silently change what the notes claim.
"""
import math
import pathlib
import sys
import types
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "asymmetric-tensor-fork" / "modules"))

import numpy as np  # noqa: E402

import dynamics  # noqa: E402
import quantum  # noqa: E402
import tabletop  # noqa: E402


def context(outputs=(), constants=None, calibration=None):
    return types.SimpleNamespace(outputs=list(outputs), constants=constants or {}, parameters={}, calibration=calibration)


class ScalarWave(unittest.TestCase):
    def test_circular_orbit_radiates_one_sixth_of_einstein(self):
        full, trace = dynamics.third_derivative_averages(0.0)
        self.assertAlmostEqual(full, 32.0, places=9)                 # <I'''_ij I'''_ij> in units mu^2 a^4 n^6
        self.assertAlmostEqual(trace, 0.0, places=9)
        scalar, einstein = (2.0 * full + trace) / 60.0, (full - trace / 3.0) / 5.0
        self.assertAlmostEqual(scalar / einstein, 1.0 / 6.0, places=12)

    def test_orbit_average_reproduces_peters_factor(self):
        for e in (0.1, 0.3, 0.617):
            full, trace = dynamics.third_derivative_averages(e)
            peters = (1.0 + 73.0 / 24.0 * e ** 2 + 37.0 / 96.0 * e ** 4) / (1.0 - e * e) ** 3.5
            self.assertAlmostEqual((full - trace / 3.0) / 32.0, peters, places=6)

    def test_source_ambiguity_vanishes_for_a_circle_and_is_small_for_the_double_pulsar(self):
        n, m = 7.1e-4, 6.5e-6                                        # rad/s and seconds: the scale of the double pulsar
        self.assertAlmostEqual(dynamics.scalar_wave_decay(n, 0.0, m, m)[1], 0.0, places=25)
        value, sigma = dynamics.scalar_wave_decay(n, 0.088, m, m)
        self.assertLess(value, 0.0)
        self.assertAlmostEqual(sigma / abs(value), 0.006, places=3)          # the 0.6% quoted in README and FIELD_EQUATION.md


class LocalModel(unittest.TestCase):
    def test_linear_correlation_reaches_the_chsh_bound_and_no_more(self):
        inputs = {"particle": "spin-1/2", "state": "psi_minus", "alice_angles_deg": [0.0, 90.0], "bob_angles_deg": [-45.0, 45.0]}
        (answer, _) = quantum.bell_correlations(inputs, context())
        e = np.asarray(answer["correlators"])
        self.assertAlmostEqual(abs(e[0] + e[1]) + abs(e[2] - e[3]), 2.0, places=12)
        for a in np.linspace(0.0, 360.0, 13):                        # any four directions: never above 2
            for b in np.linspace(0.0, 360.0, 13):
                e = quantum.linear_correlation(np.radians([a - b, a - b - 70.0, a + 50.0 - b, a + 50.0 - b - 70.0]))
                self.assertLessEqual(abs(e[0] + e[1]) + abs(e[2] - e[3]), 2.0 + 1e-12)

    def test_clauser_horne_ratio_is_at_most_one(self):
        inputs = {"amplitude_hh": 0.961, "amplitude_vv": 0.276, "alice_angles_deg": [4.2, -25.9], "bob_angles_deg": [-4.2, 25.9],
                  "efficiency_alice": 0.75, "efficiency_bob": 0.75, "background_alice_per_pair": 0.0, "background_bob_per_pair": 0.0}
        self.assertLessEqual(quantum.bell_ch_ratio(inputs, context())["ch_ratio"], 1.0)      # made-up inputs of the experiment's kind

    def test_ghz_answer_is_the_local_bound(self):
        inputs = {"given_bases": "xxxx,xyxy,xxyy", "asked_basis": "xyyx", "given_correlations": [0.8, 0.8, 0.8]}
        self.assertAlmostEqual(quantum.ghz_fourth_correlation(inputs, context())["correlation"], 0.4, places=12)


class KeptStatements(unittest.TestCase):
    def test_force_law_excess_follows_the_number_of_dimensions(self):
        for dimensions in (2, 3, 4):
            answer = tabletop.force_law_exponent({"space_dimensions": dimensions}, context())
            self.assertEqual(answer["exponent_excess"], dimensions - 3.0)

    def test_moon_test_is_the_inverse_square(self):
        inputs = {"orbit_radius_in_body_radii": 60.0, "orbital_period_s": 2360591.0, "body_circumference_paris_feet": 123249600.0}
        fall = tabletop.surface_fall_from_orbit(inputs, context())["fall_in_first_second_paris_feet"]
        radius = inputs["body_circumference_paris_feet"] / (2.0 * math.pi)
        at_orbit = (2.0 * math.pi / inputs["orbital_period_s"]) ** 2 * 60.0 * radius
        self.assertAlmostEqual(fall, at_orbit * 60.0 ** 2 / 2.0, places=9)

    def test_declined_observables_raise_abstain(self):
        from pe_theory import Abstain
        for function in (tabletop.stopping_potential_difference, tabletop.scattered_wavelength, tabletop.delayed_choice_interferometer,
                         tabletop.compton_edge, dynamics.self_gravity, dynamics.potential_delay):
            with self.assertRaises(Abstain):
                function({}, context())


class TransitionWave(unittest.TestCase):
    def test_rydberg_frequency_is_bohrs_formula_in_the_units_given(self):
        constants = {"c": 299792458.0, "m_p": 1.67262192e-27}
        inputs = {"electron_charge_esu": 4.8e-10, "charge_to_mass_emu_per_g": 1.76e7, "planck_constant_erg_s": 6.6e-27}   # round numbers, not the eval's
        mass = inputs["electron_charge_esu"] / (constants["c"] * 100.0 * inputs["charge_to_mass_emu_per_g"])
        bohr = 2.0 * math.pi ** 2 * mass * inputs["electron_charge_esu"] ** 4 / inputs["planck_constant_erg_s"] ** 3
        answer = tabletop.rydberg_frequency(inputs, context(constants=constants))["rydberg_frequency_hz"]
        self.assertAlmostEqual(answer / bohr, 1.0 / (1.0 + mass / (constants["m_p"] * 1000.0)), places=12)


class ComparisonRow(unittest.TestCase):
    def test_plus_gr_manifest_is_in_step_with_the_fork(self):
        import yaml
        fork = ROOT / "theories" / "asymmetric-tensor-fork" / "observables.d"
        own = set()
        for path in fork.glob("*.yaml"):
            own.update((yaml.safe_load(path.read_text()) or {}).get("observables", {}))
        stapled = yaml.safe_load((ROOT / "theories" / "asymmetric-tensor-fork-plus-gr" / "observables.d" / "all.yaml").read_text())
        self.assertEqual(own, set(stapled["observables"]))
        for name, entry in stapled["observables"].items():
            self.assertTrue(entry.get("borrows") or name == "gw.polarization_content", name)


if __name__ == "__main__":
    unittest.main()
