# Sources: light-nuclei-charge-radius

## Data

`data/radii.csv`: 18 nuclides, columns Z, N, symbol, r_fm, unc_fm.

- **File**: `~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv`
  (IAEA Nuclear Data Section, LiveChart of Nuclides, ground-state export;
  extraction date in the file: 2023-10-18).  An identical copy is at
  `~/Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/nuclear/iaea_livechart_ground_states_all.csv`.
- **Where in the file**: columns `z`, `n`, `symbol`, `radius` (rms charge radius, fm)
  and `unc_r` (its uncertainty, fm); 909 rows have a radius.  For the selection
  also `half_life` and `decay_1` (the main decay mode).
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (functions `read_radii`,
  `read_ground_states`, `particle_stable`).
  Values are copied, not converted.  Nothing is typed by hand.

## Selection

**Every particle-stable nuclide with A >= 5 and Z <= 7 that has a radius in the
file**: 6He, 8He; 6Li, 7Li, 8Li, 9Li, 11Li; 7Be, 9Be, 10Be, 11Be; 10B, 11B; 12C,
13C, 14C; 14N, 15N.  18 nuclides.  The rule is stated in terms of the data tables
alone, does not look at what any theory covers, and was fixed before the eval was
first run.

- **A >= 5 and Z <= 7** makes this the complement of the other charge-radius
  evals: few-nucleon-charge-radius has every particle-stable nuclide with
  2 <= A <= 4, and the global evals start at Z = 8, N = 8.  12C is also in
  alpha-conjugate-charge-radius.
- **Particle-stable**: as in light-nuclei-binding (see its SOURCES.md): the ground
  state is `STABLE` in the export or its main decay mode is a weak one.  In this
  file the condition removes nothing: every nuclide with A >= 5 and Z <= 7 that
  has a radius is particle-stable (`extract.py` asserts it), and all 18 are among
  the 47 nuclides of light-nuclei-binding.
- The other 29 particle-stable nuclides of that list (12Be, 14Be, 8B, 12B to 19B,
  9C to 11C, 15C to 22C, 12N, 13N, 16N to 23N) have no charge radius in the file
  and are not asked.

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
This applies to the radioactive nuclides of this list (6He, 8He, 8Li, 9Li, 11Li,
7Be, 10Be, 11Be; that their radii come from isotope shifts, with atomic factors
calculated from first principles for these two- to four-electron atoms, is stated
from memory of the literature).  The five lithium radii all carry uncertainties
of 0.039 to 0.046 fm, which is what a shared reference uncertainty would look
like; if so, the lithium points are less independent than the diagonal scoring
assumes.

## Units

The capability `nucleus.charge_radius` answers in metres.  The eval divides by
1e-15 m/fm and compares in fm.

## Uncertainty

sigma = sqrt(floor^2 + unc^2) per nuclide, no correlations.

**Floor: 0.02 fm**, the floor of few-nucleon-charge-radius and
charge-radius-holdout-fine: just under one per cent of these radii (1.92 to
2.65 fm).  The measurement uncertainties in the file run from 0.002 fm (12C) to
0.050 fm (10B), median 0.017 fm; for 8 of the 18 nuclides (8He, the five lithium
isotopes, 10B and 11B) they are larger than the floor, so for those the data, not
the floor, set sigma.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- **One question per nuclide, and partial answers.**  As in light-nuclei-binding:
  18 single-nuclide questions; a declined question becomes a point the theory
  does not cover (`partial: true`); the theory is scored on the rest, can reach
  at most "partial", and its skill is multiplied by the fraction covered.  The
  scoring is the harness's standard path (`answers()` is the only method
  overridden).
- **Fewer than four answers is no prediction**, for the reason given in
  light-nuclei-binding.  No theory in the repository is affected here.
- **The values are the ones in the IAEA file.**  More precise radii exist for some
  of these nuclides (muonic atoms, newer isotope-shift work); they are not in
  ~/Uploads as data files and are not used.
- **Why these nuclei.**  The companion of light-nuclei-binding.  The published
  table of the Nuclear Geometry manuscript (theory 'binyamin-at-tabulated') has 10
  of the 18: 6He, 6Li, 7Li, 7Be, 9Be, 10B, 12C, 13C, 14C and 14N.
- **No fit mask and no training counterpart**: as in light-nuclei-binding.  The
  radius parameters of 'standard' and 'bethe-weizsacker' come from
  charge-radius-train (Z, N >= 8) and are carried down frozen.
- **reference: null; an open problem in this repository.**  Nothing implemented
  passes at 0.02 fm.  In the run of 2026-12-15: 'binyamin-at-tabulated' fails on
  the 10 nuclides it covers (chi2 = 59.3, p = 5e-9, rms pull 2.4, coverage 56 per
  cent); its largest misses are 14N (0.09 fm), 12C and 14C (0.07 fm each).
  'standard' (rms pull 6.1) and 'bethe-weizsacker' (rms pull 13.9) fail on all 18:
  formulas in A alone cannot make 6Li larger than 12C, which it is.  Whether
  published ab initio calculations reach 0.02 fm across this list is not known to
  the author of this eval; none is implemented.
- **The noise control** fails by two orders of magnitude (the best of 15 draws has
  an rms pull of 258).
- Eighteen points, ten of them covered by the one theory that speaks about these
  nuclei: a small eval.
