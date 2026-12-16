"""PySCF answering the ionization energies of one- and two-electron atoms and ions.

The calculation a quantum chemist would run: a clamped point nucleus, the spin-free exact-two-component
(X2C) one-electron Hamiltonian for relativity, a Gaussian basis, Hartree-Fock, and configuration
interaction with single and double excitations, which is exact within the basis for two electrons.  The
ionization energy is the energy of the one-electron ion minus that of the two-electron one in the same
basis.  Not included, because the code does not have them: the motion of the nucleus (the reduced mass,
5 parts in 10 000 for hydrogen), the Breit interaction, the Lamb shift, the finite nuclear size.  The
nuclear mass and radius in the request are ignored.

The basis is the adapter's recipe, not fitted to any data: even-tempered primitive Gaussians
(exponents in geometric progression, built by pyscf.gto.etbs), 14 s, 8 p, 5 d and 3 f shells, every
exponent scaled with the square of the nuclear charge so that one recipe serves every ion.  The numbers
that define it are in RECIPE below.
"""
import numpy as np
from pe_theory import observable, Abstain

try:
    from pyscf import gto, scf, ci
    from pyscf.data import nist, elements
except Exception as error:  # the virtualenv is absent
    gto = None
    _WHY = f"library not installed: pyscf ({type(error).__name__}); see docs/ENGINEERING.md"

RECIPE = [(0, 14, 0.03, 2.3), (1, 8, 0.1, 2.4), (2, 5, 0.2, 2.5), (3, 3, 0.4, 2.6)]   # (l, count, smallest exponent / Z^2, ratio)
_CACHE = {}


def _atom(charge, electrons):
    symbol = elements.ELEMENTS[charge]
    basis = []
    for angular, count, smallest, ratio in RECIPE:
        basis += gto.etbs([(angular, count, smallest * charge * charge, ratio)])
    atom = gto.Mole()
    atom.atom = [[symbol, (0.0, 0.0, 0.0)]]
    atom.basis = {symbol: basis}
    atom.charge = charge - electrons
    atom.spin = electrons % 2
    atom.verbose = 0
    atom.build()
    return atom


def _energy(charge, electrons):
    """Ground-state energy in hartree of the atom or ion with this nuclear charge and one or two electrons."""
    key = (charge, electrons)
    if key not in _CACHE:
        atom = _atom(charge, electrons)
        if electrons == 1:
            field = scf.UHF(atom).x2c()
            field.kernel()
            _CACHE[key] = float(field.e_tot)
        else:
            field = scf.RHF(atom).x2c()
            field.kernel()
            correlated = ci.CISD(field)
            correlated.conv_tol = 1e-10
            correlated.kernel()
            _CACHE[key] = float(correlated.e_tot)
    return _CACHE[key]


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    if gto is None:
        raise Abstain(_WHY)
    charge, electrons = int(inputs["nuclear_charge"]), int(inputs["electrons"])
    if electrons not in (1, 2):
        raise Abstain("out of scope: the adapter runs one- and two-electron systems only")
    if int(inputs["n"]) != 1 or int(inputs["l"]) != 0:
        raise Abstain("out of scope: excited levels need diffuse basis functions and excited-state roots that this recipe does not have")
    if electrons == 2 and int(inputs.get("multiplicity", 1)) != 1:
        raise Abstain("out of scope: only the singlet ground level is computed")
    removed = 0.0 if electrons == 1 else _energy(charge, 1)
    return {"ionization_energy_ev": (removed - _energy(charge, electrons)) * nist.HARTREE2EV}


# ---- the valence electron of an alkali atom: orbitals of the closed-shell ion ---------------------------------

VALENCE_RECIPE = [(0, 22, 2e-4, 2.4), (1, 16, 2e-4, 2.4), (2, 11, 2e-4, 2.4), (3, 8, 2e-4, 2.4), (4, 6, 2e-4, 2.4)]   # (l, count, smallest exponent, ratio)
HIGHEST_N = 6             # the most diffuse Gaussian reaches about 70 bohr: enough for n up to 6, not beyond
NEON_CORE = {0: 2, 1: 1}  # occupied shells per angular momentum in a core of ten electrons: 1s 2s, 2p
_ION = {}


def _ion_orbital_energies(charge):
    """Hartree-Fock for the closed-shell ion; returns {l: sorted distinct orbital energies in hartree}."""
    if charge not in _ION:
        symbol = elements.ELEMENTS[charge]
        basis = []
        for angular, count, smallest, ratio in VALENCE_RECIPE:
            basis += gto.etbs([(angular, count, smallest, ratio)])
        ion = gto.Mole()
        ion.atom = [[symbol, (0.0, 0.0, 0.0)]]
        ion.basis = {symbol: basis}
        ion.charge = 1
        ion.spin = 0
        ion.verbose = 0
        ion.build()
        field = scf.RHF(ion)
        field.conv_tol = 1e-10
        field.kernel()
        if not field.converged:
            raise RuntimeError("Hartree-Fock for the ion did not converge")
        letters = "spdfg"
        ao_angular = np.array([letters.index(next(ch for ch in label[2] if ch in letters)) for label in ion.ao_labels(fmt=False)])
        overlap, orbitals = field.get_ovlp(), field.mo_coeff
        by_angular = {}
        for index, energy in enumerate(field.mo_energy):
            weights = [float(np.einsum("i,ij,j->", orbitals[:, index] * (ao_angular == angular), overlap, orbitals[:, index]))
                       for angular in range(len(letters))]
            by_angular.setdefault(int(np.argmax(weights)), []).append(float(energy))
        _ION[charge] = {angular: sorted(set(round(energy, 8) for energy in energies)) for angular, energies in by_angular.items()}
    return _ION[charge]


@observable("atom.valence_term_value")
def valence_term_value(inputs, ctx):
    """Binding energy of the single valence electron of an alkali atom in the level (n, l): minus the energy
    of the corresponding empty orbital of the closed-shell ion in Hartree-Fock (the electron moves in the
    field of the frozen core).  No core polarization, no correlation with the core, no spin-orbit splitting:
    both members of a doublet get the same value."""
    if gto is None:
        raise Abstain(_WHY)
    charge, core = int(inputs["nuclear_charge"]), int(inputs["core_electrons"])
    n, angular = int(inputs["n"]), int(inputs["l"])
    if core != 10 or charge != 11:
        raise Abstain("out of scope: the basis recipe was written for a ten-electron core of sodium")
    if n > HIGHEST_N:
        raise Abstain(f"out of scope: the Gaussian basis does not reach levels above n = {HIGHEST_N}")
    levels = _ion_orbital_energies(charge).get(angular, [])
    index = n - angular - 1                      # orbitals of one l, in order of energy, are n = l+1, l+2, ...
    if index < NEON_CORE.get(angular, 0) or index >= len(levels) or levels[index] >= 0.0:
        raise Abstain("out of scope: no bound empty orbital of the ion corresponds to this level")
    return {"term_value_ev": -levels[index] * nist.HARTREE2EV}
