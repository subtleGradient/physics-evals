"""The valence electron of an alkali atom as a hydrogen electron: the closed shells screen the nucleus completely.

Outside a spherical core of N electrons the field is that of the charge Z - N.  If the valence electron never
entered the core, its levels would be those of hydrogen with that charge: E = Ry (Z - N)^2 / n^2, the same for
every l and j.  The two measured members given in the question are not used: the model has nothing to adjust.
"""
from pe_theory import observable


def rydberg_ev(constants, atomic_mass_u):
    """Rydberg energy for an electron bound to the ion of mass (atom - one electron), eV."""
    infinite = constants["m_e"] * (constants["c"] * constants["alpha"]) ** 2 / 2 / constants["e"]
    ion_mass = atomic_mass_u * constants["m_u"] - constants["m_e"]
    return infinite * ion_mass / (ion_mass + constants["m_e"])


def hydrogen_level(inputs, ctx):
    net_charge = inputs["nuclear_charge"] - inputs["core_electrons"]
    return {"binding_energy_ev": rydberg_ev(ctx.constants, inputs["atomic_mass_u"]) * net_charge ** 2 / inputs["n"] ** 2}


@observable("atom.series_member_binding_energy")
def series_member(inputs, ctx):
    return hydrogen_level(inputs, ctx)


@observable("atom.valence_level_binding_energy")
def valence_level(inputs, ctx):
    return hydrogen_level(inputs, ctx)


@observable("atom.valence_doublet_splitting")
def doublet(inputs, ctx):
    return {"splitting_ev": 0.0}          # one level per n: nothing in the model distinguishes the two J
