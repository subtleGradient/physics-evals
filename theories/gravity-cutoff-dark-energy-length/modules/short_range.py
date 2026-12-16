"""Gravity cut off below the dark-energy length: the benchmark that the Eot-Wash experiment of 2006 was aimed at.

Kapner et al. (arXiv:hep-ph/0611184, p.1): the dark-energy density "rho_d ~ 3.8 keV/cm^3 ... corresponds to
a distance lambda_d = (hbar c / rho_d)^(1/4) ~ 85 um that may represent a fundamental length scale of
gravity.  ... Sundrum has suggested that this huge discrepancy (the 'cosmological constant problem') could
be resolved if the graviton were a 'fat' object with a size comparable to lambda_d ...  His scenario
implies that the gravitational force would weaken for objects separated by distances s <~ lambda_d."

What is computed here.  lambda_d from the quoted density and the constants hbar, c, eV.  The weakening is
given the form the experiment tested, one exponential of gravitational strength that switches the
attraction off at short distance:

    V(r) = V_Newton(r) [1 - exp(-r / lambda_d)].

The form and the strength -1 are a benchmark of ours (Sundrum's paper is not on this machine and no formula
of his is used); the observable is marked stated: false.  The eval asks for the summed strength of the
terms of range at least lambda: -1 when lambda <= lambda_d, else 0.
"""
from pe_theory import observable


def dark_energy_length_m(ctx):
    ev = ctx.constants["eV"]
    density_j_m3 = ctx.parameters["dark_energy_density_kev_cm3"] * 1.0e3 * ev * 1.0e6
    return (ctx.constants["hbar"] * ctx.constants["c"] / density_j_m3) ** 0.25


@observable("gravity.yukawa_strength")
def yukawa_strength(inputs, ctx):
    strength = -1.0 if inputs["range_m"] <= dark_energy_length_m(ctx) else 0.0
    return {"yukawa_strength": strength}
