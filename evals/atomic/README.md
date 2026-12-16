# evals/atomic — the simplest bound systems

Nine evals on one-electron atoms, two-electron atoms and the dimensionless constants that set
their scale. Observables and input names: [OBSERVABLES.md](OBSERVABLES.md). Data:
[data/nist-asd](../../data/nist-asd/PROVENANCE.md), [data/codata-2022](../../data/codata-2022/PROVENANCE.md).

| eval | observable | cases | targets are | counted |
|---|---|---|---|---|
| [hydrogen-levels](hydrogen-levels/README.md) | `atom.level_energy` | 27 | measured (level fit to measured frequencies) | yes |
| [hydrogen-lamb-shift](hydrogen-lamb-shift/README.md) | `atom.level_energy` | 3 | differences of the same levels | no (view) |
| [hydrogen-fine-structure](hydrogen-fine-structure/README.md) | `atom.level_energy` | 9 | differences of the same levels | no (view) |
| [helium-ionization](helium-ionization/README.md) | `atom.ionization_energy` | 1 | measured | yes |
| [heliumlike-term-values](heliumlike-term-values/README.md) | `atom.ionization_energy` | 130 | measured (term values of excited Li⁺, Be²⁺, B³⁺ levels) | yes |
| [hydrogenlike-ionization](hydrogenlike-ionization/README.md) | `atom.ionization_energy` | 6 | **QED calculations** | no |
| [heliumlike-ionization](heliumlike-ionization/README.md) | `atom.ionization_energy` | 4 | **calculations** | no |
| [fine-structure-constant](fine-structure-constant/README.md) | `constants.alpha` | 1 | CODATA adjustment | yes |
| [proton-electron-mass-ratio](proton-electron-mass-ratio/README.md) | `constants.proton_electron_mass_ratio` | 1 | CODATA adjustment | yes |

The ladder these evals are built to show, on hydrogen-levels: asymmetric-tensor 31% (Bohr formula
without reduced mass), bohr 47%, dirac 52%, status-quo 87% (leading bound-state QED as computed
here), full QED 100%. Each rung fails the strict test; the closeness says by how much.

What decides whether a number is a measurement here is the flag NIST attaches to it; the
reading of the flags is in [data/nist-asd/PROVENANCE.md](../../data/nist-asd/PROVENANCE.md) and is
pinned by [tests/test_atomic.py](tests/test_atomic.py):

    python3 -m unittest discover -s evals/atomic/tests

## A historical eval (added in the third session)

[rydberg-from-e-m-h-1924](rydberg-from-e-m-h-1924/README.md) asks for the Rydberg constant of hydrogen from the electron's
charge, its charge-to-mass ratio and Planck's constant as measured without spectroscopy (Millikan, *The Electron*,
second edition of 1924, p. 214), with the errors Millikan states for them: 0.67 % on the prediction. The other hydrogen evals hand a theory today's
constants; this one is the test that could have failed when it was made, Tagged `quantum`, like the other hydrogen evals
(the Coulomb attraction inside an atom belongs to that sector by the convention of `evals/ERAS.md`). Counted; one number.
