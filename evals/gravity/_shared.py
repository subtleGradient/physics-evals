"""Shared by the evals of the gravity pack: data files, constants of the reduction, reduction formulas.

Most modern tests of gravity are not published as "the angle was X +- dX".  They
are published as a fitted multiplier of the standard first-order formula:
(1+gamma)/2 for light, 1+alpha for the redshift, K_gp for the geodetic
precession.  To put a question to an arbitrary theory we have to turn that
multiplier back into the quantity it multiplies.  The formulas used for that
are collected here, each with its source, so that what the data reduction
assumed can be read in one place.  They are first-order (weak-field)
expressions; where an eval uses one, its README states how far the exact
Schwarzschild value is from it, and that difference is part of the error.

No number from a paper is typed in this file: they are in data/gravity-tests/.
"""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from harness.constants import CONSTANTS  # noqa: E402

C = CONSTANTS["c"][0]
GM_SUN = CONSTANTS["GM_sun"][0]
GM_EARTH = CONSTANTS["GM_earth"][0]
R_SUN = CONSTANTS["R_sun"][0]
AU = CONSTANTS["au"][0]
ARCSEC = CONSTANTS["arcsec"][0]
DAY = CONSTANTS["day"][0]
JULIAN_YEAR = CONSTANTS["julian_year"][0]
JULIAN_CENTURY = 100.0 * JULIAN_YEAR

_CACHE = {}


def load(ctx, name):
    """data/gravity-tests/<name>.yaml"""
    if name not in _CACHE:
        _CACHE[name] = yaml.safe_load(ctx.data(f"gravity-tests/{name}.yaml").read_text(encoding="utf-8"))
    return _CACHE[name]


def symmetric(triple):
    """(value, +, -) -> (value, mean of the two errors)."""
    value, plus, minus = triple
    return value, 0.5 * (plus + minus)


def kepler_period_s(semi_major_axis_m, gm):
    return 2.0 * math.pi * math.sqrt(semi_major_axis_m ** 3 / gm)


# --- first-order formulas by which the published multipliers are defined -------------------------

def deflection_first_order_rad(gm, observer_distance_m, elongation_rad, gamma=1.0):
    """Will (2014) Eq. (59) with d = R sin(Phi): (1+gamma) GM/(c^2 R) (1 + cos Phi)/sin Phi, source at infinity."""
    return (1.0 + gamma) * gm / (C ** 2 * observer_distance_m) * (1.0 + math.cos(elongation_rad)) / math.sin(elongation_rad)


def shapiro_change_first_order_s(gm, near_m, far_m, gamma=1.0):
    """Round-trip delay at impact parameter 'near' minus that at 'far', stations fixed and far away.

    Will (2014) Eq. (62): delta t = 2 (1+gamma) GM/c^3 ln[4 r1 r2 / d^2] for d << r1, r2, so the
    change is 4 (1+gamma) GM/c^3 ln(far/near).
    """
    return 4.0 * (1.0 + gamma) * gm / C ** 3 * math.log(far_m / near_m)


def redshift_first_order(gm, lower_m, upper_m, alpha=0.0):
    """Delva et al. (2018) Eq. (1): z = (1+alpha) Delta U / c^2, with U = GM/r."""
    return (1.0 + alpha) * gm * (1.0 / lower_m - 1.0 / upper_m) / C ** 2


def geodetic_first_order_rad_s(gm, radius_m):
    """Will (2014) Eq. (70) with gamma = 1 on a circular orbit: (3/2) (GM)^(3/2) / (c^2 r^(5/2))."""
    return 1.5 * gm ** 1.5 / (C ** 2 * radius_m ** 2.5)


def lense_thirring_polar_rad_s(gm, radius_m, spin_per_mass_m2_s, declination_rad):
    """Will (2014) Eq. (69) with gamma = 1, alpha1 = 0, averaged over a polar orbit.

    <Omega_LT> = G J / (2 c^2 r^3) along the spin axis of the body, so a gyroscope whose axis
    lies at declination delta drifts at (GM j / (2 c^2 r^3)) cos(delta), j = J / M.
    """
    return gm * spin_per_mass_m2_s / (2.0 * C ** 2 * radius_m ** 3) * math.cos(declination_rad)


def perihelion_first_order_rad_per_orbit(gm, semi_major_axis_m, eccentricity):
    """Will (2014) Eq. (64) with gamma = beta = 1 and no quadrupole; Fienga & Minazzoli (2024) Eq. (68)."""
    return 6.0 * math.pi * gm / (C ** 2 * semi_major_axis_m * (1.0 - eccentricity ** 2))
