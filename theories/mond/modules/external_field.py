"""A point mass inside a uniform external field that dominates: the external-field effect of MOND.

The algebraic law of modules/galaxies.py says nothing about a system that falls in the field of
another.  A field equation is needed, and two are standard.  Both are nonlinear, so a uniform
external acceleration g_e changes the attraction inside a small system even without tides.

Quasi-linear form (QUMOND):   div g = div[ nu(|g_N| / a0) g_N ],  g_N the Newtonian field.
  Put g_N = g_Ne + g_1 with g_1 = -(G M / r^2) r-hat the field of the point mass, |g_1| << |g_Ne|.
  To first order  nu g_N = nu_e g_Ne + nu_e [ g_1 + K_e (e . g_1) e ],  e the direction of g_Ne and
  K_e = d ln nu / d ln g_N at g_Ne.  Gauss's theorem on a sphere around the mass gives the average
  of the radial component of g over the sphere as the average of  r-hat . nu g_N :
      <g_r> = -(G M / r^2) nu_e (1 + K_e <cos^2>) = -(G M / r^2) nu_e (1 + K_e / 3).
  This is Eq. (37) of Banik et al. 2024 (arXiv:2311.03436, PDF p.35), who cite Milgrom 2010.

Aquadratic-Lagrangian form (AQUAL):   div[ mu(|g| / a0) g ] = div g_N,  mu(x) nu(y) = 1 on the
  spherical relation x = y nu(y).  The same limit gives (Banik et al., Eq. 38)
      eta = atan(sqrt(L_e)) / (mu_e sqrt(L_e)),   L_e = d ln mu / d ln g at g_e,
  with (1 + L_e)(1 + K_e) = 1.

The same nonlinearity distorts the field of the point mass itself.  Far inside the radius where the
internal field equals a0 the leading distortion is a quadrupole aligned with the external field,

    Phi = -G M / r - (Q2 / 2) x^i x^j (e_i e_j - delta_ij / 3),      Q2 = -(3/2) q a0^(3/2) / sqrt(G M),

and in the quasi-linear form q is a double integral over the phantom density of the field equation
(Milgrom 2009, as printed in Hees et al. 2015, arXiv:1510.01369, Eqs. 10-12, PDF p.4-7):

    q(eta) = (3/2) Int_0^inf dv Int_-1^1 dxi (nu - 1) [ eta_N (3 xi - 5 xi^3) + v^2 (1 - 3 xi^2) ],
    nu = nu( sqrt(eta_N^2 + v^4 + 2 eta_N v^2 xi) ),      eta_N nu(eta_N) = eta = g_e / a0.

Both polynomials integrate to zero over xi, so any constant may replace the 1 in (nu - 1); nu(eta_N) is
used for v < 1, where nu tends to it, and 1 for v > 1, where nu tends to one.  For the aquadratic form
the same expression is an approximation that "slightly underestimates" Q2 (same paper, PDF p.7).
derivations/check_external_field.py compares both functions of this file with the tables of the two
papers.

The functions take nu as an argument, so that a theory with another interpolating function can
borrow them.  nu must accept numpy arrays.
"""
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

XI, WEIGHT = np.polynomial.legendre.leggauss(96)


def newtonian_equivalent(nu, g_external_over_a0):
    """y = g_Ne / a0 such that y nu(y) = g_e / a0: the Newtonian field that produces the external acceleration."""
    tiny, step = 1e-30, 1.0
    target = math.log(g_external_over_a0)
    return math.exp(brentq(lambda u: u + math.log(float(nu(math.exp(u)))) - target, math.log(tiny), target + step))


def log_slope(nu, y, step=1e-5):
    """K = d ln nu / d ln y, by a centred difference."""
    return (math.log(float(nu(y * math.exp(step)))) - math.log(float(nu(y * math.exp(-step))))) / (2.0 * step)


def boost_quasilinear(nu, g_external_over_a0):
    y = newtonian_equivalent(nu, g_external_over_a0)
    return float(nu(y)) * (1.0 + log_slope(nu, y) / 3.0)


def boost_aquadratic(nu, g_external_over_a0):
    y = newtonian_equivalent(nu, g_external_over_a0)
    slope = log_slope(nu, y)
    stretch = -slope / (1.0 + slope)                    # L_e, from (1 + L)(1 + K) = 1
    root = math.sqrt(stretch)
    return float(nu(y)) * math.atan(root) / root


def quadrupole_parameter(nu, g_external_over_a0):
    """Milgrom's dimensionless q (negative for the usual interpolating functions)."""
    eta_n = newtonian_equivalent(nu, g_external_over_a0)
    far = float(nu(eta_n))

    def ring(v):
        argument = np.sqrt(eta_n ** 2 + v ** 4 + 2.0 * eta_n * v * v * XI)
        constant = 1.0 if v > 1.0 else far
        bracket = eta_n * (3.0 * XI - 5.0 * XI ** 3) + v * v * (1.0 - 3.0 * XI ** 2)
        return float(np.sum(WEIGHT * (nu(argument) - constant) * bracket))

    inner = quad(ring, 0.0, 1.0, limit=200)[0]
    outer = quad(lambda s: ring(1.0 / s) / s ** 2, 0.0, 1.0, limit=200)[0]           # v = 1/s
    return 1.5 * (inner + outer)


def quadrupole_s2(nu, g_external, a0, gm):
    """Q2 in 1/s^2 for a central body of gravitational parameter gm (m^3/s^2)."""
    return -1.5 * quadrupole_parameter(nu, g_external / a0) * a0 ** 1.5 / math.sqrt(gm)
