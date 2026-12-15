# cosmology/planck2018-primordial

**Question.** By how much does the power of the primordial density fluctuations change with scale (the
scalar spectral index n_s; 1 means scale-invariant), and how strong are primordial gravitational waves
relative to them (the tensor-to-scalar ratio r)?

**Why it is here.** It is a number that a theory of the early universe can derive and the standard model
cannot: in ΛCDM n_s is one of six fitted parameters. The eval exists to show that difference on the
scoreboard. It is also one of the few places where a famous simple guess (exact scale invariance) is excluded.

**Data.** Planck 2018 results VI (arXiv:1807.06209), typed into `data/planck-2018/cmb_summary.yaml` with page
references:

- n_s = 0.9649 ± 0.0042 at k = 0.05 Mpc⁻¹ (Table 2 and Eq. 21; base ΛCDM, TT,TE,EE+lowE+lensing);
- r < 0.058 at 95% at k = 0.002 Mpc⁻¹ (Eq. 44; with BICEP2/Keck 2015 and BAO).

**What the theory sees.** The pivot wavenumber. It returns `n_s` or `r`, whichever is asked. Two further
unscored questions ask for both at other pivots.

**Scoring.** Two cases, one number each. n_s with its published error. The limit on r as a null test:
target 0, σ = 0.058/1.96 = 0.0296, the zero-centred Gaussian whose positive half has 95% of its weight below
the limit. A theory without tensor modes answers 0 and pays nothing; a theory with r = 0.06 is 2σ out.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 100.0% | 0.0 / 2 | +0.0 | 0.0 |
| milne | ABSTAIN | | | | |
| asymmetric-tensor | ABSTAIN | | | | |
| eds | FAIL | 69.9% | 69.8 / 2 | +69.8 | 8.1 |
| tired-light | ABSTAIN | | | | |
| newton | ABSTAIN | | | | |

(2026-12-15.) status-quo returns its declared fitted parameter 0.965 and the base model's assumption r = 0:
a restatement, shown as `fitted`, costing it the digits of n_s. eds answers with the scale-invariant spectrum
that went with Einstein–de Sitter cosmology (n_s = 1): 8.4 standard errors away. The other theories have
no statement and abstain.

**Known weaknesses.**

- **n_s is a model parameter, not an observation.** It comes out of a fit of base ΛCDM to the CMB spectra and
  inherits that model's transfer functions, recombination and particle content. It moves by up to 1.4 of its
  quoted errors when the model is extended (to 0.9589 ± 0.0084 with a free number of relativistic species).
  A theory whose perturbations evolve differently cannot treat 0.9649 as a measurement of its own
  primordial tilt. The honest reading of a PASS here is "compatible with the ΛCDM reduction of the CMB".
- The Gaussian form of the r limit is ours. The posterior behind the 95% limit is not on this machine.
- Two numbers on 2 degrees of freedom dilute each other: a miss of 3.4σ in n_s alone still passes.
- With two numbers, the noise fixture has a chance of about 0.4% per run of not failing (both random draws
  landing near the data). The selftest is therefore very slightly flaky by construction.
- No jitter probe (the answers do not depend on a continuous input in most theories); two off-grid
  questions stand in for it.
- Typed numbers, read once; they await a second reader.

**Selftest (2026-12-15).** noise: FAIL, closeness −14%, χ²/dof ≈ 1.2 × 10⁴. oracle: PASS at 100%, flagged
`lookup-like` (silent on the off-grid questions). Mutation: FAIL, χ²/dof 25.
