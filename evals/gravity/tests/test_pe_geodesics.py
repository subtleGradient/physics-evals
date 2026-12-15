"""Unit tests of sdk/python/pe_geodesics.py against closed forms.

    python3 -m unittest discover -s evals/gravity/tests

Every observable is compared with the exact Schwarzschild expression (elliptic
integrals where they exist), in areal and in isotropic coordinates, in the
weak field of the Sun and close to the photon sphere; with the first-order
parametrised post-Newtonian coefficients for a metric that is not
Schwarzschild; and with the Reissner-Nordstrom photon sphere.  The tolerance
is 1e-10 of the relativistic effect unless a comment says otherwise.
The numbers below (a solar mass, an orbit like Mercury's) are test fixtures,
not data.
"""
import math
import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk" / "python"))
import pe_geodesics as g  # noqa: E402

C = 299792458.0
GM = 1.3271244e20                 # a solar mass
M = GM / C ** 2                   # metres
TOL = 1e-10


def schwarzschild(gm=GM, c=C):
    rs = 2 * gm / c ** 2
    return g.StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r, "Schwarzschild (areal)")


def schwarzschild_isotropic(gm=GM, c=C):
    h = gm / c ** 2 / 2
    return g.StaticMetric(lambda r: ((1 - h / r) / (1 + h / r)) ** 2, lambda r: (1 + h / r) ** 4,
                          lambda r: r * r * (1 + h / r) ** 4, "Schwarzschild (isotropic)")


def ppn(gamma, beta, gm=GM, c=C):
    m = gm / c ** 2
    return g.StaticMetric(lambda r: 1 - 2 * m / r + 2 * beta * (m / r) ** 2, lambda r: 1 + 2 * gamma * m / r,
                          lambda r: r * r * (1 + 2 * gamma * m / r), f"PPN gamma={gamma} beta={beta}")


def reissner_nordstrom(q, m=1.0):
    f = lambda r: 1 - 2 * m / r + q * q / (r * r)
    return g.StaticMetric(f, lambda r: 1 / f(r), lambda r: r * r, "Reissner-Nordstrom")


BOTH = (schwarzschild, schwarzschild_isotropic)


def close(test, value, exact, tolerance=TOL):
    test.assertLessEqual(abs(value - exact), tolerance * abs(exact), f"{value!r} vs {exact!r}")


def exact_apsidal_advance(r_peri, r_apo, m):
    """Schwarzschild: (du/dphi)^2 = 2m (u1-u)(u-u2)(u3-u), u1+u2+u3 = 1/(2m)."""
    with mp.workdps(40):
        u1, u2 = 1 / mp.mpf(r_peri), 1 / mp.mpf(r_apo)
        u3 = 1 / (2 * mp.mpf(m)) - u1 - u2
        return float(4 * mp.ellipk((u1 - u2) / (u3 - u2)) / mp.sqrt(2 * m * (u3 - u2)) - 2 * mp.pi)


def exact_deflection(r0, m):
    """Darwin (1959): bending of a ray with periapsis r0 (areal) in Schwarzschild."""
    with mp.workdps(40):
        P, m = mp.mpf(r0), mp.mpf(m)
        Q = mp.sqrt((P - 2 * m) * (P + 6 * m))
        k2 = (Q - P + 6 * m) / (2 * Q)
        zeta = mp.asin(mp.sqrt((Q - P + 2 * m) / (Q - P + 6 * m)))
        return float(4 * mp.sqrt(P / Q) * (mp.ellipk(k2) - mp.ellipf(zeta, k2)) - mp.pi)


def impact_of(r0, m):
    return float(mp.mpf(r0) / mp.sqrt(1 - 2 * mp.mpf(m) / mp.mpf(r0)))


