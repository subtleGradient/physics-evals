"""The one scale of the medium and its yield law, shared by the galactic and the solar-system modules.

Kept from the manuscripts (permalink base P:
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex ):

  a0(z) = c^2 / (2 pi R_h0 (1 + z))      yield acceleration, tied to the Hubble radius     P#L1670-L1677
  g = g_N             for g_N >= a0       "free rotational state structured by Newtonian
                                          gravity" (Zone 1)                                 P#L1681-L1682
  g = sqrt(a0 g_N)    for g_N <  a0       the plateau v^4 = a0 G M (Zone 2)                 P#L1711-L1716

Read point by point (departure F1 since 0.3).  The manuscripts switch from Zone 1 to Zone 2 once
per galaxy, at r_t = sqrt(G M / a0) with the whole baryonic mass, and call the matching "a
constitutive boundary-matching model" whose derivation is open (P#L1717).  The fork applies the
same two regimes and the same threshold at every point: a yield is a local threshold, so the
medium yields wherever the Newtonian acceleration falls below a0.  The law is continuous at
g_N = a0 and adds no number.  It is the reading the extraction itself uses for the radial
acceleration relation (theories/asymmetric-tensor, galaxy.radial_acceleration), here applied to
every galactic observable alike.

Until 0.2 the fork used a smooth function between the two regimes, nu(y) = 1/(1 - exp(-sqrt(y))),
which is McGaugh, Lelli and Schombert's (2016) fit to SPARC; with a field equation for bound
systems inside a galaxy it became quasi-linear MOND.  Both were imports from another theory and
were removed on 2026-12-20 (docs/DECOMPOSITION.md, "No bolt-ons").  This reading was known to
score worse than the smooth function on SPARC when it was chosen (derivations/yield_law_readings.out).
"""
import math

import numpy as np


def yield_acceleration(ctx, redshift=0.0):
    """a0(z) in m/s^2.  P#L1677: 'a_0(z) = c^2 / [2 pi R_{h,0} (1+z)]'."""
    hubble_radius = ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"]
    return ctx.constants["c"] ** 2 / (2.0 * math.pi * hubble_radius * (1.0 + redshift))


def nu(y):
    """g / g_N as a function of y = g_N / a0: 1 in Zone 1 (y >= 1), 1/sqrt(y) in Zone 2 (y < 1)."""
    y = np.asarray(y, dtype=float)
    with np.errstate(divide="ignore"):
        return np.where(y >= 1.0, 1.0, 1.0 / np.sqrt(np.maximum(y, 1e-300)))


def excess(g_newton, a0):
    """g - g_N: exactly zero in Zone 1, sqrt(a0 g_N) - g_N below the threshold."""
    g_newton = np.asarray(g_newton, dtype=float)
    return np.where(g_newton >= a0, 0.0, np.sqrt(a0 * g_newton) - g_newton)


def apparent_mass_slope(x):
    """d/dx of the apparent mass nu(1/x^2) inside radius x, for a point mass; x = r / sqrt(G M / a0), mass in units of M.
    The apparent mass is 1 inside the threshold radius and x outside it, so the slope is 0 then 1 (a flat rotation curve)."""
    return np.where(np.asarray(x, dtype=float) > 1.0, 1.0, 0.0)


U = np.arange(0.0, 40.0, 0.001)           # r = R cosh(u) along the line of sight; both integrands fall as exp(-u)


def lensing_ratio(x):
    """4 G DeltaSigma(R) / g_N(R) for a point mass with the apparent mass of the yield law, R = x sqrt(G M / a0).

    Thin lens, spherical apparent mass m(r) (units of M), r = R cosh(u):
        mass inside the cylinder   m_2D(R) = m(R) + Int_0^inf m'(r) (1 - tanh u) R sinh u du
        column at R                pi R^2 Sigma(R) = (R / 2) Int_0^inf m'(r) / cosh u du
        4 G DeltaSigma / g_N       = (4 / pi) [m_2D(R) - pi R^2 Sigma(R)]
    A bare point mass gives 4/pi."""
    x = np.atleast_1d(np.asarray(x, dtype=float))[:, None]
    slope = apparent_mass_slope(x * np.cosh(U)[None, :])
    step = U[1] - U[0]

    def integral(values):
        return step * (np.sum(values, axis=1) - 0.5 * (values[:, 0] + values[:, -1]))

    inside = nu(1.0 / x[:, 0] ** 2) + x[:, 0] * integral(slope * (1.0 - np.tanh(U)) * np.sinh(U))
    column = 0.5 * x[:, 0] * integral(slope / np.cosh(U))
    return (4.0 / math.pi) * (inside - column)
