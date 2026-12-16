# evals/atomic — the simplest bound systems

Thirteen evals: nine on one-electron atoms, two-electron atoms and the dimensionless constants that set
their scale, and four added in the third session on inner-shell X-rays, muonic atoms and nuclear charge radii. Observables and input names: [OBSERVABLES.md](OBSERVABLES.md). Data:
[data/nist-asd](../../data/nist-asd/PROVENANCE.md), [data/codata-2022](../../data/codata-2022/PROVENANCE.md),
[data/muonic-atoms](../../data/muonic-atoms/PROVENANCE.md) (typed from the papers, with a checker); the X-ray lines are read by
`xray-k-lines/build.py` from the NIST pages in the upload folder (sha256 of each in its eval.yaml).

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
| [xray-k-lines](xray-k-lines/README.md) | `atom.k_alpha_xray` | 146 numbers (72 elements, line energy and doublet splitting) | measured (NIST X-ray transition energies, direct measurements) | yes |
| [muonic-lamb-shift](muonic-lamb-shift/README.md) | `atom.muonic_lamb_shift` | 6 | measured (laser spectroscopy of muonic hydrogen, deuterium and helium-3; the radii given as inputs are measured with electrons) | no (the electron-based proton radii given as inputs disagree among themselves; shown as the record of the proton-radius puzzle) |
| [proton-radius](proton-radius/README.md) | `nucleus.charge_radius_electron_probe` | 3 | measured (electron scattering and hydrogen spectroscopy, asked from the muonic-hydrogen radius) | no (the electron-based measurements disagree beyond their errors, so no theory with one proton radius can pass) |
| [deuteron-radius](deuteron-radius/README.md) | `nucleus.charge_radius_electron_probe` | 3 | measured (electron scattering, deuterium spectroscopy, isotope shift, asked from the muonic-deuterium radius) | no (every theory with one radius gives the same answer; and it is the half of the puzzle record that happens to agree) |
| [sodium-valence-levels](sodium-valence-levels/README.md) | `atom.valence_level_binding_energy` | 46 | measured (unbracketed levels of Na I, upload folder 08, asked from Z, the closed core and n, l, j alone) | yes |
| [sodium-series-terms](sodium-series-terms/README.md) | `atom.series_member_binding_energy` | 33 | the same levels, each asked with its two nearest lower measured neighbours given | no (the neighbours carry the answer: an extrapolation test; same file as sodium-valence-levels) |
| [sodium-fine-structure](sodium-fine-structure/README.md) | `atom.valence_doublet_splitting` | 13 | differences of the same levels (doublets of np and nd) | no (view) |

The ladder these evals are built to show, on hydrogen-levels: asymmetric-tensor 31% (Bohr formula
without reduced mass), bohr 47%, dirac 52%, status-quo 87% (leading bound-state QED as computed
here), full QED 100%. Each rung fails the strict test; the closeness says by how much.

What decides whether a number is a measurement here is the flag NIST attaches to it; the
reading of the flags is in [data/nist-asd/PROVENANCE.md](../../data/nist-asd/PROVENANCE.md) and is
pinned by [tests/test_atomic.py](tests/test_atomic.py):

    python3 -m unittest discover -s evals/atomic/tests
