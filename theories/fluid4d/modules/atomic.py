"""P8: one-electron atoms as stationary states of a second-gradient fluid (Madelung).

Stationary states of a fluid with capillarity hbar^2/(4 m^2 rho) around a
Coulomb centre, its circulation quantized in units of h/m, have the energies

    E_n = - mu c^2 (Z alpha)^2 / (2 n^2),      mu = reduced mass,

the spectrum of the equivalent Schroedinger problem.  n counts radial nodes
plus circulation quanta, n = n_r + l + 1; it is not itself the circulation, and
the ground state does not flow: it is held up by the capillary pressure alone.

The fluid is non-relativistic and carries no spin: all levels of one n coincide.
The theory states that omission as its uncertainty: the neglected terms are of
relative order (Z alpha)^2.
"""
from pe_theory import Abstain, observable


def binding_energy_joule(inputs, n, ctx):
    electron = ctx.constants["m_e"]
    nucleus = inputs["nuclear_mass_u"] * ctx.constants["m_u"]
    reduced = electron * nucleus / (electron + nucleus)
    coupling = inputs["nuclear_charge"] * ctx.constants["alpha"]
    return reduced * ctx.constants["c"] ** 2 * coupling ** 2 / (2.0 * n ** 2)


def neglected_fraction(inputs, ctx):
    """Relative size of what a spinless non-relativistic flow leaves out."""
    return (inputs["nuclear_charge"] * ctx.constants["alpha"]) ** 2


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    if inputs["n"] == inputs["ref_n"]:
        raise Abstain("levels of one shell coincide in a spinless non-relativistic flow; the interval is outside the model")
    upper = binding_energy_joule(inputs, inputs["ref_n"], ctx) - binding_energy_joule(inputs, inputs["n"], ctx)
    per_cm = upper / (ctx.constants["h"] * ctx.constants["c"]) / 100.0
    scale = binding_energy_joule(inputs, min(inputs["n"], inputs["ref_n"]), ctx) / (ctx.constants["h"] * ctx.constants["c"]) / 100.0
    return {"energy_cm1": per_cm}, {"sigma": {"energy_cm1": neglected_fraction(inputs, ctx) * scale}}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    if inputs["electrons"] != 1:
        raise Abstain("two electrons are a flow in six dimensions, not in space; the model has no statement yet")
    energy = binding_energy_joule(inputs, inputs["n"], ctx) / ctx.constants["eV"]
    return {"ionization_energy_ev": energy}, {"sigma": {"ionization_energy_ev": neglected_fraction(inputs, ctx) * energy}}
