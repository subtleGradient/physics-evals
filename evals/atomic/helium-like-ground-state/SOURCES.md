# Sources

## Data files

| file | content | source |
|---|---|---|
| `data/ionization.csv` | ground-level ionization energy (eV) of He I, Li II, Be III, B IV, C V | NIST ASD 5.12 export `~/Uploads/28_nist-asd-atomic-levels-ionization/ionization/H-C_ionization_energies_eV.csv`, rows with isoelectronic sequence He |
| `data/nuclei.csv` | bare nuclear mass (kg) and rms charge radius (m) of 4He, 7Li, 9Be, 11B, 12C | as in `../hydrogenlike-ions-ground-state/SOURCES.md` (CODATA 2022 alpha-particle mass; IAEA atomic masses minus electrons plus ASD electron binding; IAEA charge radii) |

Written by `evals/atomic/_tools/extract.py`; values and uncertainties copied verbatim from the ASD columns
"Ionization Energy (eV)" and "Uncertainty (eV)"; `asd_flag` encodes ASD's brackets.

## What is measured

| spectrum | value (eV) | ASD marking | origin |
|---|---|---|---|
| He I | 24.587389011(25) | none = measured | Kandula et al. 2010 (ASD ref. L17714; named as the experimental ground-level ionization energy in the ASD notes for He I) |
| Li II | 75.6400970(12) | ( ) = calculated | Drake 1988 (L10054) |
| Be III | 153.896205(4) | ( ) = calculated | Drake 1988 |
| B IV | 259.374379(9) | ( ) = calculated | Drake 1988 |
| C V | 392.09056(4) | ( ) = calculated | Yerokhin and Surzhykov 2019 (L21139) |

Only helium is a measurement.  The four ions are calculations of the same kind as the reference theory
implemented here (variational two-electron wave functions plus relativistic and QED corrections), so
agreement with them is a comparison of two calculations.  They are kept, with a floor one hundred times
looser (1e-4 instead of 1e-6), because the dependence on nuclear charge is worth testing and at 1e-4 the
numbers are backed by the measured resonance lines 1s^2 - 1s2p of these ions (stated from memory: those
wavelength measurements are not in Uploads).  The eval is `status: provisional` for this reason.  If the
measured lines become available, replace the four calculated values.

## Judgment calls

- Two floors (`floor_relative` for measured, `floor_relative_calculated` for calculated entries), as
  explained above and in `eval.yaml`.
- The helium floor of 1e-6 (0.2 cm^-1) is not the measurement's limit (1e-9).  A rung at 1e-8 would
  need the complete alpha^3 radiative correction (with the two-electron Bethe logarithm) and the alpha^4
  terms; add it when a theory gets there.
- Hyperfine structure: none for 4He and 12C (spin 0).  7Li, 9Be, 11B have nuclear spin, but the 1s^2
  ground level has J = 0 and no hyperfine splitting.
- Unit conversion: 1 eV = 1.602176634e-19 J (exact).
