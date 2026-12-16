"""Optical constants of a metal from Drude's free-electron model.

Free electrons of number density N, charge e and mass m, driven by a field E exp(-i w t) and
stopped by collisions at a rate g, obey m dv/dt = -e E - m g v.  Their current is
j = (N e^2/m) E / (g - i w), and Maxwell's equations for a medium carrying that current give the
dielectric function

    eps(w) = 1 - wp^2 / (w^2 + i w g),        wp^2 = N e^2 / (eps0 m),

and the complex refractive index n + i k = sqrt(eps).  Frequencies are kept in units of
1/wavelength; the model has no other scale.

The two numbers wp and g belong to the metal and are not computed here.  Every given point (n, k)
determines both in closed form: with eps1 = n^2 - k^2 and eps2 = 2 n k,

    g = w eps2 / (1 - eps1),        wp^2 = (1 - eps1) (w^2 + g^2).

The medians over the given points are used.  Nothing else is adjusted.
"""
import cmath

import numpy as np

from pe_theory import Abstain, observable


def drude_parameters(frequency, n, k):
    eps1, eps2 = n * n - k * k, 2.0 * n * k
    usable = (eps1 < 1.0) & (eps2 > 0.0)
    if not np.any(usable):
        raise Abstain("the given points do not look like a metal (the real part of the dielectric function is not below 1)")
    damping = frequency[usable] * eps2[usable] / (1.0 - eps1[usable])
    plasma_squared = (1.0 - eps1[usable]) * (frequency[usable] ** 2 + damping ** 2)
    return float(np.median(plasma_squared)), float(np.median(damping))


@observable("optics.metal_index_extrapolation")
def metal_index(inputs, ctx):
    given = 1.0 / np.asarray(inputs["given_wavelength_um"], dtype=float)
    n = np.asarray(inputs["given_refractive_index"], dtype=float)
    k = np.asarray(inputs["given_extinction_coefficient"], dtype=float)
    if len(given) < 1:
        raise Abstain("the plasma frequency and collision rate of the metal are read from measured points; none was given")
    plasma_squared, damping = drude_parameters(given, n, k)
    answers = [cmath.sqrt(1.0 - plasma_squared / (w * w + 1j * w * damping)) for w in 1.0 / np.asarray(inputs["target_wavelength_um"], dtype=float)]
    return {"refractive_index": [value.real for value in answers], "extinction_coefficient": [value.imag for value in answers]}
