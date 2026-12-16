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

## Heavier atoms (added in the third session by `pk-atomic2b`)

Five evals on atoms with more than two electrons, from the NIST tables of the owner's folder 08 (Na I, Hg I), the 1914
paper of Franck and Hertz, and six rows of the ionization table vendored earlier. Observables: the second table of
[OBSERVABLES.md](OBSERVABLES.md). Data: [data/nist-asd-spectra](../../data/nist-asd-spectra/PROVENANCE.md),
[data/franck-hertz-1914](../../data/franck-hertz-1914/PROVENANCE.md). Tests: `tests/test_heavier_atoms.py`.

| eval | observable | cases | targets are | sectors | counted |
|---|---|---|---|---|---|
| [franck-hertz-1914](franck-hertz-1914/README.md) | `atom.collision_maxima_spacing` | 1 | measured (4.9 ± 0.1 V, printed) | quantum, electromagnetism | yes |
| [mercury-lande-g](mercury-lande-g/README.md) | `atom.lande_g` | 20 | measured g-factors, error model ours (last printed digit) | quantum, electromagnetism | yes |
| [sodium-term-values](sodium-term-values/README.md) | `atom.valence_term_value` | 46 | measured levels below a fitted series limit | quantum | yes |
| [sodium-doublets](sodium-doublets/README.md) | `atom.fine_structure_interval` | 13 | differences of the same levels | quantum | no (view) |
| [valence-electron-ionization](valence-electron-ionization/README.md) | `atom.valence_term_value` | 6 | measured (Li I, Be II, B III, C IV, B I, C II) | quantum | yes |

What they show, from the first runs with probes (2026-12-16 UTC; every number is in the evals' READMEs):

- **Franck and Hertz**: the one PASS. h c / (e lambda) = 4.888 V against 4.9 ± 0.1 V (`status-quo`, `bohr`); the
  authors' own picture, in which a collision is elastic until it can ionize, gives 10.44 V with the spectroscopic
  ionization energy and fails by 55 sigma (`elastic-until-ionization`).
- **The Zeeman effect of mercury**: closeness 10 % for the spinless answer g = 1 (`lorentz-normal-zeeman`), 39 % for
  Lande's formula (`lande-1923`), 49 % for the status quo (radiative correction to the spin g, singlet-triplet mixing
  from the level energies). All fail the strict test; on one level the status quo's mixing makes it worse.
- **Sodium**: closeness 29 % for complete screening (`bohr`), 46 % for a Hartree-Fock calculation with nothing
  fitted (`status-quo`), 56 % for Rydberg's formula with four fitted constants (`rydberg-1890`). The calculation is low
  everywhere by the correlation with the core that it leaves out, and for f and g levels it is no better than hydrogen.
- **The doublets of sodium**: the status quo's p doublets are 73 to 79 % of the measured ones and its d doublets have
  the wrong sign (measured: inverted).
- **Six other atoms and ions**: the same calculation is low by 0.2 to 0.9 % along the lithium sequence and by 3.5 and
  9.5 % for a 2p electron outside 1s2 2s2.

None of these FAILs says anything against quantum mechanics; each measures how far a few hundred lines of it go.

## Muonic atoms (added in the third session by `pk-proton`)

Three evals from the owner's folder 11 (CODATA 2022, the Mainz and PRad proton radii, Pohl et al. 2016, the review of
Antognini, Hagelstein and Pascalutsa, the CREMA paper on muonic helium-3). Observable: `muonic_atom.lamb_shift`. Data:
[data/muonic-atoms-typed](../../data/muonic-atoms-typed/PROVENANCE.md). Tests: `tests/test_muonic.py`.

| eval | observable | cases | targets are | sectors | counted |
|---|---|---|---|---|---|
| [muonic-hydrogen-lamb-shift](muonic-hydrogen-lamb-shift/README.md) | `muonic_atom.lamb_shift` | 1 | measured (CREMA 2013); the input is the proton radius from electronic spectroscopy alone (CODATA 2022) and its uncertainty dominates the error | quantum, nuclear | yes |
| [muonic-helium3-lamb-shift](muonic-helium3-lamb-shift/README.md) | `muonic_atom.lamb_shift` | 1 | measured (CREMA 2023); the input is the helion radius from elastic electron scattering (Sick 2014) and its uncertainty sets the error | quantum, nuclear | no (weak test, one paper) |
| [muonic-lamb-shift-by-radius-source](muonic-lamb-shift-by-radius-source/README.md) | `muonic_atom.lamb_shift` | 7 | the same measurement asked from six electron-side radii of 2006 to 2022, and muonic deuterium | quantum, nuclear | no (view) |

The proton radius puzzle is the second eval: the question fails with the radii of 2006 to 2010 and does not fail with
those of 2019 and 2022. The status quo answers through a published formula whose coefficients it does not compute; its
cells test the consistency of two radii, not bound-state QED computed here.
