"""Expansion and initial conditions.

P5: one conserved fluid near equilibrium is Lambda plus pressureless matter, so the background is
flat Lambda-CDM's.  The distance integrals, the sound horizon of the photon-baryon plasma and the
cooling of the black body are then standard and are borrowed from status-quo's module.

P7 is this model's own: the next gradient order of the medium's action, l^2 R^2, makes the early
universe inflate (Starobinsky 1980), and the tilt and tensor amplitude of the fluctuations it leaves
follow from the number N of e-folds alone:  n_s = 1 - 2/N,  r = 12/N^2.
"""
import math

from pe_theory import borrow, observable

borrow("status-quo", "modules/cosmology.py", exclude=["cosmo.primordial_spectrum"])


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    # N is counted from the exit of the reference scale; a smaller scale left later, by ln(k / k_ref).
    reference_pivot_per_mpc = 0.05
    efolds = ctx.parameters["efolds"] - math.log(inputs["pivot_k_per_mpc"] / reference_pivot_per_mpc)
    spread = ctx.parameters["efolds_spread"]
    answer = {"n_s": 1 - 2 / efolds, "r": 12 / efolds ** 2}
    sigma = {"n_s": 2 * spread / efolds ** 2, "r": 24 * spread / efolds ** 3}
    return {name: answer[name] for name in ctx.outputs}, {"sigma": {name: sigma[name] for name in ctx.outputs}}
