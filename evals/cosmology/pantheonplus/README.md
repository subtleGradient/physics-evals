# cosmology/pantheonplus

**Question.** Given the redshift of a Type Ia supernova, how bright does it appear? Every light curve of the
Pantheon+ compilation that its authors use for cosmology, with their full covariance.

**Status: shown, not counted** (`counts: false`). The sharp version of this test is
[cosmology/pantheonplus-nodes](../pantheonplus-nodes/README.md), which counts. This eval is the check on
that reduction: the data as published, with no smoothness assumption.

**Data.** Pantheon+ (Scolnic et al. 2022; Brout et al. 2022, arXiv:2202.04077): 1701 light curves of 1550
supernovae, 0.001 < z < 2.26, with a 1701 × 1701 statistical + systematic covariance. The recipe is the
compilation's own for fits without the SH0ES Cepheid calibration (Brout et al. 2022, Eq. 9–10, Sec. 3.1.2
and Fig. 16): data vector `m_b_corr`, model redshift `zHD`, heliocentric redshift in the (1 + z) factor,
`zHD > 0.01`. That leaves **1590 light curves of 1473 supernovae**; the sub-block of the covariance is used
as is. Ten light curves of Cepheid-host supernovae lie above the cut and stay in as ordinary objects.
The files are referenced in the owner's uploads (33 MB); the covariance is parsed once and cached as
`.cache/cosmology/pantheonplus-statsys-*.npy`.

**What the theory sees.** Two redshifts per supernova: `z_cmb`, the cosmological redshift (CMB frame,
corrected for peculiar motion), and `z_hel`, the heliocentric redshift as observed. It returns
`mu_mag` = 5 log10(d_L) plus any constant. It never sees a magnitude.

**Scoring.** χ² with the published covariance after the scorer profiles one additive constant (the absolute
magnitude and H0 are degenerate; no theory is asked for either). 1589 degrees of freedom. Check against the
literature: flat ΛCDM with Ω_m fitted to this eval gives Ω_m = 0.332 ± 0.018 and χ² = 1402.9 (Brout et al.
2022: 0.334 ± 0.018).

**What a goodness-of-fit verdict can and cannot say here.** The error model contains an intrinsic-scatter
term set so that the reduced χ² of the Hubble diagram is one, and it is conservative: the best flat ΛCDM
has χ²/dof = 0.88. The expected χ² of a *correct* theory is therefore about 190 below the number of points,
and a theory that is worse by Δχ² = 50 still "passes". That is what happens to the empty universe:

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 97.0% | 1407.1 / 1589 | +0.0 | 0.0 |
| milne | PASS | 96.9% | 1451.4 / 1589 | +44.3 | 0.0 |
| asymmetric-tensor | PASS | 96.9% | 1449.0 / 1589 | +41.8 | 0.0 |
| eds | FAIL | 93.4% | 2101.3 / 1589 | +694.2 | 8.4 |
| tired-light | FAIL | 88.2% | 3302.2 / 1589 | +1895.0 | 23.5 |
| newton | FAIL | 88.6% | 3169.0 / 1589 | +1761.8 | 22.0 |

(2026-12-15; status-quo at its declared Ω_m = 0.295, a joint fit to all counted cosmology evals, hence
1407.1 rather than the 1402.9 of this eval's own best Ω_m.) The difference of 44–48 between Milne and ΛCDM
is a 6–7σ statement as a likelihood ratio and invisible as a goodness of fit. The scoreboard prints Δχ² next to the verdict for this reason, and the node
eval turns it into a verdict.

**Known weaknesses.**

- Everything under `theory_laden` in [eval.yaml](eval.yaml): standardisation coefficients fitted on the same
  Hubble diagram, bias corrections simulated in flat ΛCDM (Ω_M = 0.3), peculiar-velocity corrections from a
  linear-theory flow model, an error floor tuned to χ²/dof = 1.
- No holdout: the compilation is one correlated block. The status-quo parameters are fitted on the node
  form of these same data (among others), so this eval is not an independent test of them.
- The closeness score treats the 1590 magnitudes as independent and is dominated by the trivial part of the
  answer (distant things are fainter): even the Euclidean Hubble law scores 89%. Read χ².

**Selftest (2026-12-15).** noise: FAIL, closeness 1%, χ²/dof ≈ 1.9 × 10³. oracle: PASS at 100%, flagged
`lookup-like`. Mutation (a quarter of the targets moved by 5σ): FAIL, χ²/dof 7.5.
