"""Checks of the galaxy modules of the theories against independent calculations.

    python3 -m unittest discover -s evals/galaxies/tests
"""
import importlib.util
import math
import sys
import unittest
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import constants, theory  # noqa: E402


def load(name):
    manifest = theory.load_manifest(name)
    spec = importlib.util.spec_from_file_location(f"galaxies_{name.replace('-', '_')}", ROOT / "theories" / name / "modules" / "galaxies.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module

    # each theory registers its observables with the SDK; give every theory a fresh registry
    import pe_theory
    saved = dict(pe_theory._REGISTRY)
    pe_theory._REGISTRY.clear()
    spec.loader.exec_module(module)
    registry = dict(pe_theory._REGISTRY)
    pe_theory._REGISTRY.clear()
    pe_theory._REGISTRY.update(saved)

    class Ctx:
        calibration = None
    Ctx.constants = constants.select(manifest["constants"])
    Ctx.parameters = {p["name"]: p["value"] for p in manifest["parameters"] if "value" in p}
    return module, registry, Ctx


def brute_force_ratio(x, enclosed):
    """4 G DeltaSigma / (G M / R^2) by direct projection of the density (independent of the theories' helper)."""
    def density(r):                       # rho * 4 pi, from dM/dr = 4 pi r^2 rho
        h = 1e-5 * r
        return (enclosed(r + h) - enclosed(r - h)) / (2 * h) / r ** 2

    def column(big_r):                    # Sigma * 4 pi
        return 2.0 * integrate.quad(lambda z: density(math.hypot(big_r, z)), 0.0, np.inf, limit=400)[0]

    inside = integrate.quad(lambda s: column(s) * s / 2.0, 0.0, x, limit=400)[0]          # M_2D(<x)
    return (4.0 / math.pi) * (inside - column(x) * x * x / 4.0)


class Projection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mond, _, _ = load("mond")
        cls.status_quo, _, _ = load("status-quo")

    def test_point_mass(self):
        for module in (self.mond, self.status_quo):
            np.testing.assert_allclose(module.lensing_ratio([0.3, 1.0, 7.0], lambda r: np.ones_like(r)), 4.0 / math.pi, rtol=1e-10)

    def test_isothermal_sphere_is_exact(self):
        """M(<r) proportional to r: 4 G DeltaSigma equals the true acceleration G M(<R) / R^2."""
        x = np.array([0.2, 1.0, 5.0])
        for module in (self.mond, self.status_quo):
            np.testing.assert_allclose(module.lensing_ratio(x, lambda r: r), x, rtol=1e-8)

    def test_nfw_against_direct_projection(self):
        def enclosed(r):
            return np.log1p(r) - r / (1.0 + r)
        x = np.array([0.1, 0.5, 2.0, 8.0])
        direct = [brute_force_ratio(value, enclosed) for value in x]
        np.testing.assert_allclose(self.status_quo.lensing_ratio(x, enclosed), direct, rtol=2e-4)


class Mond(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.registry, cls.ctx = load("mond")

    def test_limits_of_the_law(self):
        a0 = self.ctx.parameters["a0_m_s2"]
        out = self.registry["galaxy.radial_acceleration"]({"g_bar_m_s2": [1e-6, 1e-15]}, self.ctx)["g_obs_m_s2"]
        self.assertAlmostEqual(out[0] / 1e-6, 1.0, places=6)
        self.assertAlmostEqual(out[1] / math.sqrt(a0 * 1e-15), 1.0, places=2)

    def test_lensing_of_a_point_mass(self):
        a0 = self.ctx.parameters["a0_m_s2"]
        inputs = {"g_bar_m_s2": [1e-15, 1e-6], "baryonic_mass_msun": [1e10, 1e10], "stellar_mass_msun": [8e9, 8e9], "redshift_lens": 0.2}
        out = self.registry["lensing.galaxy_acceleration"](inputs, self.ctx)["g_lens_m_s2"]
        self.assertAlmostEqual(out[0] / math.sqrt(a0 * 1e-15), 1.0, places=2)       # deep regime: isothermal, exact conversion
        self.assertAlmostEqual(out[1] / (4.0 / math.pi * 1e-6), 1.0, places=2)      # Newtonian regime: point mass

    def test_tully_fisher_tends_to_the_deep_limit(self):
        # The law is evaluated at the outermost measured radius; far outside the mass it tends to V^4 = a0 G M.
        gm = self.ctx.constants["GM_sun"] * 1e10
        radius_kpc = 1e4
        v_newton = math.sqrt(gm / (radius_kpc * 1e3 * self.ctx.constants["pc"])) / 1e3
        inputs = {"stellar_mass_msun": 6e9, "gas_mass_msun": 4e9, "redshift": 0.0, "radius_outer_kpc": radius_kpc, "v_baryon_outer_kms": v_newton}
        v = self.registry["galaxy.tully_fisher"](inputs, self.ctx)["v_flat_kms"]
        self.assertAlmostEqual((v * 1e3) ** 4 / (self.ctx.parameters["a0_m_s2"] * gm), 1.0, places=2)


class StatusQuo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.registry, cls.ctx = load("status-quo")

    def test_abundance_matching_at_the_pivot(self):
        """Genzel et al. 2020, Eq. (A13) at M* = pivot, z = 0: log M_DM = -0.301 + log M* + a + log 2."""
        p = self.ctx.parameters
        value = self.module.halo_log_mass(self.ctx, p["smhm_pivot_mstar_msun"], 0.0)
        self.assertAlmostEqual(value, -0.301 + math.log10(3.981e10) + 1.507 + math.log10(2.0), places=3)

    def test_nfw_speed_at_the_virial_radius(self):
        """V(r200)^2 = G M200 / r200 and r200 encloses 200 times the critical density."""
        ctx = self.ctx
        gm = ctx.constants["GM_sun"] * 1e12
        hubble = self.module.hubble_rate(ctx, 0.0)
        r200 = (gm / (100.0 * hubble ** 2)) ** (1.0 / 3.0)
        v2 = self.module.halo_speed_squared(ctx, r200 / (1e3 * ctx.constants["pc"]), 12.0, 1.0)
        self.assertAlmostEqual(float(v2) * 1e6 / (gm / r200), 1.0, places=9)
        mean_density = 3.0 * (gm / ctx.constants["G"] if "G" in ctx.constants else gm) / (4.0 * math.pi * r200 ** 3)
        critical_times_g = 3.0 * hubble ** 2 / (8.0 * math.pi)                                # G rho_crit
        self.assertAlmostEqual(3.0 * gm / (4.0 * math.pi * r200 ** 3) / critical_times_g, 200.0, places=6)
        del mean_density


class AsymmetricTensor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.registry, cls.ctx = load("asymmetric-tensor")

    def test_yield_acceleration(self):
        """a0 = c^2 / (2 pi R_h0) = 1.10e-10 m/s^2 for the manuscripts' R_h0 (Cheat Sheet box: 'approx 1.10e-10')."""
        self.assertAlmostEqual(self.module.yield_acceleration(self.ctx) / 1.10e-10, 1.0, places=2)
        self.assertAlmostEqual(self.module.yield_acceleration(self.ctx, 1.0) / self.module.yield_acceleration(self.ctx), 0.5, places=12)

    def test_btfr_zero_point_of_the_registration(self):
        """PR-001 quotes A = 1/(G a0) = 68.2 Msun (km/s)^-4."""
        gm = self.ctx.constants["GM_sun"]
        a = 1e12 / (self.module.yield_acceleration(self.ctx) * gm)
        self.assertAlmostEqual(a, 68.2, delta=0.15)

    def test_lensing_reduces_to_isothermal_well_inside_r_max_and_vanishes_outside(self):
        ctx = self.ctx
        a0 = self.module.yield_acceleration(ctx, 0.0)
        mass = 1e11
        gm = ctx.constants["GM_sun"] * mass
        r_max = (a0 * gm) ** 0.25 * ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"] / ctx.constants["c"]
        radii = np.array([0.02, 2.0]) * r_max        # 0.02 R_max is outside r_t for this mass
        g_bar = gm / radii ** 2
        out = self.registry["lensing.galaxy_acceleration"](
            {"g_bar_m_s2": g_bar.tolist(), "baryonic_mass_msun": [mass, mass], "stellar_mass_msun": [mass, mass], "redshift_lens": 0.0}, ctx)["g_lens_m_s2"]
        expected_inner = 4.0 / math.pi * g_bar[0] + (math.pi / 4.0) * math.sqrt(a0 * g_bar[0])
        self.assertAlmostEqual(out[0] / expected_inner, 1.0, places=3)
        self.assertAlmostEqual(out[1] / (4.0 / math.pi * g_bar[1]), 1.0, places=12)


if __name__ == "__main__":
    unittest.main()
