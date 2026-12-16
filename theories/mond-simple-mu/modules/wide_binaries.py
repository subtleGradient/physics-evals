"""Wide binary stars in the field of the Galaxy, with the simple interpolating function.

mu(x) = x / (1 + x) in  mu(g/a0) g = g_N  is  nu(y) = 1/2 + sqrt(1/4 + 1/y)  in  g = nu(g_N/a0) g_N.
This is the function whose prediction Banik et al. 2024 (arXiv:2311.03436) test; the limit of a
dominant external field is computed by the module borrowed from theories/mond (both field equations).
"""
import math

from pe_theory import borrow, observable

external_field = borrow("mond", "modules/external_field.py", only=[])


def nu(y):
    return 0.5 + math.sqrt(0.25 + 1.0 / y)


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    ratio = inputs["external_acceleration_m_s2"] / ctx.parameters["a0_m_s2"]
    return {"gravity_boost": external_field.boost_quasilinear(nu, ratio)}
