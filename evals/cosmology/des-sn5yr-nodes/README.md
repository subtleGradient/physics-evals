# cosmology/des-sn5yr-nodes

**Question.** How does the apparent brightness of Type Ia supernovae change with redshift between z = 0.025 and 1.12? DES-SN5YR (release 1.3, original calibration) reduced to the distance modulus at 20 redshifts.

**Status: shown, not counted** (`counts: false`): the same supernovae with the collaboration's later calibration are counted in [cosmology/des-dovekie-nodes](../des-dovekie-nodes/README.md). The original release is the refereed result; the difference between the two is a direct view of calibration systematics.

**Why a reduced form, and how.** As for Pantheon+: see
[cosmology/pantheonplus-nodes](../pantheonplus-nodes/README.md) for the argument and the algebra
(`compress_to_nodes` in [../_shared.py](../_shared.py)). In short: remove the observer's-motion factor,
write μ(z) = 5 log10 z + a function piecewise linear in z between nodes, and take the generalised-least-
squares node values and covariance with the full covariance of the compilation. No cosmological model
enters. For a smooth theory, χ²(all 1829 supernovae) = χ²(nodes) + 1616.9.

**Nodes.** The Union3 rule (Rubin et al. 2023, Sec. 5.1), fixed before any theory was scored: steps of 0.05
to z = 0.8, then 0.1 or ten supernovae; first node at the compilation's cut (0.025), last node at the most
distant supernova. Result: 20 nodes at 0.025, 0.05, 0.10, …, 0.80, 0.9, 1.0, 1.121; node errors 0.016–0.04 mag below z = 0.9, 0.09 mag at the last node.

**Is it lossless?** From `python3 evals/cosmology/compression_check.py`:

| reference curve | χ² all supernovae | χ² nodes | nodes + 1616.9 − all |
|---|---|---|---|
| Einstein–de Sitter (q0 = +½) | 2394.78 | 777.83 | −0.06 |
| Milne (q0 = 0) | 1665.13 | 48.17 | −0.06 |
| flat ΛCDM, Ω_m = 0.3 | 1650.34 | 33.31 | −0.14 |
| de Sitter (q0 = −1) | 2510.04 | 892.91 | −0.23 |

**What the theory sees.** Two redshifts per supernova: `z_cmb`, the cosmological redshift (CMB frame,
corrected for peculiar motion), and `z_hel`, the heliocentric redshift as observed. It returns
`mu_mag` = 5 log10(d_L) plus any constant. It never sees a magnitude. Here `z_hel` = `z_cmb` at each node.

**Scoring.** χ² with the 20 × 20 node covariance after profiling one additive constant; 19 degrees of freedom.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 95.8% | 35.4 / 19 | +0.0 | 2.5 |
| milne | TENSION | 94.8% | 48.2 / 19 | +12.8 | 3.7 |
| asymmetric-tensor | TENSION | 94.9% | 50.0 / 19 | +14.6 | 3.8 |
| eds | FAIL | 70.2% | 778.1 / 19 | +742.6 | 26.3 |
| tired-light | FAIL | 59.5% | 2173.5 / 19 | +2138.1 | 45.5 |
| newton | FAIL | 60.6% | 2008.7 / 19 | +1973.3 | 43.7 |

(2026-12-15.) This eval is out of sample for the status-quo Ω_m = 0.295 (a joint fit to the counted evals):
χ² = 35.4 on 19 (p = 0.012), against 23.0 at this eval's own best Ω_m = 0.352 ± 0.017. The two lowest nodes
(z = 0.025 and 0.05, the external low-redshift sample) sit 0.05 mag fainter than the model relative to the
DES supernovae and carry much of it. The recalibrated release reduces this (21.7). The empty
universe and the CLE law are in tension at 3.7–3.8σ, not excluded.

**Known weaknesses.**

- Inherits the `theory_laden` list of the unreduced eval: photometric classification, bias corrections
  simulated in a reference cosmology, an error floor tuned to χ²/dof = 1.
- The low-redshift anchor (194 supernovae) is shared with Pantheon+.
- Smoothness is assumed (structure in μ(z) finer than Δz = 0.05 is not seen);
  [cosmology/des-sn5yr](../des-sn5yr/README.md) is the check without that assumption.
- No holdout within the eval.

**Selftest (2026-12-15).** noise: FAIL, closeness 0%, χ²/dof ≈ 8 × 10⁴. oracle: PASS at 100%, flagged `lookup-like`. Mutation: FAIL, χ²/dof 7.9.
