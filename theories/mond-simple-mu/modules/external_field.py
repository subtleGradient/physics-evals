"""The simple interpolating function in the field of the Galaxy: the Sun's quadrupole and wide binaries.
Additive module (fixer-2, session 3, at the request of the reviewer audit-rows-b: both evals name this row under
selected_for and it had no answer on them).

The row's algebraic law mu(g/a0) g = g_N is stated for an isolated spherical mass and does not say what an external
field does.  ADDITIONAL POSTULATE, the same one theories/mond names for these two questions: Milgrom's QUMOND field
equation, div g = div[nu(|g_N|/a0) g_N], which reduces to the row's law in spherical symmetry with

    nu(y) = 1/2 + sqrt(1/4 + 1/y)         (the inverse of mu(x) = x/(1 + x): g = nu(g_N/a0) g_N).

The two integrals are not written again here: theories/mond/modules/solar_quadrupole.py (Milgrom's expression for the
quadrupole, as printed in Hees et al. 2016, arXiv:1510.01369, Eqs. 10-12) and theories/mond/modules/external_field.py
(the flux integral for the angle-averaged radial gravity of a binary) are borrowed and called with this row's nu and
this row's a0.  Borrowed code, declared (borrows: mond); the interpolating function is this row's.

derivations/check_external_field.py checks the borrowed quadrupole integral with a slowly decaying function of the
same family (nu_2 of the paper, Eq. 5a) against the row the paper prints for it in Table B1, and prints this row's
values; the paper's tables start at nu_2 and print no row for the simple function (nu_1).
"""
import math

import numpy as np
from pe_theory import borrow, observable

binaries = borrow("mond", "modules/external_field.py", exclude=["binary.internal_acceleration_ratio"])
quadrupole = borrow("mond", "modules/solar_quadrupole.py", exclude=["orbit.external_field_quadrupole"])


def nu(y):
    """g / g_N for mu(x) = x / (1 + x)."""
    return 0.5 + np.sqrt(0.25 + 1.0 / np.asarray(y, dtype=float))


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    a0 = ctx.parameters["a0_m_s2"]
    q = quadrupole.q_of_eta(inputs["external_field_m_s2"] / a0, nu)
    return {"quadrupole_q2_s2": -1.5 * q * a0 ** 1.5 / math.sqrt(inputs["gm_m3_s2"])}


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    a0 = ctx.parameters["a0_m_s2"]
    external = binaries.newtonian_equivalent(inputs["external_field_m_s2"] / a0, nu)
    internal = np.atleast_1d(np.asarray(inputs["internal_newtonian_acceleration_m_s2"], dtype=float)) / a0
    return {"log10_acceleration_ratio": [float(np.log10(binaries.boost(value, external, nu))) for value in internal]}
