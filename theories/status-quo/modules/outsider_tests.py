"""Two textbook answers asked for by the tests of alternative theories (context th-outsider, 2026-12-15).

cosmo.time_dilation: in a Robertson-Walker metric light travels on null rays, a dt = dr (comoving).  Two
signals that leave the same comoving source dt_e apart cover the same comoving distance, so they arrive
dt_o apart with dt_o / a(t_o) = dt_e / a(t_e).  The same ratio of scale factors is the redshift of the
wavelength: 1 + z = a(t_o)/a(t_e).  Hence every interval at the source is seen stretched by 1 + z, whatever
the expansion history and the matter content.

matter.spontaneous_radiation: a stationary state of an isolated system is an eigenstate of the Hamiltonian of
matter plus radiation field, or decays to one by the known transitions, which are the radioactive background
the question excludes.  The Schroedinger evolution has no noise term that would shake charges: no further
emission.
"""
import numpy as np
from pe_theory import observable


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    ratio = 1.0 + np.asarray(inputs["z"], dtype=float)
    answer = {"duration_ratio": ratio, "aging_rate": 1.0 / ratio}
    return {name: answer[name] for name in ctx.outputs}


@observable("matter.spontaneous_radiation")
def spontaneous_radiation(inputs, ctx):
    return {"signal_counts": 0.0}


@observable("galaxy.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """Tolman: with conserved photons on null rays of a metric, the luminosity distance is (1 + z)^2 times the
    angular-diameter distance, so the bolometric surface brightness of a given object falls as (1 + z)^-4."""
    return {"sb_dimming_exponent": np.full(len(np.atleast_1d(inputs["z_high"])), 4.0)}
