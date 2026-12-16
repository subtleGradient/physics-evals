"""Rydberg's formula for the series of an alkali spectrum (1890).

Every series of lines is a difference of two terms, and the terms of one series follow

    term value = N0 / (n - delta)^2

with N0 the same for all series of all elements and delta a constant of the series.  N0 is today's
Rydberg energy for the mass of the nucleus; the four deltas (s, p, d, f) are declared parameters,
fitted on the dev split (derivations/fit_defects.py).  The two levels of a doublet get the same value.
"""
from pe_theory import Abstain, observable

DEFECTS = ("defect_s", "defect_p", "defect_d", "defect_f")
SODIUM = (11, 10)             # nuclear charge, core electrons


@observable("atom.valence_term_value")
def valence_term_value(inputs, ctx):
    if round(inputs["nuclear_charge"]) != SODIUM[0] or round(inputs["core_electrons"]) != SODIUM[1]:
        raise Abstain("out of scope: the constants of the series were fitted for sodium; the formula has none for another atom")
    l = round(inputs["l"])
    if l >= len(DEFECTS):
        raise Abstain("out of scope: no constant was fitted for this series (one measured level; a constant fitted to it would restate it)")
    constants = ctx.constants
    electron, nucleus = constants["m_e"], inputs["nuclear_mass_u"] * constants["m_u"]
    rydberg_ev = 0.5 * constants["alpha"] ** 2 * constants["c"] ** 2 * electron * nucleus / (electron + nucleus) / constants["e"]
    net_charge = inputs["nuclear_charge"] - inputs["core_electrons"]
    return {"term_value_ev": rydberg_ev * net_charge ** 2 / (inputs["n"] - ctx.parameters[DEFECTS[l]]) ** 2}
