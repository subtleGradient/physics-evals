"""P8, the one-body case: a single matter excitation around a Coulomb centre.

What the medium picture contains of quantum mechanics is one theorem (Madelung 1927): an irrotational
flow of a fluid with the second-gradient pressure of capillarity hbar^2 / (4 m^2 rho), whose phase is
compact (circulation in whole multiples of h / m), obeys the one-body Schroedinger equation and nothing
else.  Its stationary states around a charge Z e have

    E_n = - mu c^2 (Z alpha)^2 / (2 n^2),      mu = the reduced mass of the pair,

for every l and j: the flow is non-relativistic and carries no spin.  So intervals inside one shell
(fine structure, the Lamb shift) come out as zero, and that is answered, not declined.  The same holds
when the bound excitation is a muon: the level depends on n alone whatever the masses, so the 2S-2P
interval of a muonic atom is answered as zero too (no vacuum polarization, no size of the nucleus).  No uncertainty
is stated: what is missing is missing from the postulate, not left uncomputed by it.

Two electrons are one wave in six dimensions.  A flow in three dimensions does not reproduce it (it
gives the mean field of Hartree), so the model has no statement of its own there and declines.

hbar, alpha and the masses are consumed.  The formula is Bohr's and Schroedinger's; the cells are the
same as the rows 'bohr' and 'quantum-mechanics' give for one electron.
"""
from pe_theory import Abstain, observable


def binding_energy_joule(inputs, n, ctx):
    electron = ctx.constants["m_e"]
    nucleus = inputs["nuclear_mass_u"] * ctx.constants["m_u"]
    reduced = electron * nucleus / (electron + nucleus)
    coupling = inputs["nuclear_charge"] * ctx.constants["alpha"]
    return reduced * ctx.constants["c"] ** 2 * coupling ** 2 / (2.0 * n ** 2)


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    interval = binding_energy_joule(inputs, inputs["ref_n"], ctx) - binding_energy_joule(inputs, inputs["n"], ctx)
    return {"energy_cm1": interval / (ctx.constants["h"] * ctx.constants["c"]) / 100.0}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    if round(inputs["electrons"]) != 1:
        raise Abstain("two electrons are one wave in six dimensions; a flow in space gives only Hartree's mean field, "
                      "and the model has no statement of its own beyond quantum mechanics as it stands")
    return {"ionization_energy_ev": binding_energy_joule(inputs, inputs["n"], ctx) / ctx.constants["eV"]}


@observable("atom.muonic_lamb_shift")
def muonic_lamb_shift(inputs, ctx):
    # 2P and 2S are the same level of the flow (E_n above, for every l and j), whatever is bound and to what
    return {"lamb_shift_mev": 0.0}
