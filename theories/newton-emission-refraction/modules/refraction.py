"""Newton's rule of refraction and density (Opticks, Book II, Part III, Prop. X).

In the emission theory a ray is bent by a force acting perpendicular to the surface of a body.  If the
ray enters at grazing incidence with speed 1 along the surface, the perpendicular speed it gains is
sqrt(n^2 - 1); its square, n^2 - 1, is Newton's "refractive power" ("the Square of BR, supposing CB an
unite"), and Prop. X states that it is "very nearly as the density" of the body, air having "the same
refractive Power in respect of its Density" as glass or crystal.  So

    (n^2 - 1) / density  is the same for a substance rare or dense.

What is ours: applying the rule colour by colour (Newton gives one index per body), and reading the
gas table between and slightly beyond its wavelengths with a smooth curve (a parabola in 1/wavelength^2
through all its points by least squares), which carries no physics.
"""
import numpy as np

from pe_theory import Abstain, observable


def smooth(wavelength_um, values, at_um):
    x = 1.0 / np.asarray(wavelength_um, dtype=float) ** 2
    if len(x) < 4:
        raise Abstain("the gas table is too short to read between its points")
    centre, width = x.mean(), x.std()
    fit = np.polyfit((x - centre) / width, np.asarray(values, dtype=float), 2)
    return np.polyval(fit, (1.0 / np.asarray(at_um, dtype=float) ** 2 - centre) / width)


def power(index):
    return np.asarray(index, dtype=float) ** 2 - 1.0


@observable("dielectric.liquid_index_from_gas")
def liquid_index_from_gas(inputs, ctx):
    gas = smooth(inputs["gas_wavelength_um"], power(1.0 + np.asarray(inputs["gas_refractivity"], dtype=float)), inputs["wavelength_um"])
    ratio = np.asarray(inputs["liquid_number_density_m3"], dtype=float) / float(inputs["gas_number_density_m3"])
    return {"refractive_index": np.sqrt(1.0 + gas * ratio).tolist()}


@observable("dielectric.condensed_dispersion_from_gas")
def condensed_dispersion_from_gas(inputs, ctx):
    gas_power = power(1.0 + np.asarray(inputs["gas_refractivity"], dtype=float))
    gas = smooth(inputs["gas_wavelength_um"], gas_power, inputs["wavelength_um"])
    reference = smooth(inputs["gas_wavelength_um"], gas_power, [float(inputs["reference_wavelength_um"])])[0]
    return {"refractive_index": np.sqrt(1.0 + power(inputs["reference_index"]) * gas / reference).tolist()}
