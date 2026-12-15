# Sources: charge-radius-extrapolation

## Data

`data/radii.csv`: 124 nuclides, columns Z, N, symbol, r_fm, unc_fm.

- **File**: `~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv`
  (IAEA Nuclear Data Section, LiveChart of Nuclides, ground-state export;
  extraction date in the file: 2023-10-18).  An identical copy is at
  `~/Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/nuclear/iaea_livechart_ground_states_all.csv`.
- **Where in the file**: columns `z`, `n`, `symbol`, `radius` (rms charge radius, fm)
  and `unc_r` (its uncertainty, fm); 909 rows have a radius.
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (function `read_radii`).
  Values are copied, not converted.  Nothing is typed by hand.
- **Selection**: Z >= 8, N >= 8, A >= 200: every nuclide with a measured radius, both hash halves.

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
In this region the measurement uncertainties are larger (median 0.018 fm, up to
0.09 fm) because most of these nuclides are radioactive.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- Z >= 8 and N >= 8 is the usual lower cut of global mass and radius fits: below it
  nuclei are few-body systems and no smooth formula is expected to hold.  The light
  nuclei have their own evals (few-nucleon-*, light-nuclei-*, alpha-conjugate-*).
- Radii extrapolate far more gently than binding energies: saturation makes
  r ~ A^(1/3) a good guide, so this eval is passed by a two-parameter formula
  ('standard': chi2 = 23.9 for 124 nuclides, rms pull 0.44).  The one-parameter
  constant-density law fitted below A = 150 ('bethe-weizsacker') fails it, which
  is the reason it is kept; but it fails narrowly: chi2 = 182.5 for 124
  nuclides, rms pull 1.21, p = 5.0e-4 against the pass line of 1e-3 (run of
  2026-12-15).
- **slack: false.**  By default the harness adds the uncertainty of parameters
  fitted elsewhere to a test eval's errors and lets a theory pass "within slack"
  when it fails as a point prediction.  Here the question is whether the numbers
  frozen below A = 150 carry over as they stand, so `slack: false` in eval.yaml
  scores the frozen values as point values.  It decides a verdict: with the
  allowance 'bethe-weizsacker' was reported as passing within slack (its one
  radius parameter gives a predictive width of only 0.08 sigma rms, but the
  width is common to all 124 nuclides, and allowing that common shift moved p
  from 5.0e-4 to 0.93); as a point prediction it fails.  'standard' passes either
  way.  The distance and skill columns still charge a theory for its predictive
  width; only the verdict ignores it.

## Split

A nuclide (Z, N) is in the "even" half when the first byte of sha256("Z,N") is
even, otherwise in the "odd" half.  The hash knows no physics, so the halves are
statistically alike.  Among nuclides with Z >= 8, N >= 8:

| region | eval |
|---|---|
| A < 150, even half, without 16O, 24Mg, 32S, 36Ar | the `-train` eval (theories may fit here) |
| A < 150, odd half | the `-holdout` and `-holdout-fine` evals |
| 150 <= A < 200 | not used (a gap between what is fitted and what is extrapolated to) |
| A >= 200 | the `-extrapolation` eval |

The four nuclides taken out of the training half are the alpha-conjugate nuclei
(N = Z = 2k up to 40Ca) that the hash would have put there.  Without them the
alpha-conjugate-* evals are out of sample for every theory.

The held-out half interleaves with the training half on the chart: a held-out
nuclide usually has training neighbours one nucleon away.  For a smooth formula
the holdout is therefore an interpolation test and nearly as easy as the
training set.  It catches formulas with as many parameters as nuclides, not
formulas that fit one region well.  The extrapolation eval is the hard one.
