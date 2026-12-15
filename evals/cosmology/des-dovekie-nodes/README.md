# cosmology/des-dovekie-nodes

**Question.** How does the apparent brightness of Type Ia supernovae change with redshift between z = 0.025 and 1.14? The DES-SN5YR Dovekie re-analysis reduced to the distance modulus at 20 redshifts. This is the counted DES supernova eval.

**Why a reduced form, and how.** As for Pantheon+: see
[cosmology/pantheonplus-nodes](../pantheonplus-nodes/README.md) for the argument and the algebra
(`compress_to_nodes` in [../_shared.py](../_shared.py)). In short: remove the observer's-motion factor,
write μ(z) = 5 log10 z + a function piecewise linear in z between nodes, and take the generalised-least-
squares node values and covariance with the full covariance of the compilation. No cosmological model
enters. For a smooth theory, χ²(all 1820 supernovae) = χ²(nodes) + 1615.2.

**Nodes.** The Union3 rule (Rubin et al. 2023, Sec. 5.1), fixed before any theory was scored: steps of 0.05
to z = 0.8, then 0.1 or ten supernovae; first node at the compilation's cut (0.025), last node at the most
distant supernova. Result: 20 nodes at 0.025, 0.05, 0.10, …, 0.80, 0.9, 1.0, 1.144; node errors 0.017–0.04 mag below z = 0.9, 0.08 mag at the last node.

**Is it lossless?** From `python3 evals/cosmology/compression_check.py`:

| reference curve | χ² all supernovae | χ² nodes | nodes + 1615.2 − all |
|---|---|---|---|
| Einstein–de Sitter (q0 = +½) | 2558.52 | 943.25 | −0.04 |
| Milne (q0 = 0) | 1664.80 | 49.51 | −0.05 |
| flat ΛCDM, Ω_m = 0.3 | 1635.56 | 20.24 | −0.07 |
| de Sitter (q0 = −1) | 2559.95 | 944.49 | −0.23 |

**What the theory sees.** Two redshifts per supernova: `z_cmb`, the cosmological redshift (CMB frame,
corrected for peculiar motion), and `z_hel`, the heliocentric redshift as observed. It returns
`mu_mag` = 5 log10(d_L) plus any constant. It never sees a magnitude. Here `z_hel` = `z_cmb` at each node.

**Scoring.** χ² with the 20 × 20 node covariance after profiling one additive constant; 19 degrees of freedom.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 97.6% | 21.7 / 19 | +0.0 | 1.0 |
| milne | TENSION | 94.7% | 49.5 / 19 | +27.8 | 3.8 |
| asymmetric-tensor | TENSION | 95.1% | 45.4 / 19 | +23.6 | 3.4 |
| eds | FAIL | 69.1% | 943.5 / 19 | +921.8 | 29.2 |
| tired-light | FAIL | 59.2% | 2581.4 / 19 | +2559.6 | 49.7 |
| newton | FAIL | 60.2% | 2382.5 / 19 | +2360.8 | 47.7 |

(2026-12-15.) χ² = 21.7 on 19 at the status-quo Ω_m = 0.295 (a joint fit that includes this eval), against
16.1 at this eval's own best Ω_m = 0.330 ± 0.015. The empty universe and the CLE law are in tension at
3.4–3.8σ (Δχ² = 24–28), not excluded at 5σ by this compilation alone.

**Known weaknesses.**

- Inherits the `theory_laden` list of the unreduced eval. The paper describing the recalibration is not on
  this machine.
- The low-redshift anchor (197 supernovae, 11% of the sample) is also in Pantheon+, whose node eval is
  counted too, and Pantheon+ contains the DES three-year spectroscopic sample. The two counted supernova
  evals are therefore not independent; nobody has published their covariance.
- Smoothness is assumed (structure in μ(z) finer than Δz = 0.05 is not seen);
  [cosmology/des-dovekie](../des-dovekie/README.md) is the check without that assumption.
- No holdout within the eval.

**Selftest (2026-12-15).** noise: FAIL, closeness −2%, χ²/dof ≈ 9 × 10⁴. oracle: PASS at 100%, flagged `lookup-like`. Mutation: FAIL, χ²/dof 7.8.
