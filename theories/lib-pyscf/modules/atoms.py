"""Adapter: ground-state ionization energies of one- and two-electron atoms put to PySCF.

PySCF solves the non-relativistic Schroedinger equation of the electrons around a fixed point nucleus in a
finite basis of Gaussian functions.  For one electron the Hartree-Fock energy is exact in the basis; for two
electrons coupled-cluster with singles and doubles is (it is full configuration interaction).  The adapter
builds the atom and the ion, asks for the two total energies in each of two basis sets, and reports the
difference in the larger basis.  Its stated uncertainty is the change from the smaller basis to the larger:
the conventional estimate of what the finite basis leaves out, and of nothing else (the nuclear mass,
relativity and radiative corrections are not in the code's model and are not covered).
"""
from pe_theory import Abstain, observable
from pyscf import cc, gto, scf

SYMBOLS = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne"]
# The two largest correlation-consistent sets PySCF ships: for H and He the augmented quadruple and quintuple
# zeta; for Li to Ne the core-valence triple and quadruple zeta (the electrons asked about are 1s electrons).
BASES = {True: ("aug-cc-pvqz", "aug-cc-pv5z"), False: ("cc-pcvtz", "cc-pcvqz")}
_CACHE = {}


def _total_energy(charge_number, electrons, basis):
    """Total electronic energy in Hartree of the ground state with that many electrons (0, 1 or 2)."""
    if electrons == 0:
        return 0.0
    key = (charge_number, electrons, basis)
    if key not in _CACHE:
        atom = gto.M(atom=f"{SYMBOLS[charge_number - 1]} 0 0 0", basis=basis, charge=charge_number - electrons,
                     spin=electrons % 2, verbose=0)
        if electrons == 1:
            _CACHE[key] = float(scf.UHF(atom).run().e_tot)
        else:
            _CACHE[key] = float(cc.CCSD(scf.RHF(atom).run()).run().e_tot)
    return _CACHE[key]


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    charge_number, electrons = int(inputs["nuclear_charge"]), int(inputs["electrons"])
    if electrons not in (1, 2) or int(inputs["n"]) != 1 or int(inputs["l"]) != 0:
        raise Abstain("this row runs ground-state calculations of one and two electrons; an excited (Rydberg) level needs "
                      "basis functions the shipped Gaussian sets do not have")
    if not 1 <= charge_number <= len(SYMBOLS):
        raise Abstain("no basis set chosen for this element")
    hartree_ev = 2.0 * ctx.constants["R_inf"] * ctx.constants["h"] * ctx.constants["c"] / ctx.constants["e"]
    smaller, larger = ((_total_energy(charge_number, electrons - 1, basis) - _total_energy(charge_number, electrons, basis)) * hartree_ev
                       for basis in BASES[charge_number <= 2])
    return {"ionization_energy_ev": larger}, {"sigma": {"ionization_energy_ev": abs(larger - smaller)}}
