# galaxies/lensing-btfr

**Question.** Given the baryonic mass of a sample of isolated galaxies, late-type or early-type, what flat circular speed does the weak lensing of background galaxies imply between 50 and 300 kpc (asked at 134 kpc)?

**Why it is in the suite.** The baryonic Tully-Fisher relation of galaxies/sparc-btfr is measured with gas inside some tens of kpc and for disks only. Here the same question is asked with a different probe (light bending instead of orbiting gas), at several times the radius, and for early-type galaxies too, which have no rotating gas disk. A theory whose answer depends on galaxy type, on radius or on the probe is exposed.

**Data.** Mistele, McGaugh, Lelli, Schombert & Li (2024, ApJL 969, L3, arXiv:2406.09685), Table 2, the
rows "LTG (R < 300 kpc)" and "ETG (R < 300 kpc)": four baryonic-mass bins of late-type lenses and three of
early-type lenses (the lightest early-type bin has too few lenses and is not in the table). Each row is the
circular speed inferred from the stacked tangential shear of KiDS-1000 around 5,000 to 32,000 isolated
KiDS-bright lenses, averaged by the authors over the radial bins between 50 and 300 kpc, with its statistical
error, and the "properly averaged" baryonic mass of the stack. The numbers are typed in
[data/mistele2024/paper_values.yaml](../../../data/mistele2024/paper_values.yaml) with a table-row or page reference
each; nothing was read off a figure. The rows "All" are the union of the two types and are not scored. Seven
cases: six in the dev split, one held out (so the holdout says almost nothing here).

**What a theory is given.** The stellar and gas mass of the stack, one radius (134 kpc, the geometric mean of
the centres of the six radial bins averaged), the Newtonian speed of the baryons as a point mass at that radius
(20 to 80 km/s), and the typical lens redshift 0.2. The observable is the existing `galaxy.tully_fisher`, so every
theory that answers galaxies/sparc-btfr answers here without change: it is asked the same question about a much
larger radius. There is no `disk_scale_length_kpc`: a stack has none.

**Scoring and error model (written before any theory was run).** One number per case, Gaussian.
σ² = (published statistical error)² + (slope × 0.1 dex × ln 10 × V)², where 0.1 dex is the authors' systematic
on the stellar mass-to-light ratio (note of Table 2) and "slope" is the least-squares slope of log V on log M_b
over the seven rows (0.22), the same rule as galaxies/sparc-btfr. The resulting errors are 13 to 20 km/s
(6 to 10%). Verdict band on χ²/dof: PASS ≤ 2, TENSION ≤ 4, FAIL beyond. Not in the error: the deprojection
systematic, any failure of the isolation criterion, and the error made by asking for one radius instead of the
authors' weighted average.

**Not counted.** `counts: false`: same lenses as galaxies/kids-lensing-rar; shown for reference, not summed. galaxies/lensing-circular-velocity scores the same lenses over the nested range 50 to 1000 kpc.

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
  flatten a falling curve. The range of this eval, 50 to 300 kpc, is the one both analyses regard as safe.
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
- Late and early types are scored as independent; they share the source galaxies and the shear calibration.

## First run (2026-12-15, after the eval and its error model were committed; nothing was changed afterwards)

Speeds in km/s, all seven cases, no probes.

| theory | LTG 1 | LTG 2 | LTG 3 | LTG 4 | ETG 2 | ETG 3 | ETG 4 | χ²/dof | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **measured** | 137.4 | 180.1 | 200.5 | 236.1 | 197.4 | 211 | 266.5 |  |  |
| σ used | 13.7 | 16.3 | 15.5 | 19.7 | 20.2 | 15.4 | 14.8 |  |  |
| verlinde-emergent | 118 | 166 | 199 | 237 | 168 | 201 | 247 | 1.12 | PASS |
| mond (teves borrows it) | 116 | 163 | 194 | 229 | 165 | 196 | 239 | 1.75 | PASS |
| fluid4d | 110 | 155 | 184 | 218 | 157 | 187 | 228 | 3.64 | TENSION |
| asymmetric-tensor-fork | 110 | 154 | 182 | 213 | 155 | 184 | 222 | 4.41 | FAIL |
| status-quo (approximate) | 107 | 166 | 242 | 376 | 168 | 229 | 348 | 10.13 | FAIL |
| superfluid-dark-matter | 108 | 186 | 337 | 447 | 189 | 328 | 435 | 31.9 | FAIL |
| newton | 20 | 38 | 54 | 74 | 39 | 55 | 80 | 316 | FAIL |

