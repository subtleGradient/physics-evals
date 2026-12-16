"""MOND in an external field: the quadrupole of the Sun's field.  Additive module (helper pk-decisive, session 3).

Same additional postulate as modules/external_field.py: Milgrom's QUMOND field equation,
div g = div[nu(|g_N|/a0) g_N].  For a point mass M in a uniform external field g_e the non-linearity leaves,
deep inside the radius sqrt(GM/a0) (7000 AU for the Sun; the planets are far inside), a quadrupole

    Phi = -GM/r - (Q2/2) x^i x^j (e_i e_j - delta_ij/3),      Q2 = -(3/2) q(eta) a0^(3/2) / sqrt(GM),

with eta = g_e/a0 and, for QUMOND exactly (Milgrom 2009, MNRAS 399, 474; the expression is taken as printed in
Hees, Famaey, Angus & Gentile 2016, arXiv:1510.01369, Eqs. 10-12, p.6, and is NOT re-derived here),

    q(eta) = (3/2) int_0^inf dv int_{-1}^{1} d(xi) (nu - 1) [eta_N (3 xi - 5 xi^3) + v^2 (1 - 3 xi^2)],
    nu = nu( sqrt(eta_N^2 + v^4 + 2 eta_N v^2 xi) ),      eta_N nu(eta_N) = eta.

(v^2 is the Sun's Newtonian field in units of a0 at the point of integration; the quadrupole is the l = 2
moment of the 'phantom' source div[(nu - 1) g_N], which lives around and beyond the MOND radius.)  The integral
is evaluated with this row's interpolating function and its a0, both unchanged.
derivations/check_solar_quadrupole.py compares the result with the entries the paper prints for this
function (its nu-hat_1) in Tables 2 and B1.

In Bekenstein-Milgrom MOND the quadrupole is somewhat larger (the paper, p.7).
"""
import math
import sys

import numpy as np
from pe_theory import observable

COSINE, COSINE_WEIGHT = np.polynomial.legendre.leggauss(200)
NODE, NODE_WEIGHT = np.polynomial.legendre.leggauss(60)
PANELS = np.concatenate([np.linspace(0.0, 2.0, 21), np.linspace(2.0, 60.0, 59)[1:]])     # edges in v


def nu(y):
    return sys.modules["theory_module_galaxies"].nu(y)


def newtonian_equivalent(eta, function):
    low, high = 0.0, max(eta, 1.0)
    for _ in range(200):
        middle = 0.5 * (low + high)
        if middle * function(middle) < eta:
            low = middle
        else:
            high = middle
    return 0.5 * (low + high)


def q_of_eta(eta, function=nu):
    eta_n = newtonian_equivalent(eta, function)
    total = 0.0
    for left, right in zip(PANELS[:-1], PANELS[1:]):
        v = 0.5 * (right - left) * NODE + 0.5 * (right + left)
        weight = 0.5 * (right - left) * NODE_WEIGHT
        v2 = v[:, None] ** 2
        xi = COSINE[None, :]
        argument = np.sqrt(eta_n ** 2 + v2 ** 2 + 2.0 * eta_n * v2 * xi)
        integrand = (function(argument) - 1.0) * (eta_n * (3.0 * xi - 5.0 * xi ** 3) + v2 * (1.0 - 3.0 * xi ** 2))
        total += float(np.sum(weight[:, None] * COSINE_WEIGHT[None, :] * integrand))
    return 1.5 * total


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    a0 = ctx.parameters["a0_m_s2"]
    q = q_of_eta(inputs["external_field_m_s2"] / a0)
    return {"quadrupole_q2_s2": -1.5 * q * a0 ** 1.5 / math.sqrt(inputs["gm_m3_s2"])}
