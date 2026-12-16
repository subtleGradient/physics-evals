# eng-pyscf: PySCF behind an adapter

**What it is.** [PySCF](https://pyscf.org) 2.15.1 (Apache-2.0; Sun and others 2018, 2020) is an
open-source quantum chemistry package: Hartree-Fock, density-functional theory, coupled cluster,
configuration interaction and multireference methods for molecules and solids. Chemists and materials
scientists use it for reaction energies, spectra and method development.

**What this row is.** Not a theory. `modules/atoms.py` asks the library for the ground-state energy of
an atom or ion with one or two electrons, the way a chemist would: clamped point nucleus, the spin-free
X2C Hamiltonian for relativity, a Gaussian basis, Hartree-Fock, then CISD (exact within the basis for two
electrons). The ionization energy is the difference of two such energies. The basis is an even-tempered
set (14s 8p 5d 3f primitives, exponents scaled by Z^2) built with the library's own `gto.etbs`; its four
ratios and starting exponents are the adapter's choice and were not fitted to anything.

**Results** (run of 2026-12-16 UTC, no probes; eV):

| system | eng-pyscf | target | difference |
|---|---|---|---|
| H | 13.60586 | 13.59843 | +0.0074 |
| He+ | 54.42561 | 54.41777 | +0.0078 |
| Li2+ | 122.46578 | 122.45436 | +0.0114 |
| Be3+ | 217.73723 | 217.71858 | +0.0187 |
| B4+ | 340.25521 | 340.22602 | +0.0292 |
| C5+ | 490.03932 | 489.99321 | +0.0461 |
| He | 24.57917 | 24.58739 | -0.0082 |
| Li+ | 75.63311 | 75.64010 | -0.0070 |
| Be2+ | 153.89690 | 153.89620 | +0.0007 |
| B3+ | 259.38975 | 259.37438 | +0.0154 |
| C4+ | 392.13101 | 392.09056 | +0.0405 |

Verdicts: **FAIL** on atomic/hydrogenlike-ionization (closeness 41 %), atomic/helium-ionization (40 %)
and atomic/heliumlike-ionization (60 %); out of scope on atomic/heliumlike-term-values (excited levels).

**Sodium's valence electron** (atomic/sodium-term-values, added later the same day): Hartree-Fock for the
closed-shell ion Na+ in a 235-function even-tempered basis (about 35 s), and the term value of each level
is minus the energy of the corresponding empty orbital of the ion, the electron in the field of the
frozen core. **FAIL**, closeness 21 %: 24 of the 46 levels answered (n up to 6; the Gaussians do not reach
further), the rest out of scope.

| level | eng-pyscf, eV | measured, eV |
|---|---|---|
| 3s | 4.947 | 5.139 |
| 4s, 5s, 6s | 1.908, 1.007, 0.620 | 1.948, 1.023, 0.629 |
| 3p, 4p | 2.978, 1.369 | 3.037 and 3.035, 1.386 |
| 3d, 4d | 1.515, 0.851 | 1.522, 0.856 |
| 4f, 5g | 0.8502, 0.5439 | 0.8508, 0.5443 |

The penetrating orbits are short by what a frozen core lacks (its polarization by the valence electron:
3.7 % for 3s); the non-penetrating 4f and 5g are right to 7 parts in 10 000 and 8 in 10 000. The doublet
splittings are absent (no spin-orbit term). On the same eval the status quo has closeness 46 % and
Rydberg's 1890 formula with four fitted constants 56 %, all failing the strict test.

**How to read them.** A professional electronic-structure code gets these energies right to between 1 part
in 1800 and 1 part in 200 000, which is "chemical accuracy" and better, and is wrong by hundreds of thousands of standard
errors, because atomic spectroscopy is that much more precise. What is missing is known, and none of it is in the code:

- the nucleus is clamped. For hydrogen the reduced mass lowers the energy by 5.4 parts in 10 000, 0.0074 eV:
  that is the whole of the first line;
- the basis is finite: helium's energy is about 0.5 millihartree (0.013 eV) above the exact non-relativistic
  value with these 84 functions (that value, -2.903724 hartree, is recalled from memory; the two-electron
  lines start 0.008 eV low for that reason);
- no Lamb shift, no Breit interaction, and spin-free X2C instead of the Dirac equation: these grow as Z^4
  and turn the differences positive by carbon.

The status quo's own atomic cells fail for the same kind of reason at a smaller size (QED cut off at a
finite order). Both rows say the same thing about the board: the atomic evals measure how far an
implementation was pushed, not which theory it implements.

**What it declines.** Excited levels of the two-electron ions (the 130 term values of Li+, Be2+, B3+):
they need excited roots of a correlated calculation, which this recipe lacks. Sodium above n = 6. Fine structure and the Lamb shift: not in a spin-free
calculation. A sandboxed theory could not do any of this at all: the Gaussian integrals are the library.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: pyscf`, then
`./pe run -t eng-pyscf -e 'atomic/*ionization' -e 'atomic/sodium-term*' --no-probes --no-board` (about a
minute; the harness sets one thread).