def quad_time(r0, r_end, m, c):
    """Independent evaluation of the Schwarzschild light time from the turning point r0.

    c dt/dr = 1 / [(1 - 2m/r) sqrt(1 - (1 - 2m/r) b^2/r^2)],  b^2 = r0^3 / (r0 - 2m).
    The radicand factorises as (r - r0) G / [r^3 (r0 - 2m)] with
    G = r r0 (r + r0) - 2m (r^2 + r r0 + r0^2), so with r = r0 + x^2 the integrand is regular.
    """
    with mp.workdps(60):
        r0, r_end, m = mp.mpf(r0), mp.mpf(r_end), mp.mpf(m)

        def f(x):
            r = r0 + x * x
            G = r * r0 * (r + r0) - 2 * m * (r * r + r * r0 + r0 * r0)
            return 2 / ((1 - 2 * m / r) * mp.sqrt(G / (r ** 3 * (r0 - 2 * m))))

        return mp.quad(f, mp.linspace(0, mp.sqrt(r_end - r0), 8)) / c


class BoundOrbits(unittest.TestCase):
    def test_weak_field_matches_elliptic_integral(self):
        a, e = 5.79e10, 0.2056
        exact = exact_apsidal_advance(a * (1 - e), a * (1 + e), M)
        for metric in BOTH:
            close(self, g.perihelion_advance(metric(), a * (1 - e), a * (1 + e)), exact)
        # and the textbook first-order value, to the size of the next order (GM/(c^2 p) ~ 3e-8)
        first_order = 6 * math.pi * M / (a * (1 - e * e))
        close(self, exact, first_order, 1e-6)

    def test_strong_field_and_high_eccentricity(self):
        for r_peri, r_apo in ((8.0, 12.0), (20.0, 2000.0), (6.5, 7.0), (50.0, 50.001)):
            exact = exact_apsidal_advance(r_peri, r_apo, 1.0)
            for metric in BOTH:
                close(self, g.perihelion_advance(metric(1.0, 1.0), r_peri, r_apo), exact)

    def test_post_newtonian_coefficient(self):
        a, e = 5.79e10, 0.2056
        first_order = 6 * math.pi * M / (a * (1 - e * e))
        for gamma, beta in ((1.0, 1.0), (1.0, 0.0), (-1.0, 0.5), (0.0, 1.0), (0.3, 1.7)):
            value = g.perihelion_advance(ppn(gamma, beta), a * (1 - e), a * (1 + e))
            close(self, value, first_order * (2 + 2 * gamma - beta) / 3, 1e-6)

    def test_unbound_or_plunging_requests_are_errors(self):
        with self.assertRaises(g.GeodesicError):
            g.perihelion_advance(schwarzschild(1.0, 1.0), 3.5, 5.0)       # inside the last bound orbit
        with self.assertRaises(g.GeodesicError):
            g.perihelion_advance(schwarzschild(1.0, 1.0), 12.0, 8.0)


