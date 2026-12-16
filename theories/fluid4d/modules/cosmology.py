"""Expansion and initial conditions.

P5: one conserved fluid near equilibrium is Lambda plus pressureless matter, so the background is
flat Lambda-CDM's.  The distance integrals, the sound horizon of the photon-baryon plasma and the
cooling of the black body are then standard and are borrowed from status-quo's module.

P7 is this model's own: the next gradient order of the medium's action, l^2 R^2, makes the early
universe inflate (Starobinsky 1980).  In slow roll on its potential V0 (1 - 1/x)^2, x = exp(sqrt(2/3) phi),

    epsilon = 4 / (3 (x - 1)^2),    eta = -4 (x - 2) / (3 (x - 1)^2),
    n_s = 1 - 6 epsilon + 2 eta,    r = 16 epsilon,
    N = (3/4) [(x - ln x) - (x_end - ln x_end)],    x_end = 1 + 2/sqrt(3)  (epsilon = 1),

so the tilt and the tensor amplitude follow from the number N of e-folds alone; to leading order
n_s = 1 - 2/N and r = 12/N^2.  (The formulas are machine-checked in derivations/lean.)
"""
import math

import numpy as np
from pe_theory import borrow, observable
from scipy.optimize import brentq

borrow("status-quo", "modules/cosmology.py", exclude=["cosmo.primordial_spectrum"])


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    # P1 with P5: a homogeneous medium expands by one scale factor, and a signal on its cone (P4) is stretched
    # by the same ratio of scale factors as its wavelength: every interval at the source is seen 1 + z longer.
    return {"duration_ratio": 1.0 + np.asarray(inputs["z"], dtype=float)}


def field_at(efolds):
    """x = exp(sqrt(2/3) phi) at which the scale left the horizon, N e-folds before the end of inflation."""
    end = 1 + 2 / math.sqrt(3)
    target = 4 * efolds / 3 + end - math.log(end)
    return brentq(lambda x: x - math.log(x) - target, end, 2 * target + end)


def tilt_and_tensor_ratio(efolds):
    x = field_at(efolds)
    epsilon = 4 / (3 * (x - 1) ** 2)
    eta = -4 * (x - 2) / (3 * (x - 1) ** 2)
    return {"n_s": 1 - 6 * epsilon + 2 * eta, "r": 16 * epsilon}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    # N is counted from the exit of the reference scale; a smaller scale left later, by ln(k / k_ref).
    reference_pivot_per_mpc = 0.05
    efolds = ctx.parameters["efolds"] - math.log(inputs["pivot_k_per_mpc"] / reference_pivot_per_mpc)
    spread = ctx.parameters["efolds_spread"]
    answer, low, high = (tilt_and_tensor_ratio(value) for value in (efolds, efolds - spread, efolds + spread))
    sigma = {name: abs(high[name] - low[name]) / 2 for name in answer}       # the spread of N, nothing else
    return {name: answer[name] for name in ctx.outputs}, {"sigma": {name: sigma[name] for name in ctx.outputs}}
