"""Quarks bound by a colour-octet quantum of spin 0 (a Yukawa coupling psi-bar T^a psi phi^a).

The only change from QCD is the vertex: the unit matrix in place of gamma^alpha.  The tree-level machinery
(Dirac algebra, three-parton kinematics, the integral over the energy sharing) is the status quo's, borrowed;
what is this theory's own is the spin-0 vertex it asks that machinery for, and the mixture of vector and
axial currents at the given energy, on which a spin-0 emission depends and a spin-1 emission does not.
"""
import sys

import numpy as np
from pe_theory import Abstain, borrow, observable

tree = borrow("status-quo", "modules/qcd_tree.py")
sys.modules.setdefault("qcd_tree", tree)
machinery = borrow("status-quo", "modules/qcd.py", only=[])

GLUON_SPIN = 0
ELECTRON = (-1.0, -1 / 2)                                   # charge, weak isospin
QUARKS = [(2 / 3, 1 / 2), (-1 / 3, -1 / 2), (-1 / 3, -1 / 2), (2 / 3, 1 / 2), (-1 / 3, -1 / 2)]     # u d s c b


def current_weights(sqrt_s, ctx):
    """Weights of the vector-vector and axial-axial quark currents in e+ e- -> (photon, Z) -> q qbar X,
    summed over five massless flavours, unpolarized beams, orientation averaged."""
    m_z, width = ctx.constants["m_Z"], ctx.constants["Gamma_Z"]
    sin2 = 1 - (ctx.constants["m_W"] / m_z) ** 2
    s = sqrt_s ** 2
    chi = s / (s - m_z ** 2 + 1j * m_z * width) / (4 * sin2 * (1 - sin2))
    charge_e, isospin_e = ELECTRON
    v_e, a_e = isospin_e - 2 * charge_e * sin2, isospin_e
    vector = axial = 0.0
    for charge, isospin in QUARKS:
        v_q, a_q = isospin - 2 * charge * sin2, isospin
        vector += (charge_e * charge) ** 2 + 2 * charge_e * charge * v_e * v_q * chi.real + (v_e ** 2 + a_e ** 2) * v_q ** 2 * abs(chi) ** 2
        axial += (v_e ** 2 + a_e ** 2) * a_q ** 2 * abs(chi) ** 2
    return [(1.0, 0.0, vector), (0.0, 1.0, axial)]


@observable("jets.three_jet_energy_sharing")
def three_jet_energy_sharing(inputs, ctx):
    couplings = current_weights(float(np.atleast_1d(inputs["sqrt_s_gev"])[0]), ctx)
    values = np.array([machinery.mean_cos_ek(float(x1), GLUON_SPIN, couplings) for x1 in np.atleast_1d(inputs["x1_mean"])])
    return {"mean_cos_ek": values}, {"sigma": {"mean_cos_ek": ctx.parameters["next_order_relative"] * values}}


@observable("jets.three_jet_fraction_scaling")
def three_jet_fraction_scaling(inputs, ctx):
    raise Abstain("how the Yukawa coupling of a colour-octet scalar changes with energy was not computed for this row")
