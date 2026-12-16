# galaxies/lensing-circular-velocity

**Question.** Given the baryonic mass of a sample of isolated galaxies, what circular speed does the weak lensing of background galaxies imply between 50 kpc and 1 Mpc (asked at 247 kpc)?

**Why it is in the suite.** The pack's README lists "the lensing signal beyond 0.3 Mpc, where theories differ most" as missing. Out there the circular speed of an NFW halo has turned over and falls, while a law g ∝ √g_bar keeps it constant. The only tabulated numbers on this machine that reach beyond 0.3 Mpc are these averages; four of the ten radial bins they average lie beyond it.

**Data.** Mistele, McGaugh, Lelli, Schombert & Li (2024, ApJL 969, L3, arXiv:2406.09685), Table 2, the
rows "LTG (R < 1000 kpc)" and "ETG (R < 1000 kpc)": four baryonic-mass bins of late-type lenses and three of
early-type lenses (the lightest early-type bin has too few lenses and is not in the table). Each row is the
circular speed inferred from the stacked tangential shear of KiDS-1000 around 5,000 to 32,000 isolated
KiDS-bright lenses, averaged by the authors over the radial bins between 50 and 1000 kpc, with its statistical
error, and the "properly averaged" baryonic mass of the stack. The numbers are typed in
[data/mistele2024/paper_values.yaml](../../../data/mistele2024/paper_values.yaml) with a table-row or page reference
each; nothing was read off a figure. The rows "All" are the union of the two types and are not scored. Seven
cases: five in the dev split, two held out.

**What a theory is given.** The stellar and gas mass of the stack, one radius (247 kpc, the geometric mean of
the centres of the ten radial bins averaged), the Newtonian speed of the baryons as a point mass at that radius
(14 to 59 km/s), and the typical lens redshift 0.2. The observable is the existing `galaxy.tully_fisher`, so every
theory that answers galaxies/sparc-btfr answers here without change: it is asked the same question about a much
larger radius. There is no `disk_scale_length_kpc`: a stack has none.

**Scoring and error model (written before any theory was run).** One number per case, Gaussian.
σ² = (published statistical error)² + (slope × 0.1 dex × ln 10 × V)², where 0.1 dex is the authors' systematic
on the stellar mass-to-light ratio (note of Table 2) and "slope" is the least-squares slope of log V on log M_b
over the seven rows (0.24), the same rule as galaxies/sparc-btfr. The resulting errors are 13 to 20 km/s
(6 to 10%). Verdict band on χ²/dof: PASS ≤ 2, TENSION ≤ 4, FAIL beyond. Not in the error: the deprojection
systematic, any failure of the isolation criterion, and the error made by asking for one radius instead of the
authors' weighted average.

**Not counted.** `counts: false`: same lenses as galaxies/kids-lensing-rar; shown for reference, not summed. galaxies/lensing-btfr scores the same lenses over the nested range 50 to 300 kpc.

**Who is favoured.** The MOND family (mond, fluid4d, asymmetric-tensor-fork, verlinde-emergent): the paper is by
the group that proposed the relation, and the reduction (one "flat" speed per stack, a mass average built for
V⁴ ∝ M) is the one natural to that picture. The status quo's cell is its one-halo recipe extrapolated to
0.1–1 Mpc, with no two-halo term and no scatter of halo mass within a stack: it is approximate, and should be
read as such.

**What is theory-laden** (the full list is in `eval.yaml`):

- The "circular speed" is √(g_obs R) with g_obs deprojected from the excess surface density assuming
  general-relativistic thin lensing, **spherical symmetry**, and that light and matter follow the same potential.
  A theory with a different light coupling needs its own statement of the shear.
- **Isolation** is judged with photometric redshifts. The earlier analysis of the same survey (Brouwer et al.
  2021) vouches for its criterion only out to 0.3 Mpc; the authors here argue for about 1 Mpc from the stability
  of their result, and call 300 kpc a conservative bound. Missed neighbours add signal at large radius and
  flatten a falling curve. Four of the ten radial bins of this eval lie beyond 0.3 Mpc, so this caveat applies in full: a theory with halos is entitled to say that the measurement at large radius is not of isolated objects.
- **One radius for an average.** The weights of the authors' radial average are not published. For a flat
  curve the choice of radius is irrelevant; for a falling curve it is not.
- The split of the baryonic mass into stars and gas is ours (the authors' scaling relations inverted at the
  tabulated mass).
- **The 0.1 dex mass systematic is a common mode and is not modelled as one.** The harness has no covariance
  between the scalar cases of this observable, so the term is added in quadrature to each row. That inflates the
  per-row errors from 5–18 km/s to 13–20 km/s: a wrong slope or type dependence looks less significant than it
  is, and the χ² of a wrong normalisation is not that of a common-mode fit (a uniform offset of one σ_sys costs
  about 4 units here, about 1 with a true common mode). Look at the per-case residuals.

**Known weaknesses.**

- Seven numbers, each an average over radius. The paper's Table 1 (speed per radial bin, 15 bins to 3 Mpc) is
  printed only as a five-row excerpt inside 115 kpc; the full table is machine-readable and not on this
  machine, and the covariance is "available on request". With them this eval would be replaced by a
  point-by-point one, and the question of *where* the curve stops being flat could be asked directly.
- The status-quo answer is one NFW halo at the mean stellar mass. A real stack mixes halo masses, and the
  signal around imperfectly isolated lenses contains a two-halo term that the authors discuss (their Fig. 2 and
  Appendix C) and the status-quo theory does not compute. A failure of the status quo here is therefore a
  failure of "one isolated NFW halo per stack", which is the comparison the paper makes, not of ΛCDM with
  large-scale structure.
- A law with V⁴ ∝ M was used by the authors to define the averaged mass (their Appendix A) and to choose
  what to tabulate. The table favours such a law by construction in that one respect; the size of the effect
  is below 4% in mass except in the lightest bin (20%), according to the paper (p. 3).
- Six of the ten radial bins are inside 0.3 Mpc, where galaxies/kids-lensing-rar scores the same survey point by point. The new information is diluted; a theory can pass here on the strength of the inner bins.
