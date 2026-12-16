"""MOND in an external field: wide binaries.  Additive module (helper pk-decisive, session 3).

The row's law g = nu(g_N/a0) g_N is stated for an isolated, symmetric system.  A binary in the field of the
Galaxy is neither, and the algebraic law does not say what to do.  ADDITIONAL POSTULATE, named: the field
equation of Milgrom's quasi-linear MOND (QUMOND; Milgrom 2010, as written in Banik et al. 2024,
arXiv:2311.03436, Eq. 12, p.12),

    div g = div [ nu(|g_N| / a0) g_N ],

which reduces to the row's law in spherical symmetry.  Everything below follows from it.

Internal Newtonian field of the binary at separation r: g_Ni, radial.  External Newtonian field: g_Ne, uniform,
found from the actual Galactic field g_e by g_Ne nu(g_Ne/a0) = g_e (the row's law applied to the Galaxy at
the Sun; Banik et al. Eq. 14).  Integrate the field equation over a ball of radius r about the binary's
centre (Gauss): the flux of g through the sphere equals the flux of nu g_N.  The uniform part of g has no
flux, so the inward radial gravity averaged over the sphere is, exactly,

    <g_r> = (1/2) integral_{-1}^{1} d(xi)  nu(|g_N| / a0) (g_Ni + g_Ne xi),
    |g_N|^2 = g_Ni^2 + g_Ne^2 + 2 g_Ni g_Ne xi,

with xi the cosine of the angle between the separation and the external field.  The ratio eta = <g_r> / g_Ni
is what the wide-binary evals ask (Banik et al. Eq. 15).  Limits: g_Ni >> g_Ne, a0 gives eta -> nu(g_Ni/a0),
the isolated law; g_Ni << g_Ne gives eta -> nu_e (1 + K_e / 3) with K_e = d ln nu / d ln g_N at g_Ne, which
is Banik et al. Eq. 37 (Milgrom 2010, Eq. 57).  Check against the paper's Table 4 (p.35): for the simple
function nu = 1/2 + sqrt(1/4 + 1/y) at g_e = 1.785 a0 the integral gives eta = 1.4228 in the limit (printed:
1.4228); for this row's function, 1.369 at the paper's a0 = 1.2e-10 (printed: 1.3692).  See
derivations/check_external_field.py.

Not covered: the orbit-averaged kinematics of eccentric binaries (the evals compare accelerations), and the
difference between QUMOND and Bekenstein-Milgrom MOND, which the paper finds to be about 1% in eta.
"""
import sys

import numpy as np
from pe_theory import observable


def nu(y):
    """The row's interpolating function, from modules/galaxies.py as the SDK loaded it (one definition, not a copy)."""
    return sys.modules["theory_module_galaxies"].nu(y)


COSINE, WEIGHT = np.polynomial.legendre.leggauss(400)


def newtonian_equivalent(field_over_a0, function=nu):
    """Solve y nu(y) = g_e / a0 for y = g_Ne / a0 by bisection (y nu(y) increases with y)."""
    low, high = 0.0, max(field_over_a0, 1.0)
    for _ in range(200):
        middle = 0.5 * (low + high)
        if middle * function(middle) < field_over_a0:
            low = middle
        else:
            high = middle
    return 0.5 * (low + high)


def boost(internal_over_a0, external_newtonian_over_a0, function=nu):
    """eta = <g_r> / g_Ni from the flux integral above (accelerations in units of a0)."""
    total = np.sqrt(internal_over_a0 ** 2 + external_newtonian_over_a0 ** 2
                    + 2.0 * internal_over_a0 * external_newtonian_over_a0 * COSINE)
    flux = function(total) * (internal_over_a0 + external_newtonian_over_a0 * COSINE)
    return 0.5 * float(np.sum(WEIGHT * flux)) / internal_over_a0


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    a0 = ctx.parameters["a0_m_s2"]
    external = newtonian_equivalent(inputs["external_field_m_s2"] / a0)
    internal = np.atleast_1d(np.asarray(inputs["internal_newtonian_acceleration_m_s2"], dtype=float)) / a0
    return {"log10_acceleration_ratio": [float(np.log10(boost(value, external))) for value in internal]}
