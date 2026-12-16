"""Non-relativistic quantum mechanics of one and two electrons around a point nucleus.

One electron.  The Schroedinger equation in a Coulomb field has the levels of Bohr's model,
E_n = -(1/2) mu c^2 (Z alpha)^2 / n^2 with the reduced mass mu, whatever l and j.  The formula is
borrowed from theories/bohr.

Two electrons.  The non-relativistic Hamiltonian, solved by the Hylleraas variational calculation of
theories/status-quo/modules/atomic_twoelectron.py (borrowed), with the reduced-mass scaling and the
mass-polarization term (mu/M) <p1.p2>.  Of that module's answer this theory keeps the part that is
Schroedinger's and drops the rest: no Breit-Pauli terms of order alpha^2, no radiative terms of order
alpha^3, no higher orders.  For the levels 1s.nl with l >= 1 the borrowed routine is called with its
fine-structure constant set to zero, which removes its relativistic kinetic term and leaves first-order
penetration, exchange and core polarization.

What is missing is therefore of relative order (Z alpha)^2, from 5e-5 in hydrogen and helium to 2e-3 in
C5+.  The stated uncertainty covers the numerical truncation only, so that the missing physics shows as
a failure and not as a wide error bar.
"""
import math

from pe_theory import Abstain, borrow, observable

bohr = borrow("bohr", "modules/atomic.py", only=[])
bethe = borrow("status-quo", "modules/atomic_bethe.py", only=[])
two = borrow("status-quo", "modules/atomic_twoelectron.py", only=[])


observable("atom.level_energy")(bohr.level_energy)      # registered here, so that a borrower of this module can leave it out


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    electrons = round(inputs["electrons"])
    constants = ctx.constants
    if electrons == 1:
        return {"ionization_energy_ev": bohr.binding_joule(ctx, inputs, inputs["n"]) / constants["e"]}
    if electrons != 2:
        raise Abstain("atoms with more than two electrons are not implemented")
    z = inputs["nuclear_charge"]
    n, l, multiplicity = round(inputs["n"]), round(inputs["l"]), round(inputs["multiplicity"])
    if multiplicity not in (1, 3) or n <= l or (n == 1 and multiplicity == 3):
        raise Abstain(f"no 1s.nl level with n = {n}, l = {l}, multiplicity {multiplicity}")
    hartree_ev = constants["m_e"] * (constants["alpha"] * constants["c"]) ** 2 / constants["e"]
    nucleus_over_electron = inputs["nuclear_mass_u"] * constants["m_u"] / constants["m_e"]
    reduced = nucleus_over_electron / (1 + nucleus_over_electron)                 # mu / m_e
    scale = reduced * hartree_ev
    if l >= 1:
        binding, truncation = two.rydberg_binding(z, n, l, multiplicity, bethe, 0.0)
        return {"ionization_energy_ev": scale * binding}, {"sigma": {"ionization_energy_ev": scale * truncation}}
    if n > 2:
        # Higher s levels: the quantum defect of the computed 1s2s level of the same multiplicity, taken as
        # constant along the series (as the lender does).  Uncertainty: 1/Z of the shift from the hydrogenic value.
        anchor, _ = ionization_energy(dict(inputs, n=2), ctx)
        zeta = z - 1
        defect = 2 - zeta * math.sqrt(scale / (2 * anchor["ionization_energy_ev"]))
        value = scale * zeta ** 2 / (2 * (n - defect) ** 2)
        hydrogenic = scale * zeta ** 2 / (2 * n * n)
        return {"ionization_energy_ev": value}, {"sigma": {"ionization_energy_ev": abs(value - hydrogenic) / z}}
    values = two.state(z, *two.VARIATIONAL[(n, l, multiplicity)])
    atom = values["energy"] + reduced / nucleus_over_electron * values["p1p2"]
    ion = -z * z / 2
    truncation = abs(values["energy_smaller_basis"] - values["energy"])
    return {"ionization_energy_ev": scale * (ion - atom)}, {"sigma": {"ionization_energy_ev": scale * truncation}}