class LightRays(unittest.TestCase):
    def test_deflection_infinity_weak_and_strong(self):
        for r0, m in ((6.957e8, M), (100.0, 1.0), (10.0, 1.0), (4.0, 1.0), (3.2, 1.0), (3.01, 1.0)):
            exact = exact_deflection(r0, m)
            gm, c = (GM, C) if m == M else (1.0, 1.0)
            for metric in BOTH:
                close(self, g.light_deflection_infinity(metric(gm, c), impact_of(r0, m)), exact)

    def test_deflection_series(self):
        b = 1.0e6 * M
        x = M / b
        series = 4 * x + 15 * math.pi / 4 * x ** 2 + 128 / 3 * x ** 3
        close(self, g.light_deflection_infinity(schwarzschild(), b), series, 1e-15 / x)

    def test_finite_observer_reduces_to_infinity(self):
        # An observer far away looking close to the body sees the full bending.
        R, b = 1.0e12 * M, 1.0e3 * M
        psi = math.asin(b / R)
        full = g.light_deflection_infinity(schwarzschild(), b)
        close(self, g.light_deflection(schwarzschild(), R, psi), full, 1e-8)

    def test_finite_observer_first_order_formula(self):
        # (1+gamma) GM/(c^2 R) (1+cos psi)/sin psi for a source at infinity (Will 2014, Eq. 59, with d = R sin psi)
        R = 1.495978707e11
        for degrees in (0.3, 5.0, 45.0, 90.0, 135.0, 175.0):
            psi = math.radians(degrees)
            for gamma in (1.0, 0.0, -1.0, 0.4):
                first_order = (1 + gamma) * M / R * (1 + math.cos(psi)) / math.sin(psi)
                value = g.light_deflection(ppn(gamma, 1.0), R, psi)
                if gamma == -1.0:       # no first-order bending; what remains is second order
                    self.assertLess(abs(value), 1e-3 * 2 * M / (R * math.sin(psi)))
                else:
                    close(self, value, first_order, 2e-5)
            for metric in BOTH[1:]:
                close(self, g.light_deflection(metric(), R, psi), g.light_deflection(schwarzschild(), R, psi))

    def test_continuity_through_quadrature(self):
        R = 1.495978707e11
        below = g.light_deflection(schwarzschild(), R, math.pi / 2 - 1e-7)
        at = g.light_deflection(schwarzschild(), R, math.pi / 2)
        above = g.light_deflection(schwarzschild(), R, math.pi / 2 + 1e-7)
        close(self, below, at, 1e-6)
        close(self, above, at, 1e-6)
        close(self, at, 2 * M / R, 1e-7)

    def test_captured_ray_is_an_error(self):
        with self.assertRaises(g.GeodesicError):
            g.light_deflection_infinity(schwarzschild(1.0, 1.0), 5.0)      # b < 3 sqrt(3)

    def test_light_time_against_independent_quadrature(self):
        for r0, r1, r2, m, c in ((1.6 * 6.957e8, 1.5e11, 1.26e12, M, C), (10.0, 50.0, 400.0, 1.0, 1.0), (3.5, 6.0, 30.0, 1.0, 1.0)):
            gm = m * c ** 2
            exact = float(quad_time(r0, r1, m, c) + quad_time(r0, r2, m, c))
            b = impact_of(r0, m)
            euclid = (math.sqrt(r1 ** 2 - b ** 2) + math.sqrt(r2 ** 2 - b ** 2)) / c
            for metric in BOTH:
                close(self, g.light_travel_time(metric(gm, c), r1, r2, b, c), exact, 1e-15)
                excess = g.shapiro_excess(metric(gm, c), r1, r2, b, c)
                with mp.workdps(40):
                    reference = float(quad_time(r0, r1, m, c) + quad_time(r0, r2, m, c)
                                      - (mp.sqrt(mp.mpf(r1) ** 2 - mp.mpf(b) ** 2) + mp.sqrt(mp.mpf(r2) ** 2 - mp.mpf(b) ** 2)) / c)
                close(self, excess, reference)
            self.assertGreater(exact, euclid)

    def test_shapiro_logarithm(self):
        # Difference between two impact parameters: 2 (1+gamma) GM/c^3 ln(b_far/b_near), one way.
        R1, R2, near, far = 1.5e11, 1.26e12, 2.0e9, 8.0e9
        for gamma in (1.0, 0.0, 0.5):
            metric = ppn(gamma, 1.0)
            change = g.shapiro_excess(metric, R1, R2, near, C) - g.shapiro_excess(metric, R1, R2, far, C)
            close(self, change, 2 * (1 + gamma) * GM / C ** 3 * math.log(far / near), 1e-3)


class Clocks(unittest.TestCase):
    def test_static_redshift(self):
        for lower, upper in ((6.4e6, 2.0e7), (6.957e8, 1.5e11)):
            with mp.workdps(40):
                exact = float(mp.sqrt((1 - 2 * mp.mpf(M) / upper) / (1 - 2 * mp.mpf(M) / lower)) - 1)
            for metric in BOTH:
                close(self, g.static_redshift(metric(), lower, upper), exact)
        close(self, g.static_redshift(schwarzschild(), 6.957e8, 1.5e11), M * (1 / 6.957e8 - 1 / 1.5e11), 1e-5)


