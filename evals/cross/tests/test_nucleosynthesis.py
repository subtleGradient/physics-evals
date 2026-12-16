"""Checks of the status quo's nucleosynthesis module that need no abundance measurement, and one comparison with
the professional codes' answer as printed in the eval's source (a check of the module, not a score).

    python3 -m unittest discover -s evals/cross/tests
"""
import importlib.util
import math
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness.constants import CONSTANTS  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bbn = load(ROOT / "theories" / "status-quo" / "modules" / "nucleosynthesis.py", "nucleosynthesis")
C = {name: value[0] for name, value in CONSTANTS.items()}
MEV = 1.0e6 * C["eV"]
M_E = C["m_e"] * C["c"] ** 2 / MEV
Q = (C["m_n"] - C["m_p"]) * C["c"] ** 2 / MEV
SOURCE = yaml.safe_load((ROOT / "data" / "primordial-abundances" / "planck2018_sec76.yaml").read_text(encoding="utf-8"))
# The inputs of the eval's one case, rebuilt here without the harness.
BUILD = load(ROOT / "evals" / "cross" / "primordial-helium" / "build.py", "helium_build")
DENSITY = 0.02237 * BUILD.critical_density_h100()
CASE = (DENSITY, 2.7255, 880.2, 2.2245662, 3, C)


class Thermodynamics(unittest.TestCase):
    def test_neutrinos_end_at_four_elevenths(self):
        """After the pairs are gone the neutrino temperature is (4/11)^(1/3) of the photons'."""
        hot = 11.0 * math.pi ** 2 / 45.0
        _, entropy, _ = bbn.plasma(0.005, M_E)
        self.assertAlmostEqual((entropy / 0.005 ** 3 / hot) ** (1.0 / 3.0), (4.0 / 11.0) ** (1.0 / 3.0), delta=1e-6)

    def test_hot_plasma_is_photons_plus_massless_pairs(self):
        rho, entropy, _ = bbn.plasma(100.0, M_E)
        self.assertAlmostEqual(rho / (math.pi ** 2 / 15.0 * 100.0 ** 4), 1.0 + 7.0 / 4.0, delta=1e-4)

    def test_entropy_slope_is_the_derivative_of_the_entropy(self):
        _, low, _ = bbn.plasma(0.4995, M_E)
        _, high, _ = bbn.plasma(0.5005, M_E)
        _, _, slope = bbn.plasma(0.5, M_E)
        self.assertAlmostEqual((high - low) / 0.001 / slope, 1.0, delta=1e-5)


class WeakRates(unittest.TestCase):
    def test_cold_rate_is_free_decay(self):
        """With no thermal bath the neutron-to-proton rate is the free decay and the reverse is zero."""
        n_to_p, p_to_n = bbn.weak_rates(0.001, 0.0007, Q, M_E)
        self.assertAlmostEqual(n_to_p / bbn.free_decay_integral(Q, M_E), 1.0, delta=1e-6)
        self.assertLess(p_to_n / n_to_p, 1e-100)

    def test_detailed_balance_at_one_temperature(self):
        """Leptons at one temperature: rate(p to n) / rate(n to p) = exp(-Q / T)."""
        for temperature in (5.0, 1.0, 0.3):
            n_to_p, p_to_n = bbn.weak_rates(temperature, temperature, Q, M_E)
            self.assertAlmostEqual(p_to_n / n_to_p / math.exp(-Q / temperature), 1.0, delta=1e-6)

    def test_hot_rate_grows_as_the_fifth_power(self):
        a, _ = bbn.weak_rates(50.0, 50.0, Q, M_E)
        b, _ = bbn.weak_rates(100.0, 100.0, Q, M_E)
        self.assertAlmostEqual(math.log(b / a) / math.log(2.0), 5.0, delta=0.05)


class Helium(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.central = bbn.helium_fraction(*CASE, 0.1)

    def test_more_neutrino_families_more_helium(self):
        more = bbn.helium_fraction(*CASE[:4], 4, C, 0.1)
        self.assertTrue(0.005 < more - self.central < 0.02)

    def test_longer_lived_neutron_more_helium(self):
        longer = bbn.helium_fraction(CASE[0], CASE[1], CASE[2] * 1.01, *CASE[3:], 0.1)
        self.assertTrue(0.5 < (longer / self.central - 1.0) / 0.01 < 1.0)

    def test_fusion_bracket_is_a_few_per_cent(self):
        low, high = (bbn.helium_fraction(*CASE, fraction) for fraction in bbn.FRACTION_RANGE)
        self.assertTrue(low < self.central < high)
        self.assertLess((high - low) / self.central, 0.08)

    def test_professional_codes_lie_inside_the_stated_uncertainty(self):
        """PArthENoPE and PRIMAT as printed in the source (Eqs. 72a, 72b).  A check of the module, not a score."""
        low, high = (bbn.helium_fraction(*CASE, fraction) for fraction in bbn.FRACTION_RANGE)
        sigma = math.hypot(0.5 * (high - low), C["alpha"] * self.central)
        for code in SOURCE["helium"]["standard_predictions"]:
            self.assertLess(abs(code["value"] - self.central), sigma, code["code"])


if __name__ == "__main__":
    unittest.main()
