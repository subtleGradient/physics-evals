"""Massless neutrinos: the Standard Model as first written.

The lepton doublets contain a left-handed neutrino; there is no right-handed neutrino field.  A Dirac
mass term needs both, and a Majorana mass term for the left-handed field alone is forbidden by the
gauge symmetry at the renormalizable level (it would need a Higgs triplet or a dimension-five
operator, neither of which is in the theory).  So

    m1 = m2 = m3 = 0,      m_i^2 - m_j^2 = 0   for every pair.

With all masses equal, the mass states can be chosen to coincide with the flavour states: the mixing
matrix is unobservable and the mixing angles are not defined.  The theory answers the splittings and
abstains on the angles.
"""
from pe_theory import Abstain, observable

SPLITTINGS = ("dm2_21_ev2", "abs_dm2_3l_ev2")


@observable("neutrino.oscillation_parameters")
def oscillation_parameters(inputs, ctx):
    asked = [name for name in ctx.outputs if name in SPLITTINGS]
    if not asked or len(asked) != len(ctx.outputs):
        raise Abstain("with three massless neutrinos a mixing angle is not defined: no rotation among degenerate states is observable")
    return {name: 0.0 for name in asked}
