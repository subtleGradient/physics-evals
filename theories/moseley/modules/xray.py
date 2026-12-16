"""Moseley's law for the K-alpha line (1913-14).

Moseley photographed the K lines of the elements from aluminium to gold and found the square root of the
frequency to be a straight line in the atomic number:

    nu = (3/4) nu_0 (Z - s)^2,    s = 1  for the K-alpha line,

nu_0 being the Rydberg frequency.  He read it with Bohr's theory as a jump from the second orbit to the first
around a charge Z - 1.  The 1 is not derived: it is the number that made his line straight through his data.
"""
from pe_theory import Abstain, observable


@observable("atom.k_alpha_xray")
def k_alpha(inputs, ctx):
    if "k_alpha1_ev" not in ctx.outputs:
        raise Abstain("Moseley's law gives one K-alpha frequency per element; it has no doublet")
    c = ctx.constants
    rydberg_ev = c["m_e"] * (c["c"] * c["alpha"]) ** 2 / 2 / c["e"]
    return {"k_alpha1_ev": rydberg_ev * (1 - 1 / 4) * (inputs["nuclear_charge"] - ctx.parameters["k_alpha_screening"]) ** 2}
