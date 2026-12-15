# cosmology/shoes-distance-ladder

**Question.** How far away, in megaparsecs, is a Type Ia supernova at redshift 0.023 to 0.15? Absolute
distances: the theory's Hubble constant is tested.

**Why it is here.** Every other supernova eval of the pack profiles the absolute magnitude away. This one
keeps it, calibrated by the Cepheid distance ladder. It is the eval on which the standard model, with its
Hubble constant tied to the CMB, is in tension: the "Hubble tension". A suite that showed only the evals the
consensus passes would not be doing its job.

**Data.** Pantheon+ with the SH0ES calibration (Brout et al. 2022, arXiv:2202.04077; Cepheid host distances
from Riess et al. 2022, column `CEPH_DIST`). Rows: the 277 light curves flagged `USED_IN_SH0ES_HF`
(0.023 < z < 0.15, the SH0ES Hubble-flow sample) and the 77 light curves of supernovae in 37 Cepheid hosts
(`IS_CALIBRATOR`). The likelihood is the paper's Eq. 14–15: for a calibrator the residual is
m − M − μ_Cepheid, for a Hubble-flow supernova m − M − μ_model(z), one absolute magnitude M, and the STAT+SYS
covariance, which extends to the calibrators and contains the covariance of the Cepheid distances.

**Reduction** (`distance_ladder_nodes` in [../_shared.py](../_shared.py)). As in
[cosmology/pantheonplus-nodes](../pantheonplus-nodes/README.md), with M as one more unknown tied down by
the calibrators: generalised least squares for M and for μ(z) − 5 log10 z at nodes, M marginalised. The node
rule gives four nodes (0.023, 0.05, 0.10, 0.149). The node moduli are absolute, 5 log10(d_L/10 pc); their
errors are 0.035–0.045 mag, of which 0.030 mag is common to all four (M = −19.248 ± 0.030, that is 1.4% in
distance). For a smooth theory, χ² of the full 354-row likelihood with M profiled = χ² of the nodes + 297.5;
checked for flat ΛCDM at H0 = 65–75 and for Einstein–de Sitter and empty models to better than 0.13.

**Check against the literature.** The full likelihood (all rows with z > 0.01 or calibrator, flat ΛCDM,
M free) run through the same loader gives H0 = 73.5 ± 1.0 km/s/Mpc and Ω_m = 0.332; Brout et al. 2022 (Table 3)
quote 73.6 ± 1.1 and 0.334 ± 0.018 for flat ΛCDM.

**What the theory sees.** `z_cmb` and `z_hel` (equal at the nodes). It returns `mu_mag`, absolute.

**Scoring.** χ² with the 4 × 4 node covariance, nothing profiled: 4 degrees of freedom.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | TENSION | 71.5% | 23.8 / 4 | +18.5 | 3.9 |
| milne | PASS | 97.3% | 5.3 / 4 | +0.0 | 1.1 |
| asymmetric-tensor | PASS | 96.4% | 5.6 / 4 | +0.3 | 1.2 |
| eds | FAIL | 31.8% | 896.6 / 4 | +891.4 | 29.6 |
| tired-light | FAIL | 88.8% | 35.6 / 4 | +30.4 | 5.1 |
| newton | ABSTAIN | | | | |

(2026-12-15.) status-quo, with H0 = 68.85 from its joint fit, predicts distances 6.8% larger than the ladder
measures (0.14 mag): TENSION at 3.9σ. Its fit already includes this eval; without it the fit gives
H0 = 67.8 and the misfit is 5.0σ (χ² = 34.1). The CMB acoustic angle does not let H0 move further. Milne, whose
only number is H0, fits the ladder (71.7) and fails every shape eval. The CLE law passes: its scale radius
K = 4200.4 Mpc (H0 = 71.4) was fitted by its author to these magnitudes with this calibration, so for it this
eval is a restatement, declared `fitted`. Einstein–de Sitter, held to the CMB angle, is out by a factor of 1.57.

**Known weaknesses.**

- **The ladder itself.** The result rests on the Cepheid period–luminosity relation, its metallicity
  dependence, crowded-field photometry and the assumption that supernovae in Cepheid hosts are like those in
  the Hubble flow. Other calibrations of the same supernovae (tip of the red giant branch, J-region AGB
  stars) give lower values of H0; they are not on this machine. The paper that describes the Cepheid
  analysis (Riess et al. 2022) is not on this machine either.
- Four nodes dilute a one-number discrepancy: the same misfit on one degree of freedom would be 4.4σ.
- The nodes share light curves with cosmology/pantheonplus-nodes; the information added here is the
  absolute scale.
- Peculiar velocities matter at z ≈ 0.023–0.05 and are corrected with a flow model; they are in the covariance.
- A theory has to return absolute distances. One that states no H0 abstains (the Euclidean Hubble law here).

**Selftest (2026-12-15).** noise: FAIL, closeness −4%, χ²/dof ≈ 4 × 10⁴. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 13.6.
