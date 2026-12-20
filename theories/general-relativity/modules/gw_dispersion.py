"""Dispersion of gravitational waves in vacuum.  Additive module (helper pk-gravity2b, session 3).

Chain.  Linearized Einstein equations in vacuum, harmonic gauge: the trace-reversed perturbation obeys the
wave equation of the background metric, box h = 0.  A plane wave exp(i(k.x - w t)) solves it when w = c |k|,
for every frequency: E^2 = p^2 c^2 with no further term.  There is no length or mass in the equation from
which a term A p^alpha with alpha other than 2 could be built, so A_alpha = 0 for every alpha.  On the
expanding background all frequencies are redshifted alike and follow the same null geodesics (geometric
optics; corrections are of the order of (wavelength / curvature radius)^2, below 1e-30 for these waves).

This is the same statement as this row's answer to gw.speed (modules/dynamics.py), asked per frequency.
The answer does not depend on the input; the harness flags it insensitive, which is the honest description.
"""
from pe_theory import observable


@observable("gw.dispersion_amplitude")
def dispersion_amplitude(inputs, ctx):
    return {"dispersion_amplitude": 0.0}
