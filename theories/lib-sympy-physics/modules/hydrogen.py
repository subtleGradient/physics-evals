"""Adapter: one-electron questions put to sympy.physics.hydrogen.

The library gives the energy of a level of a hydrogen-like atom from the Dirac equation for a point nucleus
of infinite mass, in Hartree atomic units, with its own built-in value of the speed of light in those units
(the inverse fine-structure constant, a literal in the library).  The adapter converts Hartree to the unit
the eval asks for and applies nothing else: no reduced mass, no nuclear size, no Lamb shift, because the
library has none.
"""
from pe_theory import Abstain, observable
from sympy.physics.hydrogen import E_nl_dirac


def _hartree(n, l, j, charge):
    n, l = int(n), int(l)
    return float(E_nl_dirac(n, l, spin_up=float(j) > l, Z=int(charge)))


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    charge = inputs["nuclear_charge"]
    if float(inputs.get("orbiting_particle_mass_me", 1.0)) != 1.0:
        raise Abstain("the library's functions are for an electron")
    interval = _hartree(inputs["n"], inputs["l"], inputs["j"], charge) - _hartree(inputs["ref_n"], inputs["ref_l"], inputs["ref_j"], charge)
    hartree_cm1 = 2.0 * ctx.constants["R_inf"] / 100.0
    return {"energy_cm1": interval * hartree_cm1}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    if int(inputs["electrons"]) != 1:
        raise Abstain("sympy.physics.hydrogen has one-electron atoms only")
    hartree_ev = 2.0 * ctx.constants["R_inf"] * ctx.constants["h"] * ctx.constants["c"] / ctx.constants["e"]
    return {"ionization_energy_ev": -_hartree(inputs["n"], inputs["l"], inputs["j"], inputs["nuclear_charge"]) * hartree_ev}
