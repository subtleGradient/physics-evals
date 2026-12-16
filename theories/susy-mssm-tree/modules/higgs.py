"""The light Higgs boson of the minimal supersymmetric standard model at tree level.

Supersymmetry fixes the Higgs quartic coupling to (g^2 + g'^2)/8.  Minimizing the two-doublet
potential gives, for the lighter neutral scalar,

    m_h <= m_Z |cos 2 beta| <= m_Z,

with equality when the second doublet is heavy (the decoupling limit).  This was the prediction
quoted through the 1980s, before the top quark was known to be heavy enough for its loop to
matter.  The answer is the bound's value at the declared tan beta, in the decoupling limit: the
largest mass the tree-level model allows there.
"""
from pe_theory import Abstain, observable


@observable("particle.mass")
def particle_mass(inputs, ctx):
    if inputs["particle"] != "H":
        raise Abstain("only the light Higgs mass is constrained by supersymmetry here")
    tan_beta = ctx.parameters["tan_beta"]
    return {"mass_gev": ctx.constants["m_Z"] * abs((1 - tan_beta ** 2) / (1 + tan_beta ** 2))}
