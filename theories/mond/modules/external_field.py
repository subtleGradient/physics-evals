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

The functions take nu as an argument, so that a theory with another interpolating function can
borrow them.
"""
import math

from scipy.optimize import brentq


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
