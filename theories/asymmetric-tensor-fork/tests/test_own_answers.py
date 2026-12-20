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


class NotAnsweredSince03(unittest.TestCase):
    """0.3 (2026-12-20): cells whose answer was another theory's, or the author has withdrawn, abstain as todo."""

    def test_withdrawn_or_borrowed_cells_raise_abstain(self):
        from pe_theory import Abstain
        import cosmology
        import galaxies
        for function in (quantum.bell_correlations, quantum.bell_ch_ratio, quantum.bell_correlation_scan, quantum.ghz_fourth_correlation,
                         dynamics.orbital_decay, dynamics.orbital_decay_from_masses, galaxies.internal_acceleration_ratio,
                         galaxies.external_field_quadrupole, tabletop.light_speed_from_units_ratio, tabletop.moving_medium_fringe_shift,
                         cosmology.dark_energy_density):
            with self.assertRaises(Abstain, msg=function.__name__):
                function({}, context())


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
        self.assertAlmostEqual(answer, 300.0, places=9)                     # Zone 1: exactly Newtonian (0.3)
        low = dict(inputs, radius_outer_kpc=200.0, v_baryon_outer_kms=20.0)  # far below a0(z): v^4 -> a0 g_N r^2 = a0 V^2 r
        a0 = 299792458.0 ** 2 / (2.0 * math.pi * 4200.0e6 * 3.0857e16 * 3.0)
        deep = (a0 * (20.0e3) ** 2 * 200.0e3 * 3.0857e16) ** 0.25 / 1e3
        self.assertAlmostEqual(self.galaxies.tully_fisher(low, self.ctx)["v_flat_kms"] / deep, 1.0, places=9)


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


class YieldLaw(unittest.TestCase):
    """F1 since 0.3: the printed regimes, switched where g_N = a0."""

    def test_two_regimes_continuous_at_the_threshold(self):
        import medium
        np.testing.assert_allclose(medium.nu([4.0, 1.0, 0.25, 0.01]), [1.0, 1.0, 2.0, 10.0])
        np.testing.assert_allclose(medium.excess([2.0, 1.0, 0.25], 1.0), [0.0, 0.0, 0.25])

    def test_point_mass_lens_tends_to_the_bare_value_inside_the_threshold(self):
        import medium
        self.assertAlmostEqual(float(medium.lensing_ratio(1e-3)[0]) / (4.0 / math.pi), 1.0, places=3)
        self.assertGreater(float(medium.lensing_ratio(10.0)[0]), 4.0 / math.pi)        # the apparent mass grows outside r_t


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

    def test_charge_and_hall_steps(self):
        self.assertEqual(tabletop.matter_net_charge({"protons": 70, "electrons": 70, "neutrons": 76}, context())["net_charge_zepto_e"], 0.0)
        self.assertEqual(tabletop.hall_plateau_resistance_difference({"plateau_index_a": 2, "plateau_index_b": 2}, context())["relative_resistance_difference"], 0.0)
        self.assertEqual(tabletop.hall_plateau_resistance_difference({"plateau_index_a": 2, "plateau_index_b": 6}, context())["relative_resistance_difference"], 2.0)


if __name__ == "__main__":
    unittest.main()
