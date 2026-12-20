"""e+ e- -> mu+ mu- : forward-backward asymmetry from photon and Z exchange.  Additive module; owner: pk-hadrons.

Tree level, with the running alpha(s), the G_F-scheme Z propagator and the mixing
angle that modules/particle.py uses for e+ e- -> hadrons:

    d sigma / d cos(theta)  ~  F1 (1 + cos^2) + 2 F3 cos,       A_FB = 3 F3 / (4 F1),
    F1 = Qe^2 Qm^2 + 2 Qe Qm ve vm Re(chi) + (ve^2 + ae^2)(vm^2 + am^2) |chi|^2,
    F3 = 2 Qe Qm ae am Re(chi) + 4 ve ae vm am |chi|^2,
    chi = G_F M_Z^2 / (2 sqrt(2) pi alpha(s)) * s / (s - M_Z^2 + i M_Z Gamma_Z),
    v = T3 - 2 Q sin^2(theta), a = T3.

Left out: initial-state radiation (the question's cut on s'/s is not used: the
answer is for s' = s), box diagrams, and loop corrections to the couplings.
The first is the largest; its size is estimated as the change of the tree-level
asymmetry when s is lowered to the cut, times the fraction of events that
radiate appreciably (taken as the leading logarithm (2 alpha / pi) ln(s / m_e^2)).
"""
import math
import sys

import numpy as np
from pe_theory import Abstain, observable

CHARGE, ISOSPIN = -1, -1 / 2          # electron and muon alike


def _particle_module():
    for name, module in list(sys.modules.items()):
        if name.endswith("particle") and hasattr(module, "alpha_running") and hasattr(module, "weak_mixing"):
            return module
    raise Abstain("out of scope: needs alpha(s) and the mixing angle of status-quo's modules/particle.py, which is not loaded in this row")


def tree_asymmetry(s, ctx):
    c, particle = ctx.constants, _particle_module()
    m_z = c["m_Z"]
    sin2 = particle.weak_mixing(ctx)
    vector, axial = ISOSPIN - 2 * CHARGE * sin2, ISOSPIN
    chi = c["G_F"] * m_z ** 2 / (2 * math.sqrt(2) * math.pi * particle.alpha_running(s, ctx)) * s / (s - m_z ** 2 + 1j * m_z * c["Gamma_Z"])
    f1 = CHARGE ** 4 + 2 * CHARGE ** 2 * vector ** 2 * chi.real + (vector ** 2 + axial ** 2) ** 2 * np.abs(chi) ** 2
    f3 = 2 * CHARGE ** 2 * axial ** 2 * chi.real + 4 * vector ** 2 * axial ** 2 * np.abs(chi) ** 2
    return 3 * f3 / (4 * f1)


@observable("collider.muon_pair_asymmetry")
def muon_pair_asymmetry(inputs, ctx):
    c = ctx.constants
    s = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float)) ** 2
    value = tree_asymmetry(s, ctx)
    electron_gev = c["m_e"] * c["c"] ** 2 / (c["eV"] * 1e9)
    radiating = 2 * c["alpha"] / math.pi * np.log(s / electron_gev ** 2)
    at_cut = tree_asymmetry(s * float(inputs.get("min_s_prime_over_s", 1)), ctx)
    return {"afb": value}, {"sigma": {"afb": np.abs(at_cut - value) * radiating}}
