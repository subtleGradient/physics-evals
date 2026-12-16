"""Light as a transverse wave in a continuous elastic medium with no structure.

In a uniform elastic solid the speed of a transverse wave is sqrt(rigidity / density) at every
wavelength (Fresnel; Navier, Green and Stokes for the elastic solid).  A transparent body is a region
where the medium's density or rigidity differs; nothing in it has a length or a period of its own, so
its refractive index is one number, the same for every colour.

Answers:
  the index of a condensed phase at any wavelength is its index at the reference wavelength;
  the refractivity of a gas at a shorter wavelength is its refractivity at long wavelengths, for which
  the mean of the table given in the question is taken (the table itself disperses, which this picture
  cannot represent; the mean is the least-squares constant).
Declined: how the index depends on how much matter is present (the picture has no atoms).
"""
import numpy as np

from pe_theory import Abstain, observable


@observable("dielectric.condensed_dispersion_from_gas")
def condensed_dispersion_from_gas(inputs, ctx):
    return {"refractive_index": np.atleast_1d(np.asarray(inputs["reference_index"], dtype=float)).tolist()}


@observable("gas.refractivity_extrapolation")
def refractivity_extrapolation(inputs, ctx):
    constant = float(np.mean(np.asarray(inputs["known_refractivity"], dtype=float)))
    return {"refractivity": [constant] * len(np.atleast_1d(inputs["wavelength_um"]))}


@observable("dielectric.liquid_index_from_gas")
def liquid_index_from_gas(inputs, ctx):
    raise Abstain("out of scope: a continuous medium without atoms has no rule relating the index to the amount of matter")


@observable("gas.refractivity")
def gas_refractivity(inputs, ctx):
    raise Abstain("out of scope: a continuous medium without atoms has no account of why a gas refracts by the amount it does")
