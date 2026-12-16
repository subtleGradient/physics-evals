"""Expansion and initial conditions.

P5: one conserved fluid near equilibrium is Lambda plus pressureless matter, so the background is
flat Lambda-CDM's.  The distance integrals, the sound horizon of the photon-baryon plasma and the
cooling of the black body are then standard and are borrowed from status-quo's module.

P7 (the next gradient order, Starobinsky's inflation) gives the primordial spectrum; its slow roll and the
count of e-folds are in inflation.py, which the gravity module also uses.
"""
import numpy as np
from pe_theory import borrow, observable

import inflation

borrow("status-quo", "modules/cosmology.py", exclude=["cosmo.primordial_spectrum"])
# Tolman's test: light on the cone of one metric (P4) with photons conserved, so surface brightness falls as
# (1 + z)^-4 whatever the expansion history.  The status quo's statement.  LEDGER.md, late entries, second batch.
borrow("status-quo", "modules/outsider_tests.py", only=["galaxy.surface_brightness_dimming"])


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    # P1 with P5: a homogeneous medium expands by one scale factor, and a signal on its cone (P4) is stretched
    # by the same ratio of scale factors as its wavelength: every interval at the source is seen 1 + z longer.
    ratio = 1.0 + np.asarray(inputs["z"], dtype=float)
    answer = {"duration_ratio": ratio, "aging_rate": 1.0 / ratio}        # the eval asks for one or the other
    return {name: answer[name] for name in ctx.outputs}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    latest, earliest = inflation.efolds_bracket(ctx, inputs["pivot_k_per_mpc"])
    answer, low, high = (inflation.tilt_and_tensor_ratio(value) for value in ((latest + earliest) / 2, latest, earliest))
    sigma = {name: abs(high[name] - low[name]) / 2 for name in answer}       # the bracket of reheating, nothing else
    return {name: answer[name] for name in ctx.outputs}, {"sigma": {name: sigma[name] for name in ctx.outputs}}
