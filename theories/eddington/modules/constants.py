"""Eddington's counted constants.

Fine-structure constant.  A symmetric tensor in n dimensions has n(n + 1)/2 independent
components.  For the sixteen-dimensional space of two-particle wave functions that is
136; Eddington added one for the degree of freedom of the pair as a whole:
1/alpha = 16 * 17 / 2 + 1 = 137.

Mass ratio.  Proton and electron masses are the two roots of
    10 m^2 - 136 m m0 + m0^2 = 0,
where 10 = 4 * 5 / 2 counts the components in four dimensions and 136 those in sixteen.
The ratio of the roots does not depend on m0.
"""
import math

from pe_theory import observable


def components(dimensions):
    return dimensions * (dimensions + 1) // 2


@observable("constants.alpha")
def alpha(inputs, ctx):
    return {"alpha": 1 / (components(4 * 4) + 1)}


@observable("constants.proton_electron_mass_ratio")
def proton_electron_mass_ratio(inputs, ctx):
    a, b = components(4), components(4 * 4)
    root = math.sqrt(b * b - 4 * a)
    return {"ratio": (b + root) / (b - root)}