What this does and does not show:

- **Nobody is tested on flatness here.** Every verdict above is decided by normalisation and by the slope with
  mass. The laws with V⁴ ∝ M all answer too low (mond by 3 to 16%). The sign and size are those of the known
  zero-point offset: V⁴ = a₀ G M with the mond theory's fitted a₀ = 1.1 × 10⁻¹⁰ m/s² is 68 M☉ (km/s)⁻⁴, against
  47 to 49 measured in SPARC (the "measured" column of PR-001 in [../prereg/](../prereg/README.md)), 0.14 to
  0.17 dex in mass or 8 to 10% in speed. The variants with a smaller effective a₀ (fluid4d; the fork, whose a₀/(1+z) at z = 0.2 costs it
  another 4.5%) are moved from PASS to TENSION or FAIL by that alone.
- **The status quo fails on its halo masses, not on the shape of its halos.** Its abundance-matching recipe
  gives the heaviest late-type stack a halo that moves at 376 km/s where 236 is measured, and the lightest one
  107 where 137 is measured: a slope with mass about twice the observed one. The authors avoid this
  by choosing the one stellar-to-halo-mass relation (Kravtsov et al. 2018) that "does not overshoot the
  circular velocities at small radii in the high-mass bins" (p. 5). The stellar masses here are on the
  Schombert & McGaugh scale, and the lenses are isolated, which the relation in the status-quo theory was not
  calibrated for. This cell is a verdict on "one mean halo per stack from a general-population relation",
  flagged approximate.
- The part of the data that bears on flatness is the comparison of the two columns of Table 2. The ratio
  V(50–1000 kpc) / V(50–300 kpc) is measured as 0.96, 0.94, 0.99, 1.01 (late types) and 1.01, 1.08, 0.99
  (early types); between the two radii asked (247 and 134 kpc) the answers above change by a factor 0.99
  (mond, fluid4d), 0.98 (verlinde-emergent), 1.00 (fork), 0.86 to 0.93 (status-quo) and 0.74 (newton).
  The two columns share six of ten radial bins, so the ratio has no usable error without the covariance, and
  it is not scored.

## Sensitivity to the treatment of the mass-to-light systematic (added after the first run; the eval is unchanged)

The authors' 0.1 dex stellar mass-to-light systematic is scored here per stack, as if independent
(see "theory-laden" above; fixed before any theory was run). It is in fact common to the stacks
of a type, and the independent reviewer redid the score with one common offset profiled with that
prior (`review/lensing_btfr_common_mode.py`). χ²/dof as scored, then with the common offset:

| theory | lensing-btfr | lensing-circular-velocity |
|---|---|---|
| mond | 1.75 → 1.06 | 2.40 → 1.60 |
| fluid4d | 3.64 → 1.64 | 4.68 → 2.13 |
| asymmetric-tensor-fork | 4.41 → 1.98 | 4.97 → 2.34 |
| status-quo (approximate halo recipe) | 10.1 → 13.8 | 9.7 → 22.2 |

What holds under both treatments: every V⁴ = a₀ G M law answers low, mond by 9 to 10% in speed,
fluid4d by 14%, the fork by 15%, which is 1.7 to 2.9 times the quoted systematic; the status quo's
failure is one of shape and gets worse. The verdict of the MOND family on these two evals therefore
depends on how the systematic is treated, and neither treatment was chosen with the answers in view
for the scored version.
