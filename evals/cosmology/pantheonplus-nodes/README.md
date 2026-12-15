# cosmology/pantheonplus-nodes

**Question.** How does the apparent brightness of Type Ia supernovae change with redshift between z = 0.01
and 2.26? Pantheon+ reduced to the distance modulus at 20 redshifts.

**Why a reduced form.** A theory of the expansion predicts a smooth curve μ(z). Of the 1590 numbers in
[cosmology/pantheonplus](../pantheonplus/README.md), about 20 combinations can tell one smooth curve from
another; the other 1570 test the error model of individual supernovae, which was tuned to give χ²/dof ≈ 1.
This eval keeps the first part only, so that a difference of Δχ² = 46 between two theories is judged on 19
degrees of freedom instead of 1589. Union3 is published in this form by its authors
([cosmology/union3-nodes](../union3-nodes/README.md)).

**The reduction** (`compress_to_nodes` in [../_shared.py](../_shared.py)); nothing in it is a cosmological model.

1. Remove the observer's-motion factor from each magnitude: y_i = m_i − 5 log10[(1 + z_hel,i)/(1 + z_cmb,i)].
2. Model y_i = 5 log10(z_i) + Σ_k A_ik d_k, where A interpolates linearly in z between nodes z_k. The term
   5 log10 z is Hubble's law; what is left, d(z) = μ(z) − 5 log10 z, is linear in z at small z for any
   theory that has a Hubble law, so linear interpolation is accurate.
3. Generalised least squares with the full STAT+SYS covariance C: d = (AᵀC⁻¹A)⁻¹AᵀC⁻¹y, Cov = (AᵀC⁻¹A)⁻¹.
   Node moduli μ_k = d_k + 5 log10 z_k, same covariance.

For a theory whose d(z) is piecewise linear on the nodes, χ²(all light curves) = χ²(nodes) + 1375.8 exactly.

**Node positions: a rule fixed before any theory was scored.** The published rule of Union3 (Rubin et al. 2023,
Sec. 5.1): "redshift nodes in steps of 0.05 up to z = 0.8, then redshift steps of 0.1 (or every 10 SNe,
whichever is greater in redshift)". Two details that rule leaves open: the first node is the compilation's
redshift cut (0.01), and the last node is the most distant supernova, merged with its predecessor if fewer
than ten supernovae would lie between them. Result: 20 nodes at 0.01, 0.05, 0.10, …, 0.80, 1.048, 1.351,
2.261; node errors from 0.014 mag (z = 0.05) to 0.15 mag (z = 2.26).

**Is it lossless?** `python3 evals/cosmology/compression_check.py` compares, for parameter-free reference
curves, χ² against all 1590 light curves with 1375.8 + χ² against the nodes:

| reference curve | χ² all light curves | χ² nodes | nodes + 1375.8 − all |
|---|---|---|---|
| Einstein–de Sitter (q0 = +½) | 2101.15 | 725.80 | +0.46 |
| Milne (q0 = 0) | 1451.44 | 74.86 | −0.77 |
| flat ΛCDM, Ω_m = 0.3 | 1406.07 | 30.08 | −0.18 |
| de Sitter (q0 = −1) | 2059.87 | 679.76 | −4.30 |

Within one unit of χ² for anything near the data; a loss of 0.6% for de Sitter, whose curvature across the
three wide intervals above z = 0.8 is the largest of any model considered.

**What the theory sees.** Two redshifts per supernova: `z_cmb`, the cosmological redshift (CMB frame,
corrected for peculiar motion), and `z_hel`, the heliocentric redshift as observed. It returns
`mu_mag` = 5 log10(d_L) plus any constant. It never sees a magnitude. Here `z_hel` = `z_cmb` at each node.

**Scoring.** χ² with the 20 × 20 node covariance after profiling one additive constant; 19 degrees of freedom.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 94.8% | 31.1 / 19 | +0.0 | 2.1 |
| milne | FAIL | 91.2% | 74.9 / 19 | +43.7 | 5.7 |
| asymmetric-tensor | FAIL | 92.3% | 70.1 / 19 | +39.0 | 5.3 |
| eds | FAIL | 66.9% | 726.0 / 19 | +694.9 | 25.3 |
| tired-light | FAIL | 56.8% | 1923.3 / 19 | +1892.2 | 42.7 |
| newton | FAIL | 57.4% | 1787.3 / 19 | +1756.1 | 41.1 |

(2026-12-15.) Flat ΛCDM with Ω_m fitted to this eval alone gives 0.331 ± 0.018 and χ² = 27.0; the declared
status-quo value, 0.295, is a joint fit to all counted cosmology evals and costs 4.1. The empty universe and the CLE distance law
are excluded at more than 5σ; both passed the unreduced eval.

**Known weaknesses.**

- Smoothness is assumed. A theory with structure in μ(z) finer than Δz = 0.05 is tested on its node values
  only; the unreduced eval is the check.
- The status-quo χ² of 31.1 on 19 is on the high side (p = 0.04). The node at z = 1.05, where the
  supernovae are 0.28 ± 0.09 mag fainter than the model, and the node at z = 0.55 carry most of it. The
  reduction exposes this; the unreduced χ² hides it under conservative errors.
- Everything the unreduced eval lists under `theory_laden` is inherited.
- No holdout within the eval; the uncounted DES-SN5YR and Union3 evals are the nearest out-of-sample tests.
- Closeness treats the strongly correlated nodes as independent (the common mode is the free constant).

**Selftest (2026-12-15).** noise: FAIL, closeness 2%, χ²/dof ≈ 5 × 10⁴. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 7.2.
