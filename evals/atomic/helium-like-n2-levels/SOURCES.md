# Sources

## Data files

| file | content | source |
|---|---|---|
| `data/levels.csv` | levels 1s^2, 1s2s, 1s2p of He I, Li II, Be III, B IV, C V (cm^-1 above the ground level) and the first ionization limit of each spectrum | NIST ASD 5.12 exports `~/Uploads/28_nist-asd-atomic-levels-ionization/levels/{He_I,Li_II,Be_III,B_IV,C_V}_levels_cm-1.csv` |
| `data/nuclei.csv` | bare nuclear mass (kg) and rms charge radius (m) | as in `../hydrogenlike-ions-ground-state/SOURCES.md` |

Written by `evals/atomic/_tools/extract.py`: rows with configuration `1s2` or `1s.2l`, columns "Level (cm-1)"
and "Uncertainty (cm-1)" verbatim, plus the row whose term is "Limit".  `asd_flag` encodes ASD's brackets.

The data point is the ionization energy of the level, limit - level (cm^-1), which is what the capability
asks for.  The eval uses the n = 2 rows of He I, Li II, Be III and B IV (24 points); the C V rows (all
calculated) and the 1s^2 rows are in the file but unused.

## What is measured

From the ASD notes stored in the `.txt` exports:

- **Li II, Be III, B IV** (`[ ]` in ASD): "Most of these levels are determined by subtracting the
  experimental ionization energies of [Herzberg & Moore 1959 | Jupen et al. 2001 | Kramida et al. 2008]
  from the theoretical ionization limit calculated by Drake 1988 ...  Uncertainties are given here for the
  separations from the ionization limit."  So limit - level, the quantity used here, is the experimental
  term value (obtained from observed lines and series limits), and the theoretical limit cancels out of it.
  The ASD uncertainty (0.1 to 0.5 cm^-1 for Li II and Be III, about 10 cm^-1 for B IV) is the uncertainty of
  exactly this quantity.
- **He I** (`[ ]` in ASD): since ASD 5.11 "the excitation energies of the 1s nl levels with n <= 10 were
  determined by subtracting the theoretical ionization energy listed by Drake 2023 from the experimental
  ionization energy of the ground level".  So for helium limit - level is Drake's calculated ionization
  energy of the level, not a measurement.  The helium n = 2 levels are among the most precisely measured
  quantities in atomic physics and agree with that calculation far below the floor used here (1e-3 =
  27 to 38 cm^-1), but those measurements are not in Uploads, so this is stated from memory.  The six
  helium points could be dropped without changing any verdict.
- **C V**: all levels calculated (Yerokhin & Surzhykov 2019); not used.

## Judgment calls

- **Floor 1e-3** of the level's ionization energy; reason in `eval.yaml`.  It hides the 1s2p 3P fine
  structure, so the three J levels of 3P are nearly the same test three times (they are kept separate
  because they are separate levels in the source; a theory with fine structure is not penalised).
- **LS labels.** For 7Li, 9Be, 11B the hyperfine interaction is not small compared with the fine structure
  of 1s2p 3P (ASD says so for Li II), so J is only approximately meaningful there; irrelevant at 1e-3.
- **Unit conversion.** E = h c x (100 x wavenumber in cm^-1), exact.
