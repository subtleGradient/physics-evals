"""The one scale of the medium and its yield law, shared by the galactic and the solar-system modules.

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


def yield_acceleration(ctx, redshift=0.0):
    """a0(z) in m/s^2.  P#L1677: 'a_0(z) = c^2 / [2 pi R_{h,0} (1+z)]'."""
    hubble_radius = ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"]
    return ctx.constants["c"] ** 2 / (2.0 * math.pi * hubble_radius * (1.0 + redshift))


def nu(y):
    """g / g_N as a function of y = g_N / a0 (departure F1)."""
    return 1.0 / (-np.expm1(-np.sqrt(y)))


def excess(g_newton, a0):
    """g - g_N = g_N / (exp(sqrt(g_N / a0)) - 1), written so that it underflows to zero quietly."""
    root = np.sqrt(np.asarray(g_newton, dtype=float) / a0)
    with np.errstate(over="ignore"):
        return g_newton / np.expm1(root)
