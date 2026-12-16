"""The valence electron of an alkali atom as a Bohr orbit around a completely screened nucleus.

Bohr's argument of 1913 for the spectra of other elements: an electron far outside the rest of the atom
moves in the field of the nucleus less the other electrons, a net charge of one unit, and so has the
levels of hydrogen; that is why Rydberg's constant is the same for all elements.  Applied to every
level, near or far:

    term value = Ry_M (Z - N_core)^2 / n^2,

Ry_M being the Rydberg energy for the mass of the nucleus.  The same for every l and j.
"""
from pe_theory import observable


@observable("atom.valence_term_value")
def valence_term_value(inputs, ctx):
    constants = ctx.constants
    electron, nucleus = constants["m_e"], inputs["nuclear_mass_u"] * constants["m_u"]
    rydberg_joule = 0.5 * (constants["alpha"] * constants["c"]) ** 2 * electron * nucleus / (electron + nucleus)
    net_charge = inputs["nuclear_charge"] - inputs["core_electrons"]
    return {"term_value_ev": rydberg_joule * net_charge ** 2 / inputs["n"] ** 2 / constants["e"]}
