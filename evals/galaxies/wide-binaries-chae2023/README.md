# galaxies/wide-binaries-chae2023 (disputed, not counted)

**Question.** Two stars orbit each other at thousands of astronomical units, where their mutual Newtonian
acceleration is 10⁻⁹ to 10⁻¹⁰ m/s², the range in which galaxies show the "missing gravity". The pair as a whole
falls toward the Galactic centre at about 2 × 10⁻¹⁰ m/s². By what factor does the acceleration that binds the
pair exceed G M/r²?

**Why it is here.** It is the one test of the low-acceleration regime in which no dark matter can help: the
dark matter inside a binary's orbit is negligible. Newtonian gravity and general relativity say the factor is
1; MOND with its external-field effect says about 1.35 to 1.4 in the solar neighbourhood.

**Data.** Chae 2023, Table 2 (p.22), main sample: the offset δ = 0.034 ± 0.007 at g_N ≈ 10⁻⁸·⁹¹ m/s² and
0.109 ± 0.013 at 10⁻¹⁰·¹⁵ m/s²; the ratio of accelerations is 10^(√2 δ) by the paper's Eq. 22, i.e. 1.12 and
1.43. Typed into `data/wide-binaries/chae2023.yaml` with pages; all six rows of the table are there, only the
main sample is scored.

**What the theory sees.** The two Newtonian accelerations and the Galactic field (the paper's 2.26 × 10⁻¹⁰
m/s²). It returns log₁₀ of the ratio. Three unscored questions ask for other accelerations.

**Scoring.** Two numbers, published errors, scored as independent (they share the calibration of the
multiplicity fraction; no covariance is published).

## The measurement is disputed, and neither eval is counted

Two groups analysed wide binaries from the same Gaia DR3 astrometry (this machine holds both papers and
neither catalogue):

| | Chae 2023 (arXiv:2305.04613) | Banik et al. 2024 (arXiv:2311.03436) |
|---|---|---|
| binaries | 26,615 within 200 pc, from the El-Badry, Rix & Heintz 2021 catalogue | 8,611 within 250 pc, separations 2–30 kAU, own selection from Gaia DR3 |
| what is tabulated | the offset of the data from Newtonian mock data in the plane (log g_N, log g), in bins of acceleration, with errors (Table 2) | the posterior of a mixing parameter α_grav between a Newtonian and a MOND forward model, with six population parameters (Table 3) |
| how projection is handled | statistical deprojection to three dimensions | forward model of the projected separation and velocity |
| hidden close companions | one multiplicity fraction, fixed by requiring Newton at g_N ≈ 10⁻⁸ m/s² | fraction and orbit size of close binaries fitted with gravity |
| quality cut | relative error of each star's proper motion below 1% (or 0.5%) | error of the scaled *relative* velocity below 0.1 max(1, ṽ/2) |
| result | g/g_N = 1.43 ± 0.06 at g_N ≈ 10⁻¹⁰·¹⁵ m/s²; Newton rejected at about 10σ | α_grav = −0.021 +0.065 −0.045; MOND (α_grav = 1) rejected at 16σ |

What the second paper says of the first (Sec. 5.2 and Appendix E): the rising trend in Chae's sample comes
from binaries whose relative velocity is poorly measured; the error of the scaled velocity grows with
separation, so a cut on each star's proper motion lets noise inflate the velocities where the acceleration is
lowest; with a cut on the relative-velocity error applied to Chae's own sample (which removes about a fifth of
it) the median scaled velocity "is now almost completely flat". Chae's paper predates this and has no reply on
this machine. What the first paper offers that bears on the second: its Table 2 gives 0.088 to 0.109 for the
low-acceleration offset across six variants of the sample (two distance limits, two proper-motion cuts, a
stricter selection), and its multiplicity fraction is fixed where gravity is taken to be Newtonian rather than
fitted together with gravity. Both analyses rest on a model of unseen
companions whose parameters are determined from the same velocities that test gravity.

The two evals ask one observable, so each theory gives one function and is scored against both. Whatever a
theory answers, it fails one of them: that is the state of the measurement, not a fact about the theory.
Neither is counted (`counts: false`), by decision of the lead before any theory was run.

**What would settle it** (for [docs/DATA_WISHLIST.md](../../../docs/DATA_WISHLIST.md)): the two catalogues
themselves (per binary: masses, projected separation, relative proper motion with its covariance, and radial
velocities where they exist), so that one selection and one error cut can be applied to both and the
acceleration ratio recomputed here with a stated model of hidden companions. Better still, observations that
remove the modelling: Banik et al. (their section on future prospects, p.40) name direct, speckle or
coronagraphic imaging to find the hidden companions, radial velocities for both stars, and the longer Gaia
DR4 baseline.

**Who is favoured by this eval.** MOND-like theories. By the other one: Newton and general relativity.

## First run (2026-12-16 UTC, no probes)

| theory | wide-binaries-chae2023 | wide-binaries-banik2024 | answer |
|---|---|---|---|
| status-quo (Newtonian limit of general relativity) | FAIL, 9.4σ (χ² = 93.9 for 2) | PASS, 0.4σ | ratio 1: a uniform external field cancels from the relative motion |
| mond (QUMOND adopted for the external field; a0 = 1.1 × 10⁻¹⁰ m/s² as fitted to rotation curves) | TENSION, 3.5σ (χ² = 15.1 for 2) | FAIL, 13.8σ | ratios 1.036 and 1.307 in Chae's two bins (measured 1.12 ± 0.03 and 1.43 ± 0.06); 1.331 in the external-field-dominated limit |

Each row fails one analysis, as it must. One thing the table adds to the two papers: `mond` does not pass
Chae's analysis either. Its boost at g_N ≈ 10⁻⁸·⁹ m/s², eleven times a0, is 3.6%, where Chae's main sample gives
12 ± 3% (3.3σ), and at the lower bin it is 2.1σ below. The comparison in Chae's paper is with AQUAL curves for
circular orbits in a figure; this row uses QUMOND's flux integral with the interpolating function of McGaugh,
Lelli and Schombert and its own a0, nothing fitted to binaries.