class Gyroscopes(unittest.TestCase):
    def test_period_is_keplerian_in_areal_radius(self):
        for R in (7.0e6, 6.957e8, 10 * M):
            for metric in BOTH:
                close(self, g.circular_orbit_period(metric(), R, C), 2 * math.pi * math.sqrt(R ** 3 / GM))

    def test_geodetic_precession_exact(self):
        for R in (7.0e6, 6.957e8, 100 * M, 6.5 * M, 3.5 * M):
            with mp.workdps(40):
                exact = float(2 * mp.pi * (1 - mp.sqrt(1 - 3 * mp.mpf(M) / R)))
            for metric in BOTH:
                close(self, g.geodetic_precession(metric(), R), exact)

    def test_geodetic_post_newtonian_coefficient(self):
        R = 1.0e12
        for gamma in (1.0, 0.0, -1.0, 0.25):
            expected = (1 + 2 * gamma) * math.pi * M / R
            close(self, g.geodetic_precession(ppn(gamma, 1.0), R), expected, 1e-7)


class PhotonSphere(unittest.TestCase):
    def test_schwarzschild(self):
        for metric in BOTH:
            close(self, g.critical_impact_parameter(metric(1.0, 1.0), 1.0), math.sqrt(27.0))
            close(self, g.photon_sphere(metric(1.0, 1.0), 1.0), 3.0)
        close(self, g.critical_impact_parameter(schwarzschild(), M), math.sqrt(27.0) * M)

    def test_reissner_nordstrom(self):
        for q in (0.3, 0.8, 1.0):
            r_ph = (3 + math.sqrt(9 - 8 * q * q)) / 2
            b_c = r_ph ** 2 / math.sqrt(r_ph ** 2 - 2 * r_ph + q * q)
            close(self, g.photon_sphere(reissner_nordstrom(q), 1.0), r_ph)
            close(self, g.critical_impact_parameter(reissner_nordstrom(q), 1.0), b_c)

    def test_exponential_metric(self):
        metric = g.StaticMetric(lambda r: g.exp(-2 / r), lambda r: g.exp(2 / r), lambda r: r * r * g.exp(2 / r), "exponential")
        close(self, g.critical_impact_parameter(metric, 1.0), 2 * math.e)

    def test_conformally_flat_metric_has_none(self):
        flat = g.StaticMetric(lambda r: (1 - 1 / r) ** 2, lambda r: (1 - 1 / r) ** 2, lambda r: r * r * (1 - 1 / r) ** 2, "conformally flat")
        with self.assertRaises(g.NoPhotonSphere):
            g.critical_impact_parameter(flat, 1.0, span=(1.5, 1000.0))
        # ... and no bending of light at all, for any observer
        self.assertLess(abs(g.light_deflection_infinity(flat, 50.0)), 1e-25)
        for degrees in (0.3, 60.0, 90.0, 150.0):
            self.assertLess(abs(g.light_deflection(flat, 1.0e8, math.radians(degrees))), 1e-25)


class Conventions(unittest.TestCase):
    def test_kepler(self):
        a, P = 5.79e10, 7.6e6
        close(self, g.kepler_gm(a, P), 4 * math.pi ** 2 * a ** 3 / P ** 2, 1e-14)

    def test_areal_radius_inversion(self):
        metric = schwarzschild_isotropic()
        with mp.workdps(40):
            r = metric.coordinate_radius(6.957e8)
            close(self, float(mp.sqrt(metric.C(r))), 6.957e8, 1e-15)
            close(self, float(r), 6.957e8 - M, 1e-9)

    def test_returns_floats(self):
        self.assertIsInstance(g.static_redshift(schwarzschild(), 7e6, 8e6), float)


if __name__ == "__main__":
    unittest.main()
