# Sources: alpha-conjugate-charge-radius

## Data

`data/radii.csv`: 9 nuclides, columns Z, N, symbol, r_fm, unc_fm.

- **File**: `~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv`
  (IAEA Nuclear Data Section, LiveChart of Nuclides, ground-state export;
  extraction date in the file: 2023-10-18).  An identical copy is at
  `~/Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/nuclear/iaea_livechart_ground_states_all.csv`.
- **Where in the file**: columns `z`, `n`, `symbol`, `radius` (rms charge radius, fm)
  and `unc_r` (its uncertainty, fm); 909 rows have a radius.
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (function `read_radii`).
  Values are copied, not converted.  Nothing is typed by hand.
- **Selection**: N = Z = 2k for k = 1..10 with a radius in the file: 4He, 12C, 16O, 20Ne, 24Mg, 28Si, 32S, 36Ar, 40Ca.  8Be is unbound and has no measured radius.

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

**Floor: 0.1 fm.**  Two to three per cent of a typical radius.  It is the
accuracy of the constant-density law r = sqrt(3/5) r0 A^(1/3) over the chart and
asks only whether a theory gets nuclear saturation right.  The measurement
uncertainties (median 0.005 fm) are well below it.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- **Why this set.**  The companion of alpha-conjugate-binding: the nuclei on which
  cluster models make their statements.  It stops at 40Ca for the reason given in
  that eval's SOURCES.md (the end of the sd shell, and the coverage of the
  'binyamin-at-tabulated' table).
- No fit mask.  The radius parameters of a global theory are fitted on
  charge-radius-train, which contains no nuclide of this list (the four that the
  hash had put there, 16O, 24Mg, 32S and 36Ar, were taken out), so this eval is
  out of sample for such a theory.
- Nine points: a small eval.  'standard' passes it narrowly (p = 0.08; its formula is 0.3 fm
  off for 4He and within 0.1 fm for most of the others).
