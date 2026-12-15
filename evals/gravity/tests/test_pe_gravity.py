"""Unit tests of sdk/python/pe_gravity.py: the unit conventions of the gravity evals.

    python3 -m unittest discover -s evals/gravity/tests

The numbers (a solar mass, Mercury-like and low-Earth orbits) are test fixtures, not data.
"""
import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk" / "python"))
import pe_geodesics as g  # noqa: E402
import pe_gravity as pack  # noqa: E402

C = 299792458.0
GM_SUN, GM_EARTH = 1.3271244e20, 3.986004e14
ARCSEC = math.pi / 648000


def schwarzschild(gm, c):
    rs = 2 * gm / c ** 2
    return g.StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r)


def isotropic_diagonal(gm, c):
    rs = 2 * gm / c ** 2
    return g.StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r / (1 - rs / r))


def conformally_flat(gm, c):
    m = gm / c ** 2
    return g.StaticMetric(lambda r: (1 - m / r) ** 2, lambda r: (1 - m / r) ** 2, lambda r: r * r * (1 - m / r) ** 2)


def exponential(gm, c):
    m = gm / c ** 2
    return g.StaticMetric(lambda r: g.exp(-2 * m / r), lambda r: g.exp(2 * m / r), lambda r: r * r * g.exp(2 * m / r))


class Conventions(unittest.TestCase):
    def test_perihelion_in_arcsec_per_century(self):
        a, e = 5.79e10, 0.2056
        period = 2 * math.pi * math.sqrt(a ** 3 / GM_SUN)
        value = pack.perihelion_advance_arcsec_per_century(schwarzschild, {"semi_major_axis_m": a, "eccentricity": e, "orbital_period_s": period}, C)
        first_order = 6 * math.pi * GM_SUN / (C ** 2 * a * (1 - e * e)) / ARCSEC * 36525 * 86400 / period
        self.assertAlmostEqual(value / first_order, 1.0, places=6)
        self.assertAlmostEqual(value, 43.0, delta=0.1)

    def test_deflection_in_arcsec(self):
        inputs = {"gm_m3_s2": GM_SUN, "observer_distance_m": 1.495978707e11, "elongation_deg": 90.0}
        self.assertAlmostEqual(pack.deflection_arcsec(schwarzschild, inputs, C) / (2 * GM_SUN / (C ** 2 * 1.495978707e11) / ARCSEC), 1.0, places=6)

    def test_shapiro_round_trip_in_microseconds(self):
        inputs = {"gm_m3_s2": GM_SUN, "emitter_distance_m": 1.5e11, "reflector_distance_m": 1.2e12,
                  "impact_parameter_near_m": 1.0e9, "impact_parameter_far_m": 1.0e10}
        value = pack.shapiro_delay_change_us(schwarzschild, inputs, C)
        self.assertAlmostEqual(value / (8 * GM_SUN / C ** 3 * math.log(10.0) * 1e6), 1.0, places=4)

    def test_geodetic_in_mas_per_year(self):
        inputs = {"gm_m3_s2": GM_EARTH, "orbit_radius_m": 7.0e6}
        first_order = 1.5 * GM_EARTH ** 1.5 / (C ** 2 * 7.0e6 ** 2.5) / ARCSEC * 1e3 * 365.25 * 86400
        self.assertAlmostEqual(pack.geodetic_mas_per_yr(schwarzschild, inputs, C) / first_order, 1.0, places=6)

    def test_redshift_and_shadow(self):
        inputs = {"gm_m3_s2": GM_EARTH, "lower_radius_m": 6.4e6, "upper_radius_m": 2.0e7}
        self.assertAlmostEqual(pack.redshift_fraction(schwarzschild, inputs, C) / (GM_EARTH / C ** 2 * (1 / 6.4e6 - 1 / 2.0e7)), 1.0, places=6)
        self.assertAlmostEqual(pack.shadow_diameter_uas(schwarzschild, {"theta_g_uas": 5.0}), 10 * math.sqrt(27.0), places=9)
        self.assertAlmostEqual(pack.shadow_diameter_uas(isotropic_diagonal, {"theta_g_uas": 5.0}), 80.0, places=9)


class PostNewtonianParameters(unittest.TestCase):
    def test_known_metrics(self):
        for factory, gamma, beta in ((schwarzschild, 1.0, 1.0), (isotropic_diagonal, 1.0, 0.0),
                                     (conformally_flat, -1.0, 0.5), (exponential, 1.0, 1.0)):
            found_gamma, found_beta = pack.post_newtonian_parameters(factory)
            self.assertAlmostEqual(found_gamma, gamma, places=7)
            self.assertAlmostEqual(found_beta, beta, places=7)


if __name__ == "__main__":
    unittest.main()
