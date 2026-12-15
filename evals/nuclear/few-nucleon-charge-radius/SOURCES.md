# Sources: few-nucleon-charge-radius

## Data

`data/radii.csv`: 4 nuclides, columns Z, N, symbol, r_fm, unc_fm.

- **File**: `~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv`
  (IAEA Nuclear Data Section, LiveChart of Nuclides, ground-state export;
  extraction date in the file: 2023-10-18).  An identical copy is at
  `~/Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/nuclear/iaea_livechart_ground_states_all.csv`.
- **Where in the file**: columns `z`, `n`, `symbol`, `radius` (rms charge radius, fm)
  and `unc_r` (its uncertainty, fm); 909 rows have a radius.
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (function `read_radii`).
  Values are copied, not converted.  Nothing is typed by hand.
- **Selection**: every particle-stable nuclide with 2 <= A <= 4: 2H, 3H, 3He, 4He.

## What the number is

The root-mean-square radius of the nuclear charge distribution, sqrt(<r^2>).  The
IAEA column is a compilation; to the eval author's knowledge (stated from memory,
the export itself carries no reference) it is the table of I. Angeli and
K. P. Marinova, At. Data Nucl. Data Tables 99 (2013) 69, with later updates.

**Model dependence.**  Absolute radii of stable nuclei come from elastic
electron scattering and muonic-atom X rays; both need the shape of the charge
distribution only weakly.  Radii of most unstable nuclides are obtained from
optical isotope shifts relative to a stable reference, and that step uses
calculated or semi-empirical atomic factors (field-shift and mass-shift
constants).  This is atomic theory, not nuclear theory, and the quoted
uncertainties are meant to include it; but radii along an isotopic chain are
strongly correlated through the reference radius and the atomic factors, and
those correlations are not available in the file and are ignored here.

## Units

The capability `nucleus.charge_radius` answers in metres.  The eval divides by
1e-15 m/fm and compares in fm.

## Uncertainty

sigma = sqrt(floor^2 + unc^2) per nuclide, no correlations.

**Floor: 0.02 fm.**  Half a per cent.  About one per cent of these radii; few-body calculations with
realistic forces reach this level.  The measurement uncertainties in the file
are 0.003 fm (3He, 4He), 0.009 fm (2H) and 0.036 fm (3H); the triton's is larger
than the floor.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- **The values are the ones in the IAEA file**: 2.1421(88), 1.7591(363), 1.9661(30)
  and 1.6755(28) fm.  More precise values from muonic-atom spectroscopy exist
  for 2H, 3He and 4He and differ from these by up to about 0.015 fm; they are
  not in ~/Uploads as data files and are not used.  The 0.02 fm floor covers
  the difference.
- **Four points.**  A small eval, kept because these are the nuclei where a
  microscopic theory starts.
- **The one verdict here that is not a clear fail is marginal.**  The published
  table 'binyamin-at-tabulated' passes with chi2 = 15.7 for 4 points, p = 0.0034
  (run of 2026-12-15; pulls 3.0, 1.5, 2.0 and 0.7 sigma for 2H, 3H, 3He and 4He).
  That is a pass only because of two choices, each of which has a defensible
  alternative that changes the picture, in opposite directions:
  - *The pass line.*  `pass_p` is the harness default, 0.001, as in every other
    eval of this domain; it was not chosen for this eval.  At pass_p = 0.01 the
    same numbers fail.  The floor matters as much: with 0.015 fm instead of
    0.02 fm, p = 6e-5 (fail); with 0.025 fm, p = 0.03.
  - *Which deuteron radius the table holds.*  Most of the chi-squared is the
    deuteron.  The table uses r_E = 2.208 fm, printed in the committed output of
    the Nuclear Geometry scripts (`trefoil_00_Output.txt`, line 7).  Another
    manuscript of the same author, Cavitation Mechanics (line 1126 of its .tex),
    states a deuteron charge radius of 2.1750 fm.  With that value the deuteron
    pull drops from 3.0 to 1.5 sigma and the four points give chi2 = 8.9,
    p = 0.064: a pass at either pass line.  (In the other direction, the 4He row
    of the Nuclear Geometry table also quotes 1.646 fm from a second basis, next
    to the 1.690 fm used; with it, p = 0.0017.)
  The choices made: the default pass line, because a pass line tuned per eval is
  a knob; and, in the theory's table, the Nuclear Geometry value 2.208 fm,
  because every other number in that table is from the Nuclear Geometry
  manuscript and its outputs, and taking the one number that scores better from
  a different manuscript would be selecting by outcome.  So the row reads
  "pass", and should be read as "2 sigma rms from the data on four points;
  passes at 0.001, fails at 0.01".  The skill column (0.85), which does not
  depend on the pass line, is the number to quote.  Both manuscript values were
  checked in the copy of the author's repository under
  `~/Uploads/02_asymmetric-tensor-repo/`.
- **reference: null.**  The standard answer (few-body calculations with realistic
  potentials and nucleon form factors) is not implemented; the Fermi-distribution
  formula of 'standard' is not meant for A <= 4 and fails.
