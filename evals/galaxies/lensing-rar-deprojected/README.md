# galaxies/lensing-rar-deprojected

**Question.** Around isolated galaxies, at distances where the visible matter alone would produce the
Newtonian acceleration g_bar (from 4 × 10⁻¹² down to 1.4 × 10⁻¹⁵ m/s², about 40 kpc to about 2 Mpc for a
typical lens of 5 × 10¹⁰ M☉), what radial acceleration does the weak lensing of background galaxies imply?

**Why it is in the suite.** The pack's README lists "the lensing signal beyond 0.3 Mpc, where theories differ
most (an NFW halo ends, a √g_bar law does not)" as missing. This table is the only one on this machine that
gives that signal point by point with errors: eight of its fifteen points lie below g_bar = 10⁻¹³ m/s²,
i.e. beyond about 0.3 Mpc. It extends the relation that galaxies/sparc-rar-binned scores in rotation curves
(down to about 10⁻¹² m/s²) by three more decades.

**Data.** Mistele, McGaugh, Lelli, Schombert & Li (JCAP 04 (2024) 020, arXiv:2310.15248), Table 1: log g_bar,
log g_obs, a statistical and a systematic error for each of 15 bins, from the stacked tangential shear of
KiDS-1000 around isolated KiDS-bright lenses of both types. Typed in
[data/mistele2023/paper_values.yaml](../../../data/mistele2023/paper_values.yaml), one line per table row; nothing
was read off a figure. One case of 15 points; no holdout.

**What a theory is given.** The 15 values of g_bar, nothing else. The observable is the existing
`galaxy.radial_acceleration`, so every theory that answers galaxies/sparc-rar-binned answers here without
change, at accelerations up to a thousand times smaller.

**Scoring and error model (written before any theory was run).** Residuals in log₁₀ g_obs. Covariance =
diag(statistical² + systematic²) from the table, plus the authors' fixed 0.1 dex (stellar-mass scale) as one
mode common to all points. Without the common mode the per-point errors are 0.05 to 0.10 dex for the first twelve points and 0.15,
0.26 and 0.68 dex for the last three. Verdict band on χ²/dof: PASS ≤ 2, TENSION ≤ 4, FAIL beyond. Not in the error:
failure of the isolation criterion, and the correlation between neighbouring points.

**Not counted.** `counts: false`: same lenses as galaxies/kids-lensing-rar; shown for reference, not summed.

**Who is favoured.** The MOND family (mond, teves, fluid4d, asymmetric-tensor-fork, verlinde-emergent): the
paper is by the group that proposed the relation, and binning by g_bar with all masses stacked together is the
reduction natural to a law g_obs(g_bar). ΛCDM has no such law; the status-quo theory abstains on this
observable and appears as OUT OF SCOPE. That is not a failure of ΛCDM to fit these data, and the paper does
not fit a halo model to this table either. The comparison with a halo is made, approximately, in
galaxies/lensing-btfr and galaxies/lensing-circular-velocity.

**What is theory-laden** (the full list is in `eval.yaml`):

- g_obs is G M(R)/R² deprojected from the shear assuming general-relativistic thin lensing, **spherical
  symmetry**, and that light and matter follow the same potential. The integral runs to infinity and is
  extrapolated beyond the last bin; the authors' systematic column is their estimate of that.
- **Isolation** is judged with photometric redshifts. By the estimate the authors themselves adopt, it may
  fail for g_bar < 10⁻¹³ m/s²: eight of the fifteen points, exactly the ones that are new here. They argue
  that late types are safe down to 10⁻¹⁴ (four points lie below that too) and are concerned about early
  types from 10⁻¹³ on; the table mixes both. Missed neighbours add signal at large radius, which moves g_obs
  towards a √g_bar law and away from an isolated halo.
- g_bar is a point mass from photometric stellar masses and gas scaling relations; the 0.1 dex common mode is
  the authors' translation of a 0.2 dex mass error *assuming* g_obs ∝ √g_bar.
- Points are stacks over lenses of different mass at different radii; the question is well posed only for a
  theory in which g_obs depends on g_bar alone.

