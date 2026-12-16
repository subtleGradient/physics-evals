# particle/tau-polarisation

**Question.** Electrons and positrons annihilate at 91.2 GeV into a pair of tau leptons. What is the mean
helicity of the negative tau, averaged over each given range of the angle between it and the incoming
electron?

**Why this eval.** A photon treats left- and right-handed leptons alike; the Z does not. The taus made
at the Z resonance come out 15% polarised, more so in the forward hemisphere, and the size of the effect
is fixed by one number, the weak mixing angle: P ≈ −2x/(1 + x²) with x = 1 − 4 sin²θ. Because sin²θ is
close to 1/4, the polarisation is eight times more sensitive to it than the angle is known, so the
measurement tests the radiative corrections that move the angle by 4%. A theory without parity violation
says zero. A theory with it has to produce the angle.

**Data.** Four LEP experiments, read from the HEPData records under
`~/Uploads/05_hepdata-muons-leptons/` by `build.py` (nothing typed; sha256 in `eval.yaml`):

- **L3 1998** (ins467929, table 1): the measured polarisation in nine bins of cos θ, with statistical
  errors and three named systematic sources per bin.
- **ALEPH 2001** (ins555653), **DELPHI 2000** (ins511443, table 2), **OPAL 2001** (ins554583): each
  experiment's fitted 𝒜_τ and 𝒜_e with statistical and systematic errors. They are turned into the mean
  polarisation of the backward and of the forward hemisphere with the angular form that defines them,
  P_F,B = −(𝒜_τ ± ¾𝒜_e)/(1 ± ¾𝒜_τ𝒜_e). The three experiments answer the same question, so they are one
  case with six targets (a question is asked once).

DELPHI's own binned table is not used: its 𝒜_τ and 𝒜_e come from the same events.

**Error model (in `eval.yaml` and `build.py` before any theory was run).** L3: statistical errors
independent between bins; each named systematic source fully correlated between the nine bins.
ALEPH, DELPHI, OPAL: statistical and systematic errors of 𝒜_τ and of 𝒜_e in quadrature, 𝒜_τ and 𝒜_e
uncorrelated, and the 2×2 covariance of the hemispheres from the Jacobian (the two hemispheres come out
11 to 16% correlated). Ignored, and listed under `theory_laden`: the few-per-cent correlation between
𝒜_τ and 𝒜_e within an experiment, the systematics common to the four experiments, and the fact that the
fitted 𝒜's were corrected to the pole by the experiments while the question is asked at 91.2 GeV.

The first run had the three experiments as three cases with identical inputs; the self-test then cannot
build a perfect table of answers, so they were merged into one case. The covariance is block-diagonal and
the χ² of every theory is the same number either way (status-quo: 27.37).

**Results (2026-12-15, the day the eval was added).** 15 numbers.

| | backward hemisphere | forward hemisphere | χ² |
|---|---|---|---|
| ALEPH 2001 | −0.0328 ± 0.0080 | −0.2537 ± 0.0075 | |
| DELPHI 2000 | −0.0327 ± 0.0132 | −0.2362 ± 0.0124 | |
| OPAL 2001 | −0.0371 ± 0.0130 | −0.2507 ± 0.0122 | |
| status-quo | −0.0408 ± 0.0017 | −0.2745 ± 0.0105 | 8.0 + 9.5 + 3.8 (2 numbers each) |
| qed-parity-conserving | 0 | 0 | 1934 |

| theory | χ² (15) | against the data's errors | with its own stated uncertainty | closeness |
|---|---|---|---|---|
| status-quo | 27.4 (L3: 6.0 for 9 bins; the other three: 21.4 for 6) | 2.2σ PASS | 1.0σ PASS | 92.0% |
| qed-parity-conserving | 2238 | 46σ FAIL, `insensitive` | | 44.8% |

On ALEPH, DELPHI and OPAL alone (21.4 for 6 numbers) the status quo does not pass: 3.2σ; its sin²θ_eff is
0.2298 against 0.2315; the pooled pass owes to L3's nine coarse bins.

`status-quo` computes photon and Z exchange at tree level with an effective mixing angle that it derives,
not reads: the on-shell angle from the W mass it predicts (α, G_F, M_Z, m_t), plus the leading top-quark
term, sin²θ_eff = 0.2298 ± 0.0008. The experiments' own angle from these data is 0.2313 to 0.2328. So the
status quo's polarisation is 8% too large in magnitude in the forward hemisphere, 2 to 3 standard
deviations for each of the three precise experiments, and inside the 4% it states for the corrections it
leaves out. The complete one-loop calculation (not implemented here) gives 0.2315.

**What is honest to claim.** Parity violation at the Z with the size and the angular shape of the
electroweak theory, to 8%, from four inputs none of which is a mixing angle. Not a test of the Standard
Model at the precision of the data (0.3% on the angle): this repository's calculation stops two orders
short of that.

**Who is favoured by this eval existing.** The electroweak theory; no other row has anything to compute.
The status quo's angle (0.2298) and the LEP values of 𝒜 were known when the eval and its error model were
written, so the eval names `status-quo` and `standard-model` under `selected_for`. What was fixed before
looking at any answer is the order of the calculation: the on-shell route through the W mass that
`modules/particle.py` already had, not the route (tree level with α at the Z mass, 0.2311) that happens
to land nearer the data.

**Known weaknesses.**

- For three experiments the targets are a reduction (hemispheres from fitted parameters), not measured
  bins. The reduction uses only the angular form that defines the parameters.
- The helicity is inferred from tau decays assuming V−A (see `theory_laden`).
- `status-quo` leaves out initial-state radiation; at the pole its effect on the polarisation is small
  compared with the errors, off the pole (the two off-grid questions) it is not.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught (lookup-like; carries 382 bits to
match 64). Mutation detected. Provenance verified (4 files under the uploads root).
