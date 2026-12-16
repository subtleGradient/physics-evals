"""Tired light in the static-universe reduction of ultraviolet surface brightness.  Additive module (helper pk-decisive).

The law (modules/surface_brightness.py): flux per solid angle falls as (1 + z)^1 in energy, so per unit
frequency (AB magnitudes) it does not depend on redshift.  P3: no evolution.  Matched samples would differ by zero.

But the eval's samples were matched with the distance c z / H0 (Lerner, Falomo & Scarpa), and this row's
distance is (c/H0) ln(1 + z).  In this row's geometry a galaxy at redshift z is nearer than the reduction
assumed by the factor f(z) = ln(1 + z) / z, so
  - it is less luminous than the reduction assumed, by 5 log10(1/f) magnitudes.  The distant sample of a pair
    is therefore drawn from intrinsically fainter galaxies than the nearby one, and fainter galaxies have
    lower surface brightness: + sb_per_mag_of_luminosity x 5 log10[f(z_low) / f(z_high)];
  - its radius, and the smallest radius the distant sample resolves, are smaller by f.  The distant sample
    then keeps small, bright galaxies that the nearby sample loses: + sb_per_dex_of_resolution x
    log10[f(z_high) / f(z_low)], a negative number.
Both sensitivities are the eval's inputs (the source's, measured on the nearby galaxies over a few tenths of
a magnitude).  Here they are extrapolated to two magnitudes and half a dex, and the sign of the second is a
reading, so the answer carries a stated uncertainty of half the correction.  OUR INFERENCE (stated: false).
"""
import numpy as np
from pe_theory import observable


def nearer_by(z):
    """Ratio of this row's distance to c z / H0."""
    z = np.asarray(z, dtype=float)
    return np.log1p(z) / z


@observable("cosmo.surface_brightness_matched_pairs")
def surface_brightness_matched_pairs(inputs, ctx):
    high, low = nearer_by(inputs["redshift_high"]), nearer_by(inputs["redshift_low"])
    luminosity = inputs["sb_per_mag_of_luminosity"] * 5.0 * np.log10(low / high)
    resolution = inputs["sb_per_dex_of_resolution"] * np.log10(high / low)
    correction = luminosity + resolution
    return {"sb_difference_mag": correction, "sigma": {"sb_difference_mag": 0.5 * np.abs(correction)}}
