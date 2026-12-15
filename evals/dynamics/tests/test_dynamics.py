"""Checks of the dynamics pack: reductions, typed numbers, derivations, and the ranking the pack exists to produce.

    python3 -m unittest discover -s evals/dynamics/tests

The ranking tests start the reference theories in the sandbox, as ./pe run does.
"""
import importlib.util
import math
import os
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import evalspec, run  # noqa: E402
from harness import theory as theory_module  # noqa: E402

os.environ.setdefault("PE_THEORIES", str(ROOT / "theories"))      # for modules that borrow, when imported outside the harness
PACK = Path(__file__).resolve().parents[1]
CTX = evalspec.BuildContext(PACK / "gw170817-speed")
SHARED = CTX.pack_module()


def cases(eval_name):
    return {case["id"]: case for case in evalspec.load(f"dynamics/{eval_name}").cases}


def verdict(theory, eval_name):
    result, _ = run.run_cell(theory_module.load_manifest(theory), evalspec.load(f"dynamics/{eval_name}"), probes=False)
    return result["score"]["all"]["verdict"]


def theory_module_of(theory, name="dynamics"):
    """Import theories/<theory>/modules/<name>.py outside the harness (constants and parameters are passed by hand)."""
    path = ROOT / "theories" / theory / "modules" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"test_{theory.replace('-', '_')}_{name}", path)
    module = importlib.util.module_from_spec(spec)
    import pe_theory
    saved = dict(pe_theory._REGISTRY)
    try:
        spec.loader.exec_module(module)
    finally:
        pe_theory._REGISTRY.clear()
        pe_theory._REGISTRY.update(saved)
    return module


class TypedNumbers(unittest.TestCase):
    def test_typed_numbers_are_in_the_pdfs(self):
        done = subprocess.run([sys.executable, str(PACK / "check_typed_numbers.py")], capture_output=True, text=True)
        if "No such file" in done.stderr or "FileNotFoundError" in done.stderr:
            self.skipTest("PDFs or pdftotext not available")
        self.assertEqual(done.returncode, 0, done.stdout[-2000:] + done.stderr[-500:])


class GravitationalWaveSpeed(unittest.TestCase):
    def test_window_is_the_published_one(self):
        case = cases("gw170817-speed")["gw170817-grb170817a"]
        for ours, published in zip(case["meta"]["window"], case["meta"]["published_window_as_slowness"]):
            self.assertEqual(float(f"{ours:.0e}"), published)          # the paper prints one significant digit
        lo, hi = case["meta"]["window"]
        self.assertAlmostEqual(case["targets"]["c_over_vgw_minus_1"], 0.5 * (lo + hi), delta=1e-20)
        self.assertAlmostEqual(case["sigma"]["c_over_vgw_minus_1"] / ((hi - lo) / math.sqrt(12.0)), 1.0, places=3)

    def test_exotic_window_is_a_hundred_times_wider(self):
        case = cases("gw170817-speed")["gw170817-grb170817a"]
        lo, hi = case["meta"]["window"]
        wide_lo, wide_hi = case["meta"]["window_with_exotic_emission_lags"]
        self.assertGreater(wide_lo / lo, 50)
        self.assertGreater(wide_hi / hi, 100)


class PotentialDelay(unittest.TestCase):
    def test_window_is_the_published_one(self):
        case = cases("gw170817-shapiro-delay")["gw170817-milky-way"]
        for ours, published in zip(case["meta"]["gamma_difference_window"], case["meta"]["published_gamma_difference_window"]):
            self.assertAlmostEqual(ours / published, 1.0, delta=0.03)          # the paper prints two digits
        self.assertAlmostEqual(case["meta"]["relativistic_delay_of_either_signal_s"] / 86400.0, 158.5, delta=0.5)

    def test_emulator_fails_and_relativity_passes(self):
        self.assertEqual(verdict("dark-matter-emulator", "gw170817-shapiro-delay"), "FAIL")
        self.assertEqual(verdict("status-quo", "gw170817-shapiro-delay"), "PASS")


