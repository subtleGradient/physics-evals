# particle/leptonic-decay-rates

**Question.** A charged lepton of mass m decays to a lighter charged lepton of
mass m′ and two neutrinos. How fast? Inputs are the two masses; the output is
the partial rate in s⁻¹.

**Why this eval, and why in this form.** The lead's brief was "the muon lifetime
from G_F". Taken literally that is circular: the Fermi constant in CODATA and
in the PDG is *defined* as the number that makes the radiatively corrected
Fermi formula reproduce the muon lifetime. So the eval asks the rate as a
function of the masses, for three decays:

| case | decay | rate (s⁻¹) | relative error | role |
|---|---|---|---|---|
| `muon` | μ → e ν ν̄ | 4.5517004 × 10⁵ | 1.0 × 10⁻⁶ | defines G_F; a closure check for any theory that consumes G_F |
| `tau` | τ → e ν ν̄ | 6.138 × 10¹¹ | 2.8 × 10⁻³ | prediction: lepton universality over a factor 17 in mass, a factor 1.3 × 10⁶ in rate |
| `tau` | τ → μ ν ν̄ | 5.992 × 10¹¹ | 2.8 × 10⁻³ | the same, with a phase-space suppression of 2.7% from the muon mass |

The jitter probe on the parent mass measures the exponent d ln Γ / d ln m, which
is 5 for any theory with a Fermi-type coupling; an off-grid question asks for a
lepton with the proton's mass.

**Data.** PDG 2025 mean lives, masses and the two leptonic branching fractions of
the tau, extracted from the PDG database by script
([`data/pdg-2025/`](../../../data/pdg-2025/PROVENANCE.md)). Rate = B/τ. The two
tau rates share the lifetime and mass errors (2 × 2 covariance).

**Results (2026-12-15).**

| theory | muon | τ → e | τ → μ | verdict | closeness | mass exponent |
|---|---|---|---|---|---|---|
| status-quo: Fermi + two-loop QED + W propagator | +0.85 ppm (0.8σ) | −0.19% | −0.54% | PASS, χ² = 4.2 for 3 | 98.0% | 5.02 |
| sm-lowest-order: Fermi, no QED correction | +0.42% (4184σ) | +0.21% | −0.17% | FAIL | 73.5% | 5.02 |
| asymmetric-tensor, newton | | | | ABSTAIN | | |

Two things to read off. The uncorrected formula fails on the muon only because
G_F was extracted *with* the correction: that is the closure check doing its
job. And on the tau, which is the real test, the uncorrected formula is
*closer* to the data (χ² = 1.4 for 2) than the corrected one (3.5 for 2): the
measured τ → μ rate is 0.5% above the Standard Model, a known 1.9σ pull. At
0.3% precision the tau data do not resolve the 0.4% radiative correction.

**Known weaknesses.**

- The muon case is circular for every theory that uses G_F (`theory_laden`).
  It carries most of the eval's bits, so the closeness column flatters any such
  theory; the tau rows and the verdict per case are the honest part.
- The correlation between the two tau branching fractions (from the PDG
  constrained fit) is not in the database and is set to zero.
- Three numbers. The hadronic decays of the tau, and the pion and kaon leptonic
  decays, would extend it to a real test of universality.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100% and flagged
`lookup-like`. Mutation detected (χ²/dof 18).
