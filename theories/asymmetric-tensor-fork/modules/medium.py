"""The medium: its admittance around a body (K2) and in motion (K3), its one acceleration scale and its yield law (K4, F1).
Shared by every module that needs one of them.

Kept from the manuscripts (permalink base P:
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex ):

  a0(z) = c^2 / (2 pi R_h0 (1 + z))      yield acceleration, tied to the Hubble radius     P#L1670-L1677
  g -> g_N            for g_N >> a0       "free rotational state structured by Newtonian
                                          gravity"                                         P#L1681-L1682
  g -> sqrt(a0 g_N)   for g_N << a0       v^4 = a0 G M                                      P#L1711-L1716

Changed in the fork (departure F1).  The manuscripts switch abruptly between the two
regimes at r_t = sqrt(G M / a0) and call the matching "a constitutive boundary-matching
model" whose derivation is open (P#L1717).  The fork replaces the switch by a local,
smooth constitutive law with the same two limits and the same a0:

  g = g_N / (1 - exp(-sqrt(g_N / a0)))

The requirement behind the form: a yield is a threshold, so the departure from Newton
above the threshold must vanish faster than any power of a0/g_N (a power-law tail would
be seen in the solar system).  This function is the simplest one known to me with that
property and the two limits; it is also the fitting function of McGaugh, Lelli and
Schombert (2016), which its authors chose on the SPARC galaxies.  That choice is
therefore charged to the fork as data-informed (theory.yaml, 'charges'), not claimed
as a derivation.  No number is added: a0 is still c^2 / (2 pi R_h0).  What three alternatives with
the same limits do on the dev split is recorded in derivations/compare_yield_laws.out: the smooth
ones agree to 0.02 in the median chi2/n, so the galactic verdict does not hang on this form.
"""
import math

import numpy as np
from pe_geodesics import StaticMetric


def areal_metric(gm, c):
    """K2: ds^2 = -alpha_s^2 c^2 dt^2 + alpha_s^-2 dr^2 + r^2 dOmega^2 with alpha_s^2 = 1 - 2 G M / (r c^2), the line
    element the manuscripts print (sources in modules/gravity.py).  Shared by the static tests (modules/gravity.py) and
    by the binary pulsars (modules/dynamics.py)."""
    rs = 2 * gm / c ** 2
    return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r, "asymmetric tensor, areal line element")


def admittance(beta):
    """alpha_s = sqrt(1 - v^2/c^2), the temporal diagonal of a body that moves through the medium at v = beta c (K3):
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1429-L1438
    Clocks run at d tau = alpha_s dt and lengths along the motion are L_0 alpha_s (P#L2240)."""
    return np.sqrt(1.0 - np.square(beta))


def compose(beta_inner, beta_frame):
    """Speed, in units of c, of something that moves at beta_inner in a frame that itself moves at beta_frame along the
    same line.  It follows from the two factors of K3 (clocks alpha_s, rods alpha_s) and the isotropy of c once the null
    result is extended to every law (postulate R of LEDGER.md): this is the velocity addition of Lorentz, Poincare and
    Einstein, not a result of the fork."""
    return (beta_inner + beta_frame) / (1.0 + beta_inner * beta_frame)


def yield_acceleration(ctx, redshift=0.0):
    """a0(z) in m/s^2.  P#L1677: 'a_0(z) = c^2 / [2 pi R_{h,0} (1+z)]'."""
    hubble_radius = ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"]
    return ctx.constants["c"] ** 2 / (2.0 * math.pi * hubble_radius * (1.0 + redshift))


def nu(y):
    """g / g_N as a function of y = g_N / a0 (departure F1; the form is the declared parameter yield_law = exp)."""
    return 1.0 / (-np.expm1(-np.sqrt(y)))


def excess(g_newton, a0):
    """g - g_N = g_N / (exp(sqrt(g_N / a0)) - 1), written so that it underflows to zero quietly."""
    root = np.sqrt(np.asarray(g_newton, dtype=float) / a0)
    with np.errstate(over="ignore"):
        return g_newton / np.expm1(root)


def apparent_mass_slope(x):
    """d/dx of the apparent mass nu(1/x^2) inside radius x, for a point mass; x = r / sqrt(G M / a0), mass in units of M.
    Equals exp(-1/x) / (x (1 - exp(-1/x)))^2: zero near the body, one far outside (a flat rotation curve)."""
    x = np.asarray(x, dtype=float)
    with np.errstate(over="ignore", under="ignore", invalid="ignore", divide="ignore"):
        value = np.exp(-1.0 / x) / (x * np.expm1(-1.0 / x)) ** 2
    return np.where(np.isfinite(value), value, 1.0)


U = np.arange(0.0, 40.0, 0.01)            # r = R cosh(u) along the line of sight; both integrands fall as exp(-u)


def lensing_ratio(x):
    """4 G DeltaSigma(R) / g_N(R) for a point mass with the apparent mass of F1, R = x sqrt(G M / a0).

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
