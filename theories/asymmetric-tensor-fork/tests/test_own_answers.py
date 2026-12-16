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


class SpeedAtARadius(unittest.TestCase):
    def setUp(self):
        import galaxies
        self.galaxies = galaxies
        self.ctx = context(constants={"c": 299792458.0, "pc": 3.0857e16, "GM_sun": 1.327e20})
        self.ctx.parameters = {"R_h0_mpc": 4200.0}

    def test_far_limit_without_a_radius_is_the_printed_plateau(self):
        inputs = {"stellar_mass_msun": 5e10, "gas_mass_msun": 1e10, "redshift": 1.0}
        a0 = 299792458.0 ** 2 / (2.0 * math.pi * 4200.0e6 * 3.0857e16 * 2.0)
        answer = self.galaxies.tully_fisher(inputs, self.ctx)["v_flat_kms"]
        self.assertAlmostEqual(answer, (a0 * 1.327e20 * 6e10) ** 0.25 / 1e3, places=9)

    def test_with_a_radius_it_is_the_local_law_and_newtonian_far_above_a0(self):
        inputs = {"stellar_mass_msun": 5e10, "gas_mass_msun": 1e10, "redshift": 2.0,
                  "radius_outer_kpc": 2.0, "v_baryon_outer_kms": 300.0}     # g_N = 1.5e-9 m/s^2, forty times a0(z)
        answer = self.galaxies.tully_fisher(inputs, self.ctx)["v_flat_kms"]
        self.assertGreater(answer, 300.0)
        self.assertLess(answer, 300.0 * 1.001)
        low = dict(inputs, radius_outer_kpc=200.0, v_baryon_outer_kms=20.0)  # far below a0(z): v^4 -> a0 g_N r^2 = a0 V^2 r
        a0 = 299792458.0 ** 2 / (2.0 * math.pi * 4200.0e6 * 3.0857e16 * 3.0)
        deep = (a0 * (20.0e3) ** 2 * 200.0e3 * 3.0857e16) ** 0.25 / 1e3
        self.assertAlmostEqual(self.galaxies.tully_fisher(low, self.ctx)["v_flat_kms"] / deep, 1.0, delta=0.12)


class TimeDilation(unittest.TestCase):
    def test_durations_stretch_by_one_plus_z(self):
        import cosmology
        answer = cosmology.time_dilation({"z": [0.0, 0.5, 1.0]}, context(outputs=["aging_rate"]))
        np.testing.assert_allclose(answer["aging_rate"], [1.0, 2.0 / 3.0, 0.5])
        # the printed decomposition (Cheat Sheet L940-L966): gamma * gamma * (1 + v/c) = 1 / (1 - v/c)
        for v in (0.1, 0.5, 0.9):
            gamma = 1.0 / math.sqrt(1.0 - v * v)
            self.assertAlmostEqual(gamma * gamma * (1.0 + v), 1.0 / (1.0 - v), places=12)
        self.assertEqual(cosmology.time_dilation({"z_min": 0.1, "z_max": 1.2}, context(outputs=["stretch_exponent"]))["stretch_exponent"], 1.0)


class SystemInAField(unittest.TestCase):
    def test_limits_of_the_flux_integral_and_of_the_literal_pair_law(self):
        import galaxies
        import medium
        external = 1.4
        logslope = (math.log(float(medium.nu(external * 1.0001))) - math.log(float(medium.nu(external / 1.0001)))) / (2.0 * math.log(1.0001))
        weak = float(medium.nu(external)) * (1.0 + logslope / 3.0)            # nu_e (1 + K_e / 3)
        self.assertAlmostEqual(galaxies.field_boost(1e-4, external) / weak, 1.0, places=5)
        self.assertAlmostEqual(galaxies.field_boost(3.0, 1e-12), float(medium.nu(3.0)), places=6)
        for fraction in (0.5, 0.1, 1e-9):                                     # the literal law has the same weak limit
            self.assertAlmostEqual(galaxies.pair_boost(1e-4, external, fraction) / weak, 1.0, places=5)
        self.assertAlmostEqual(galaxies.pair_boost(0.6, external, 1e-12) / galaxies.field_boost(0.6, external), 1.0, places=5)
        # two equal stars with no Galaxy each feel half of G M / r^2: the literal law depends on the mass ratio
        self.assertAlmostEqual(galaxies.pair_boost(3.0, 1e-12, 0.5), float(medium.nu(1.5)), places=5)
        self.assertAlmostEqual(galaxies.newtonian_equivalent(2.0) * float(medium.nu(galaxies.newtonian_equivalent(2.0))), 2.0, places=9)

    def test_quadrupole_integral(self):
        import galaxies
        self.assertAlmostEqual(galaxies.quadrupole_integral(1.0, 2000) / galaxies.quadrupole_integral(1.0, 8000), 1.0, places=6)
        self.assertGreater(galaxies.quadrupole_integral(1.0), 0.0)            # extra force away from the Sun along the axis
        # a strong field leaves only the neighbourhood of the point where the two Newtonian fields cancel
        self.assertLess(abs(galaxies.quadrupole_integral(400.0)), galaxies.quadrupole_integral(1.0) / 100.0)


class NewCells(unittest.TestCase):
    def test_surface_brightness_exponent_is_four_plus_the_duality_term(self):
        import cosmology
        inputs = {"redshift_r": [0.8], "redshift_i": [0.8, 0.9], "reference_distance_c_over_h0_r": [math.log(1.8) / 1.8],
                  "reference_distance_c_over_h0_i": [math.log(1.8) / 1.8, math.log(1.9) / 1.9],
                  "exponent_per_dex_of_radius": 3.0, "passive_evolution_exponent": [0.0, 0.0]}
        r_band, i_band = cosmology.surface_brightness_dimming(inputs, context())["apparent_exponent"]
        expected = 4.0 + 2.0 * math.log((0.4 + math.log(2.6) / 4.0) / math.log(1.8)) / math.log(1.8)
        self.assertAlmostEqual(r_band, expected, places=12)                  # frame term zero: the reference is the fork's own distance
        self.assertGreater(r_band, 4.2)
        self.assertLess(i_band, 4.5)

    def test_circular_orbit_of_given_masses_decays_at_a_sixth_of_einsteins_rate(self):
        constants = {"GM_sun": 1.3271244e20, "c": 299792458.0, "day": 86400.0}
        inputs = {"pulsar_mass_msun": 1.4, "companion_mass_msun": 0.2, "orbital_period_d": 0.3}
        value = dynamics.orbital_decay_from_masses(inputs, context(constants=constants))["orbital_period_derivative"]
        t_sun = constants["GM_sun"] / constants["c"] ** 3
        n = 2.0 * math.pi / (0.3 * 86400.0)
        chirp = (1.4 * 0.2) ** 0.6 / 1.6 ** 0.2 * t_sun
        einstein = -192.0 * math.pi / 5.0 * (chirp * n) ** (5.0 / 3.0)         # Peters' formula, circular orbit
        self.assertAlmostEqual(value / einstein, 1.0 / 6.0, places=9)

    def test_charge_and_hall_steps(self):
        self.assertEqual(tabletop.matter_net_charge({"protons": 70, "electrons": 70, "neutrons": 76}, context())["net_charge_zepto_e"], 0.0)
        self.assertEqual(tabletop.hall_plateau_resistance_difference({"plateau_index_a": 2, "plateau_index_b": 2}, context())["relative_resistance_difference"], 0.0)
        self.assertEqual(tabletop.hall_plateau_resistance_difference({"plateau_index_a": 2, "plateau_index_b": 6}, context())["relative_resistance_difference"], 2.0)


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