**Known weaknesses.**

- The covariance between points is not published. Neighbouring points share data through the deprojection.
- The seven points above 10⁻¹³ m/s² repeat, in another reduction, what galaxies/kids-lensing-rar counts.
- The last three points have errors of 0.15 to 0.68 dex and decide nothing; the weight of the "beyond
  0.3 Mpc" range rests on five points (log g_bar from −13.13 to −14.12).
- With one input, a theory whose law depends on mass or on redshift (the fork's a₀/(1+z)) answers with
  whatever it assumes for them; the lenses are at redshift 0.1 to 0.5.

## First run (2026-12-15, after the eval and its error model were committed; nothing was changed afterwards)

log₁₀ g_obs at the 15 points (g_bar decreasing), with probes.

| theory | points 1–7 (g_bar > 10⁻¹³) | points 8–12 | points 13–15 | χ²/dof | verdict |
|---|---|---|---|---|---|
| **measured** | −10.65 −10.78 −10.88 −11.00 −11.11 −11.21 −11.29 | −11.47 −11.59 −11.76 −11.93 −12.08 | −12.27 −12.44 −12.85 | | |
| mond (teves borrows it) | −10.64 −10.77 −10.91 −11.04 −11.16 −11.29 −11.42 | −11.54 −11.67 −11.79 −11.91 −12.04 | −12.16 −12.28 −12.41 | 0.57 | PASS |
| asymmetric-tensor-fork | −10.64 −10.77 −10.91 −11.04 −11.16 −11.29 −11.42 | −11.54 −11.66 −11.79 −11.91 −12.04 | −12.16 −12.28 −12.41 | 0.57 | PASS |
| fluid4d | −10.68 −10.82 −10.95 −11.08 −11.20 −11.33 −11.46 | −11.58 −11.71 −11.84 −11.96 −12.08 | −12.21 −12.33 −12.45 | 0.62 | PASS |
| superfluid-dark-matter | −10.59 −10.73 −10.87 −11.00 −11.13 −11.26 −11.39 | −11.51 −11.64 −11.77 −11.89 −12.02 | −12.14 −12.26 −12.39 | 0.63 | PASS |
| verlinde-emergent | −10.60 −10.74 −10.88 −11.01 −11.14 −11.27 −11.40 | −11.53 −11.65 −11.78 −11.90 −12.03 | −12.16 −12.28 −12.40 | 0.64 | PASS |
| newton | −11.41 −11.65 −11.90 −12.15 −12.39 −12.64 −12.89 | −13.13 −13.38 −13.63 −13.87 −14.12 | −14.37 −14.61 −14.86 | 44.7 | FAIL |
| status-quo | abstains: "Lambda-CDM has no law g_obs(g_bar)" | | | | OUT OF SCOPE |

What this does and does not show:

- **It is the paper's own claim, reproduced, and no more.** The authors state that the fit function of the
  kinematic relation, extrapolated, "matches the weak lensing data well"; a law fitted to SPARC rotation curves
  and asked here about accelerations a thousand times smaller lands within 0.13 dex of the first twelve
  points. χ²/dof of 0.6 is below 1 because the 0.1 dex common mode absorbs the mean offset; it is not evidence
  of anything finer. We checked that no theory sees the targets: the only input is g_bar, and mond's a₀ is
  fitted to galaxies/sparc-rotation-curves.
- **It does not rank the √g_bar laws against each other.** Five theories with different physics pass with
  the same score; their answers differ by at most 0.09 dex, less than the common mode.
- **It does not test ΛCDM.** The status quo is out of scope by the form of the question. The one theory that
  fails is gravity of the visible matter alone. So the eval establishes that *something* continues the
  rotation-curve relation to about 1 Mpc around these lenses, if they are isolated, and does not say what.
- The residuals of the √g_bar laws are not random: the data lie above them by 0.03 to 0.13 dex at points 3 to
  10 and below them at points 11 to 15 (by 0.44 dex at the last, whose error is 0.68). Without the covariance
  between points that pattern cannot be weighed.