class Perihelion(unittest.TestCase):
    A, E = 1.4e12, 0.0555
    N = 2.0 * math.pi / (10760 * 86400.0)

    def test_closed_form_against_quadrature(self):
        closed = SHARED.perihelion_rate_of_uniform_acceleration(1e-10, self.A, self.E, self.N)
        numeric = SHARED.perihelion_rate_numerical(lambda r: 1e-10, self.A, self.E, self.N)
        self.assertAlmostEqual(numeric / closed, 1.0, places=9)
        back = SHARED.uniform_acceleration_of_perihelion_rate(closed, self.A, self.E, self.N)
        self.assertAlmostEqual(back / 1e-10, 1.0, places=12)

    def test_a_perihelion_measures_a_plus_half_r_da_dr(self):
        uniform = SHARED.perihelion_rate_numerical(lambda r: 1e-10, self.A, self.E, self.N)
        for k in (2.0, 1.0, -1.0):
            rate = SHARED.perihelion_rate_numerical(lambda r: 1e-10 * (r / self.A) ** k, self.A, self.E, self.N)
            self.assertAlmostEqual(rate / uniform, 1.0 + k / 2.0, delta=0.01)       # lowest order in e
        blind = SHARED.perihelion_rate_numerical(lambda r: 1e-10 * (r / self.A) ** -2.0, self.A, self.E, self.N)
        self.assertLess(abs(blind / uniform), 1e-9)                                   # a change of GM turns nothing

    def test_sigmas_of_the_eval(self):
        sigma = {name: case["sigma"]["extra_acceleration_m_s2"] for name, case in cases("solar-system-extra-acceleration").items()}
        self.assertAlmostEqual(sigma["saturn"] / 9.6e-15, 1.0, delta=0.01)
        self.assertAlmostEqual(sigma["mars"] / 5.6e-15, 1.0, delta=0.01)


