"""TeVeS in the field of the Galaxy: the Sun's quadrupole and wide binaries.  Additive module (fixer-2, session 3, at
the request of the reviewer audit-rows-b: the Saturn eval names this row under selected_for and it had no answer).

In the quasi-static weak field the scalar of TeVeS obeys the Bekenstein-Milgrom (AQUAL) equation,
div[mu(|grad Phi|/a0) grad Phi] = 4 pi G rho; this module does NOT solve it.  It answers with the integrals of the
quasi-linear formulation (QUMOND), borrowed from theories/mond with the interpolating function and the a0 this row
already borrows from there, and states the direction of the error:

  * the quadrupole of the Sun's field: 'In Bekenstein-Milgrom MOND the quadrupole is somewhat larger' than in QUMOND
    (the docstring of mond's module, from Hees et al. 2016, arXiv:1510.01369, p.7; not re-read here), so the number
    returned is a lower bound in magnitude on what the row's own field equation gives;
  * wide binaries: mond's module records that Banik et al. 2024 find the two formulations to differ by about 1% in
    the boost.

Both cells are flagged approximate and borrowed.  Nothing is fitted.
"""
import math
import sys

import numpy as np
from pe_theory import borrow, observable

binaries = borrow("mond", "modules/external_field.py", exclude=["binary.internal_acceleration_ratio"])
quadrupole = borrow("mond", "modules/solar_quadrupole.py", exclude=["orbit.external_field_quadrupole"])


def nu(y):
    """The interpolating function of theories/mond, from its galaxies module as modules/galaxies.py borrowed it."""
    return sys.modules["borrowed_mond_galaxies"].nu(y)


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
