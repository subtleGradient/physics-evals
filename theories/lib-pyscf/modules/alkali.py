"""Adapter: the levels of one electron outside a closed-shell ion, put to PySCF as frozen-core Hartree-Fock.

What is run.  A restricted Hartree-Fock calculation of the closed-shell ion (Na+ for sodium) in the largest
correlation-consistent set PySCF ships for the element (cc-pVQZ, uncontracted).  The Fock operator of that ion
is then set up in the same set extended by even-tempered diffuse Gaussians of every angular momentum, and
diagonalized once: its unoccupied orbitals are the states of one more electron in the field of the frozen ion,
and minus their energies are the binding energies asked for (Koopmans).  The k-th unoccupied orbital of
angular momentum l is the level n = (number of occupied shells of that l) + l + k.

Why the extension.  The shipped sets have no functions wide enough for an excited (Rydberg) orbital, whose
radius grows as n^2.  The extension is the adapter's, not the library's: exponents continue each angular
momentum downwards by a constant ratio to a smallest exponent (two choices, DIFFUSE below).  The answer is
from the denser and wider extension; the stated uncertainty is the change between the two, which covers the
basis and nothing else.  A level whose orbital energy is not negative in both is declined.

Not in the model: correlation between the valence electron and the core (core polarization), relaxation of
the core, relativity (so both J of a doublet get one answer), the nuclear mass.
"""
import numpy
from pe_theory import Abstain, observable
from pyscf import gto, scf
from pyscf.scf import jk

SYMBOLS = {3: "Li", 11: "Na"}                        # elements for which the ion is a closed shell and cc-pVQZ is shipped
CORE_BASIS = "cc-pvqz"
DIFFUSE = ((2.0, 1e-5), (1.7, 1e-6))                  # (ratio between successive exponents, smallest exponent): coarse, fine
MAX_L = 4
_CACHE = {}


def _levels(charge_number, ratio, smallest):
    """{l: binding energies in Hartree of the unoccupied orbitals of the frozen ion, strongest first}, {l: occupied shells}."""
    key = (charge_number, ratio, smallest)
    if key in _CACHE:
        return _CACHE[key]
    symbol = SYMBOLS[charge_number]
    core_shells = gto.uncontract(gto.basis.load(CORE_BASIS, symbol))
    wide_shells = list(core_shells)
    for l in range(MAX_L + 1):
        present = [shell[1][0] for shell in core_shells if shell[0] == l]
        exponent = (min(present) if present else 1.0) / ratio
        while exponent >= smallest:
            wide_shells.append([l, [exponent, 1.0]])
            exponent /= ratio
    ion = gto.M(atom=f"{symbol} 0 0 0", basis={symbol: core_shells}, charge=1, spin=0, verbose=0)
    wide = gto.M(atom=f"{symbol} 0 0 0", basis={symbol: wide_shells}, charge=1, spin=0, verbose=0)
    hartree_fock = scf.RHF(ion)
    hartree_fock.conv_tol = 1e-11
    hartree_fock.kernel()
    if not hartree_fock.converged:
        raise Abstain("the Hartree-Fock calculation of the ion did not converge")
    density = hartree_fock.make_rdm1()
    coulomb = jk.get_jk((wide, wide, ion, ion), density, scripts="ijkl,lk->ij", intor="int2e", aosym="s4")
    exchange = jk.get_jk((wide, ion, ion, wide), density, scripts="ijkl,jk->il", intor="int2e", aosym="s1")
    fock = wide.intor("int1e_kin") + wide.intor("int1e_nuc") + coulomb - 0.5 * exchange
    overlap = wide.intor("int1e_ovlp")
    weight, vector = numpy.linalg.eigh(overlap)
    keep = weight > 1e-10
    transform = vector[:, keep] / numpy.sqrt(weight[keep])
    energy, rotated = numpy.linalg.eigh(transform.T @ fock @ transform)
    orbitals = transform @ rotated
    ao_l = numpy.concatenate([[wide.bas_angular(shell)] * ((2 * wide.bas_angular(shell) + 1) * wide.bas_nctr(shell))
                              for shell in range(wide.nbas)])
    occupied = ion.nelectron // 2
    character = [int(numpy.argmax([orbitals[ao_l == l, i] @ (overlap @ orbitals[:, i])[ao_l == l] for l in range(MAX_L + 1)]))
                 for i in range(len(energy))]
    core, bound = {}, {}
    for l in range(MAX_L + 1):
        core[l] = sum(1 for i in range(occupied) if character[i] == l) // (2 * l + 1)
        bound[l] = [-energy[i] for i in range(occupied, len(energy)) if character[i] == l][::2 * l + 1]
    _CACHE[key] = (bound, core)
    return _CACHE[key]


@observable("atom.valence_level_binding_energy")
def valence_level(inputs, ctx):
    charge_number, core_electrons = int(round(inputs["nuclear_charge"])), int(round(inputs["core_electrons"]))
    n, l = int(round(inputs["n"])), int(round(inputs["l"]))
    if charge_number not in SYMBOLS or core_electrons != charge_number - 1:
        raise Abstain("set up only for one electron outside the closed shells of Li+ or Na+")
    if l > MAX_L:
        raise Abstain("no basis functions of this angular momentum")
    hartree_ev = 2.0 * ctx.constants["R_inf"] * ctx.constants["h"] * ctx.constants["c"] / ctx.constants["e"]
    found = []
    for ratio, smallest in DIFFUSE:
        bound, core = _levels(charge_number, ratio, smallest)
        index = n - (core[l] + l + 1)
        if index < 0:
            raise Abstain("that shell is filled in the core")
        if index >= len(bound[l]) or bound[l][index] <= 0:
            raise Abstain("the diffuse basis does not hold a level this high")
        found.append(bound[l][index] * hartree_ev)
    coarse, fine = found
    return {"binding_energy_ev": fine}, {"sigma": {"binding_energy_ev": abs(fine - coarse)}}