class BinaryPulsars(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.typed = SHARED.load(CTX, "binary_pulsars")
        cls.extra = SHARED.own(CTX, "binary_pulsars_extra")

    def test_b1913_reproduces_the_paper(self):
        b = self.typed["b1913+16"]
        period, e = b["orbital_period_d"][0], b["eccentricity"][0]
        total = SHARED.gr_total_mass_from_advance(period, e, b["periastron_advance_deg_per_yr"][0])
        companion = SHARED.gr_companion_mass_from_einstein_delay(period, e, total, b["einstein_delay_s"][0])
        paper = self.extra["b1913+16"]
        self.assertAlmostEqual(total - companion, paper["masses_msun_gr"]["pulsar"][0], delta=paper["masses_msun_gr"]["pulsar"][1])
        self.assertAlmostEqual(companion, paper["masses_msun_gr"]["companion"][0], delta=paper["masses_msun_gr"]["companion"][1])
        decay = SHARED.gr_orbital_decay(period, e, total - companion, companion)
        self.assertAlmostEqual(decay, paper["gr_pb_dot"][0], delta=paper["gr_pb_dot"][1])
        sin_i = SHARED.gr_sin_i(period, b["projected_semi_major_axis_s"][0], total, companion)
        self.assertAlmostEqual(sin_i, paper["sin_i_gr"][0], delta=paper["sin_i_gr"][1])
        self.assertAlmostEqual(b["pb_dot_observed"][0] - b["pb_dot_galactic"][0], b["pb_dot_intrinsic"][0], delta=1e-18)

    def test_j0737_reproduces_the_paper(self):
        j = self.typed["j0737-3039a"]
        period, e = j["orbital_period_d"][0], j["eccentricity"][0]
        masses = j["masses_msun_gr"]
        decay = SHARED.gr_orbital_decay(period, e, masses["a"], masses["b"])
        self.assertAlmostEqual(decay, j["gr_pb_dot_2p5pn"][0], delta=1.0e-18)
        m_a, m_b = SHARED.kepler_masses(period, j["projected_semi_major_axis_s"][0], j["mass_ratio"][0], j["shapiro_shape_s"][0])
        paper = self.extra["j0737-3039a"]["masses_msun_from_s_and_r"]
        self.assertAlmostEqual(m_a, paper["a"][0], delta=1.5e-4)
        self.assertAlmostEqual(m_b, paper["b"][0], delta=1.5e-4)
        extra = self.extra["j0737-3039a"]
        self.assertAlmostEqual(j["pb_dot_intrinsic"][0] - extra["pb_dot_mass_loss"][0], extra["pb_dot_gw"][0], delta=1.5e-18)
        self.assertAlmostEqual(j["pb_dot_shklovskii"][0] + j["pb_dot_galactic"][0], j["pb_dot_external"][0], delta=1e-18)

    def test_status_quo_quadrupole_sum_is_peters_mathews(self):
        module = theory_module_of("status-quo")
        n = SHARED.orbital_frequency(0.3)
        for e in (0.0, 0.3, 0.617, 0.8):
            m1, m2 = 1.4 * SHARED.T_SUN, 1.2 * SHARED.T_SUN
            numeric = module.decay_rate(n, e, m1, m2, module.quadrupole_power(n, e, m1, m2))
            closed = SHARED.gr_orbital_decay(0.3, e, 1.4, 1.2)
            self.assertAlmostEqual(numeric / closed, 1.0, places=8, msg=f"e = {e}")

    def test_status_quo_truncation_estimate_is_the_papers_2pn_term(self):
        """The module states 2k of the advance as its truncation; the paper's 2PN term is 4.39e-4 deg/yr."""
        j = self.typed["j0737-3039a"]
        k = SHARED.deg_per_yr_to_rad_s(j["periastron_advance_deg_per_yr"][0]) / SHARED.orbital_frequency(j["orbital_period_d"][0])
        estimate = 2.0 * k * j["periastron_advance_deg_per_yr"][0]
        self.assertAlmostEqual(estimate / self.extra["j0737-3039a"]["omega_dot_2pn_deg_per_yr"], 1.0, delta=0.05)


class ScalarRadiation(unittest.TestCase):
    """Pieces of the derivation in theories/nordstrom/modules/dynamics.py."""

    def test_angular_averages(self):
        rng = np.random.default_rng(7)
        a = rng.normal()
        b = rng.normal(size=(3, 3))
        b = b + b.T
        nodes, weights = np.polynomial.legendre.leggauss(24)
        phi = 2.0 * np.pi * (np.arange(48) + 0.5) / 48
        total = 0.0
        for mu, weight in zip(nodes, weights):
            sin = math.sqrt(1.0 - mu * mu)
            n = np.stack([sin * np.cos(phi), sin * np.sin(phi), np.full_like(phi, mu)])
            total += weight * np.mean((a + np.einsum("ij,ik,jk->k", b, n, n)) ** 2) / 2.0
        formula = a * a + 2.0 / 3.0 * a * np.trace(b) + (np.trace(b) ** 2 + 2.0 * np.sum(b * b)) / 15.0
        self.assertAlmostEqual(total / formula, 1.0, places=10)

    def test_circular_orbit_radiates_one_sixth_of_einstein(self):
        scalar = theory_module_of("nordstrom")
        tensor = theory_module_of("status-quo")
        n = SHARED.orbital_frequency(0.1)
        m1, m2 = 1.3 * SHARED.T_SUN, 1.2 * SHARED.T_SUN
        self.assertAlmostEqual(6.0 * scalar.scalar_power(n, 0.0, m1, m2) / tensor.quadrupole_power(n, 0.0, m1, m2), 1.0, places=9)
        # with eccentricity the monopole adds to it
        self.assertGreater(6.0 * scalar.scalar_power(n, 0.5, m1, m2) / tensor.quadrupole_power(n, 0.5, m1, m2), 1.0)

    def test_static_field_energy_gives_newtonian_attraction(self):
        """Int (grad phi)^2 / (8 pi G) + sum m phi for two static masses has the cross term -G m1 m2 / d.
        With phi = -sum G m / r the cross term is (1/2)(m1 phi2(z1) + m2 phi1(z2)) = -G m1 m2 / d: checked on a
        grid for the field-energy half of the statement, Int grad(phi1).grad(phi2) d^3x = 4 pi m1 m2 / d (G = 1)."""
        d = 1.0
        # cylindrical coordinates about the line joining the masses at z = -d/2 and z = +d/2;
        # tan-mapped grids reach infinity, and the integrable 1/r^2 singularities fall between nodes
        u = (np.arange(1200) + 0.5) / 1200 * (math.pi / 2)
        rho = np.tan(u)
        v = ((np.arange(2400) + 0.5) / 2400 - 0.5) * math.pi
        z = np.tan(v)
        R, Z = np.meshgrid(rho, z, indexing="ij")
        jac = (1.0 / np.cos(u) ** 2)[:, None] * (1.0 / np.cos(v) ** 2)[None, :] * (math.pi / 2 / 1200) * (math.pi / 2400)
        r1, r2 = np.hypot(R, Z + d / 2), np.hypot(R, Z - d / 2)
        dot = (R * R + (Z + d / 2) * (Z - d / 2)) / (r1 ** 3 * r2 ** 3)
        integral = float(np.sum(dot * 2.0 * math.pi * R * jac))
        self.assertAlmostEqual(integral / (4.0 * math.pi / d), 1.0, delta=0.02)


class PreferredFrame(unittest.TestCase):
    def test_boosted_potential_gives_alpha_2(self):
        """1/sqrt(x^2 + q^2 rho^2), q^2 = (1 - b^2/r^2)/(1 - b^2): (U_along - U_across)/U = -alpha_2 b^2/2 with alpha_2 = 1/r^2 - 1."""
        beta = 1.0e-3
        for ratio in (0.5, 0.9, 1.0, 1.1, 3.0, 1e6):
            q = math.sqrt((1.0 - beta ** 2 / ratio ** 2) / (1.0 - beta ** 2))
            anisotropy = q - 1.0                            # U_along/U_across - 1 at equal distance
            alpha_2 = 1.0 / ratio ** 2 - 1.0
            if ratio == 1.0:
                self.assertEqual(anisotropy, 0.0)
            else:
                self.assertAlmostEqual(anisotropy / (-alpha_2 * beta ** 2 / 2.0), 1.0, delta=1e-5)      # next order is b^2

    def test_einstein_aether_formulas(self):
        module = theory_module_of("einstein-aether")

        class Ctx:
            parameters = {}

        # Jacobson's conditions (2.4)-(2.5) switch both coefficients off
        Ctx.parameters = {"c1": 0.0065, "c3": 0.0035}
        alpha_1, alpha_2 = module.preferred_frame_parameters(module.couplings(Ctx))
        self.assertLess(abs(alpha_1), 1e-12)
        self.assertLess(abs(alpha_2), 1e-12)
        # Oost et al. (3.12): alpha_1 = -4 c14 when c13 = 0; (3.21): alpha_2 = c14 (c14 + 2 c2 c14 - c2) / (c2 (2 - c14))
        Ctx.parameters = {"c1": 1e-8, "c2": 1e-8, "c3": -1e-8, "c4": -9e-9}
        c = module.couplings(Ctx)
        alpha_1, alpha_2 = module.preferred_frame_parameters(c)
        self.assertAlmostEqual(alpha_1 / (-4.0 * c["c14"]), 1.0, places=6)
        oost = c["c14"] * (c["c14"] + 2 * c["c2"] * c["c14"] - c["c2"]) / (c["c2"] * (2 - c["c14"]))
        self.assertAlmostEqual(alpha_2 / oost, 1.0, places=6)
        # in the linear regime the theory's response to the tensor speed has the kinematic size
        Ctx.parameters = {"c1": 0.1, "c2": 0.1, "c3": -0.1, "c4": -0.1}
        step = 1e-6
        moved = module.preferred_frame_parameters(module.couplings(Ctx, 1.0 + step))[1]
        self.assertAlmostEqual(abs(moved) / step, 2.0, delta=0.01)


class Ranking(unittest.TestCase):
    """The pack exists to rank these."""

    def test_general_relativity_passes_everything(self):
        for name in ("gw170817-speed", "solar-system-extra-acceleration", "binary-pulsar-orbital-decay",
                     "double-pulsar-post-keplerian", "llr-nordtvedt", "g-dot", "preferred-frame-gravity"):
            self.assertEqual(verdict("status-quo", name), "PASS", name)

    def test_newton_fails_where_gravity_moves(self):
        for name in ("gw170817-speed", "binary-pulsar-orbital-decay", "double-pulsar-post-keplerian"):
            self.assertEqual(verdict("newton", name), "FAIL", name)

    def test_scalar_gravity_fails_the_pulsars(self):
        for name in ("binary-pulsar-orbital-decay", "double-pulsar-post-keplerian"):
            self.assertEqual(verdict("nordstrom", name), "FAIL", name)
        self.assertEqual(verdict("nordstrom", "llr-nordtvedt"), "PASS")           # it obeys the strong equivalence principle

    def test_slow_interpolating_function_fails_the_planets(self):
        self.assertEqual(verdict("mond-simple-mu", "solar-system-extra-acceleration"), "FAIL")

    def test_brans_dicke_fails_nordtvedt_and_g_dot(self):
        for name in ("llr-nordtvedt", "g-dot"):
            self.assertEqual(verdict("brans-dicke", name), "FAIL", name)

    def test_aether_of_2008_is_killed_by_the_wave_speed_alone(self):
        self.assertEqual(verdict("einstein-aether-2008", "gw170817-speed"), "FAIL")
        for name in ("solar-system-extra-acceleration", "binary-pulsar-orbital-decay", "llr-nordtvedt", "preferred-frame-gravity"):
            self.assertEqual(verdict("einstein-aether-2008", name), "PASS", name)
        self.assertEqual(verdict("einstein-aether", "gw170817-speed"), "PASS")

    def test_null_handles(self):
        """General relativity responds to both handles by the kinematic amount; a bare zero is flagged."""
        for name in ("llr-nordtvedt", "preferred-frame-gravity"):
            result, _ = run.run_cell(theory_module.load_manifest("status-quo"), evalspec.load(f"dynamics/{name}"))
            self.assertNotIn("asserted-null", result["flags"], name)
            ratio = result["probes"]["jitter"][evalspec.load(f"dynamics/{name}").spec["probes"]["null_handle"]]["response_ratio"]
            self.assertAlmostEqual(ratio, 1.0, delta=0.01, msg=name)
        result, _ = run.run_cell(theory_module.load_manifest("newton"), evalspec.load("dynamics/llr-nordtvedt"))
        self.assertIn("asserted-null", result["flags"])


class Derivations(unittest.TestCase):
    def test_brans_dicke_cosmology(self):
        done = subprocess.run([sys.executable, str(ROOT / "theories" / "brans-dicke" / "derivations" / "bd_cosmology.py")],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-800:])
        self.assertIn("-1/(omega + 1)", done.stdout)


if __name__ == "__main__":
    unittest.main()
