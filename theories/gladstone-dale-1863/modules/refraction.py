"""The rule of Gladstone and Dale (1863): (n - 1) / density is a constant of the substance.

An empirical rule, found on liquids at different temperatures; no derivation was offered.  Here it is
applied across the change from gas to liquid, and colour by colour.  The gas table is read between and
slightly beyond its wavelengths with a parabola in 1/wavelength^2 through all its points (least squares).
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


@observable("dielectric.liquid_index_from_gas")
def liquid_index_from_gas(inputs, ctx):
    gas = smooth(inputs["gas_wavelength_um"], inputs["gas_refractivity"], inputs["wavelength_um"])
    ratio = np.asarray(inputs["liquid_number_density_m3"], dtype=float) / float(inputs["gas_number_density_m3"])
    return {"refractive_index": (1.0 + gas * ratio).tolist()}


@observable("dielectric.condensed_dispersion_from_gas")
def condensed_dispersion_from_gas(inputs, ctx):
    gas = smooth(inputs["gas_wavelength_um"], inputs["gas_refractivity"], inputs["wavelength_um"])
    reference = smooth(inputs["gas_wavelength_um"], inputs["gas_refractivity"], [float(inputs["reference_wavelength_um"])])[0]
    return {"refractive_index": (1.0 + (np.asarray(inputs["reference_index"], dtype=float) - 1.0) * gas / reference).tolist()}
