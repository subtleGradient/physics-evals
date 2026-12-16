# lib-pyscf: quantum chemistry on the smallest atoms

**What the code is.** [PySCF](https://pyscf.org) 2.15.1 (Sun, Berkelbach and others 2018): an open-source
quantum-chemistry package. It solves the non-relativistic Schroedinger equation of the electrons around
fixed point nuclei in a basis of Gaussian functions: Hartree-Fock, density functionals, coupled cluster,
configuration interaction. Python on compiled integral and linear-algebra libraries, installed from PyPI
(with h5py, which it needs).

**Who uses it.** Computational chemists and materials scientists; it is one of the standard engines for
method development and for machine-learning work on molecules.

**What it is asked.** The ground-state ionization energies of the atomic pack: one electron (H to C5+) and
two electrons (He, Li+ to C4+). modules/atoms.py builds the atom and the ion, asks PySCF for the total
energy of each (Hartree-Fock for one electron, CCSD for two, which is exact in the basis), and reports the
difference. The basis sets are the two largest correlation-consistent sets PySCF ships for these elements:
aug-cc-pVQZ and aug-cc-pV5Z for H and He, cc-pCVTZ and cc-pCVQZ for Li to C (no quintuple set is shipped
for Li and Be). The answer is the larger basis; the stated uncertainty is the change from the smaller to
the larger. That rule was fixed before the row was scored; it covers the truncation of the basis and
nothing else.

**Last run (no probes, 2026-12-15).** Every cell FAILS strictly, as it must against data good to parts in
10^9, and the closeness says where it stops:

| eval | answer | measured | strict | within the stated basis error? |
|---|---|---|---|---|
| atomic/helium-ionization | 24.5789 +- 0.0146 eV | 24.587389 | FAIL, closeness 40% | yes (chi2 0.34) |
| atomic/heliumlike-ionization (shown) | Li+ 75.604 +- 0.034, Be2+ 153.858 +- 0.037, B3+ 259.311 +- 0.045, C4+ 391.970 +- 0.055 | 75.640, 153.896, ... | FAIL, closeness 49% | Li, Be, B yes; C4+ 2.2 sigma |
| atomic/hydrogenlike-ionization (shown) | H 13.60555 +- 0.0013, He+ 54.4212 +- 0.0036, ... C5+ | 13.598434, 54.417766, ... | FAIL, closeness 40% | H no (5.6 sigma: the nuclear mass is missing), C5+ no (6.7 sigma: relativity is missing) |

It abstains on atomic/heliumlike-term-values (130 excited levels: a ground-state method with the shipped
Gaussian sets cannot describe Rydberg levels) and on everything outside atoms.

**What the row shows.** The chemist's Hamiltonian, as shipped, gives three to four digits of the energy
that binds the second electron of helium, and its own convergence estimate is honest about the fourth.
Beyond that the misses are physics the code's model leaves out and the row does not add: the motion of
the nucleus (5 parts in 10^4 in hydrogen), relativity (growing as Z^2), radiative corrections.
theories/quantum-mechanics and theories/status-quo carry those pieces and are scored on them.

**What it cannot do.** Levels to spectroscopic accuracy; anything with a moving nucleus, a photon or a
nucleon in it.

**What it costs.** libraries: [pyscf]: the package with its compiled libraries and basis-set tables (160 MB
installed), charged whole; './pe info -t lib-pyscf' prints the bits.

**Who is favoured.** Nobody: non-relativistic quantum mechanics, which theories/quantum-mechanics has.
