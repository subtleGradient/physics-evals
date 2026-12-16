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
