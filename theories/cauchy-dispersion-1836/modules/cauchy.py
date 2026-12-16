"""Cauchy's dispersion formula: n = A + B / wavelength^2.

Cauchy (1830-1836) gave the ether a granular structure: point molecules at a finite spacing, attracting
each other.  The wave speed of such a lattice depends on the ratio of the spacing to the wavelength, and
expanding in that ratio gives n as a series in 1 / wavelength^2.  The formula has no resonance: the index
rises smoothly and without limit as the wavelength shortens, and nothing in it knows where a substance
absorbs.  The two leading terms are the form in general use and the form used here; A and B are found
by least squares on the table given in the question.  (With a third term, C / wavelength^4, the formula is
still a polynomial in 1 / wavelength^2; the README gives what that variant does.)
"""
import numpy as np

from pe_theory import Abstain, observable

TERMS = 2      # A + B / wavelength^2


def series(wavelength_um, values, at_um, terms=TERMS):
    x = 1.0 / np.asarray(wavelength_um, dtype=float) ** 2
    if len(x) <= terms:
        raise Abstain("the table is too short to fix the coefficients of the series")
    centre, width = x.mean(), x.std()
    fit = np.polyfit((x - centre) / width, np.asarray(values, dtype=float), terms - 1)
    return np.polyval(fit, (1.0 / np.asarray(at_um, dtype=float) ** 2 - centre) / width)


@observable("gas.refractivity_extrapolation")
def refractivity_extrapolation(inputs, ctx):
    values = series(inputs["known_wavelength_um"], inputs["known_refractivity"], inputs["wavelength_um"])
    return {"refractivity": np.atleast_1d(values).tolist()}
