# particle/r-ratio-continuum

**Question.** An electron and a positron annihilate at centre-of-mass energy √s.
How often do they make hadrons, in units of the rate at which point-like QED
would make a muon pair? The theory is given the energies and returns R at each.

**Why this eval.** R counts the charged constituents that can be pair-produced:
it is the measurement that told three colours from one, and fractional charges
from integer ones, before any jet was seen. A theory of matter that has no
answer to "what does the electromagnetic current couple to at 5 GeV" is missing
something that was measured to a few per cent forty years ago.

**Data.** The PDG 2022 compilation of R
([provenance](../../../data/pdg-hadronic-2022/PROVENANCE.md)): 1400 points from
0.3 to 189 GeV. This first eval uses 184 of them, in four windows, one case per
window:

| case | √s (GeV) | points | publications | what is open |
|---|---|---|---|---|
| `uds` | 2.0–3.0 and 3.15–3.60 | 29 | KEDR (ANASHIN 18A), BES (BAI 00C, BAI 01), Mark I (RAPIDIS 77) | above the light resonances, below open charm; the J/ψ cut out |
| `udsc` | 5.0–9.3 | 40 | Crystal Ball (EDWARDS 90), MD-1 (BLINOV 93), NICZYPORUK 82, BES (BAI 00C) | above the ψ family, below the Υ(1S) |
| `udscb-petra-pep` | 12–47 | 76 | eleven publications from PETRA and PEP | above the Υ family |
| `udscb-tristan` | 50–64 | 39 | six publications from TRISTAN | where Z exchange adds 10–50% |

**What was excluded, and why.**

| region | reason |
|---|---|
| below 2.0 GeV (878 points) | 876 are a sum of exclusive channels, dominated by the ρ, ω, φ and their excitations: a spectroscopy question, to be asked separately |
| 3.0–3.15 GeV (3 points) | the J/ψ and its radiative tail |
| 3.60–5.0 GeV (221 points) | ψ(2S), ψ(3770), the open-charm threshold and the broad ψ(4040), ψ(4160), ψ(4415) |
| 9.3–12 GeV (21 points) | the Υ family and the open-bottom threshold |
| 88–95 GeV (74 points) | the Z peak: a resonance line shape, a different observable |
| 130–189 GeV (19 points) | LEP2 cross sections are defined with a cut on the energy left after initial-state radiation; the file does not record the cuts, and two experiments at 183 GeV differ by 14% against quoted errors of 3–4%. Not usable as one observable without the papers |

The window edges are round numbers chosen before any theory was run, at least
50 MeV (charmonium) or 150 MeV (bottomonium) from the nearest narrow state.

**Scoring.** χ² with one covariance block per window: statistical errors
uncorrelated; each publication's normalization error fully correlated among its
points; its "point-to-point" systematic error correlated within the publication
when no separate normalization error is quoted, uncorrelated otherwise (the
file's header says varying normalization errors were put in that column). Code:
[`../_shared.py`](../_shared.py), `r_block`. The verdict is the default p-value
rule, because the errors are the published ones.

*Sensitivity to that choice* ([`checks/ptp_sensitivity.py`](checks/ptp_sensitivity.py)),
χ² for 184 points, per window (`uds` / `udsc` / `udscb-petra-pep` / `udscb-tristan`):

| theory | eval's model | every point-to-point error uncorrelated |
|---|---|---|
| status-quo | 183 (51 / 28 / 79 / 25), PASS | 132 (16 / 28 / 63 / 25), PASS |
| sm-lowest-order | 645 (88 / 32 / 138 / 387), FAIL | 814 (210 / 32 / 178 / 393), FAIL |
| quark-model-no-colour | 2.6 × 10⁴, FAIL | 5.5 × 10⁴, FAIL |

No verdict changes. The window that moves most is `uds`, where 15 KEDR points
share one systematic error: read as a common normalization it lets the data test
the *slope* of R at the statistical precision, and the reference calculation's
slope (R falling from 2.22 to 2.17 as α_s runs) is then mildly disfavoured
(χ² = 51 for 29 points); read as uncorrelated it is not (16 for 29).

Because the prior is log-uniform the harness takes residuals in log₁₀ R, with
the covariance transformed accordingly. For a theory within a few per cent of
the data that is the same as a linear χ²; for one that is off by a factor of
three it is not, and the size of a large χ² should not be over-read.

**Probes.** Jitter on √s (a parton-model R is flat between thresholds, so a
"dead" response is legitimate physics here); four off-grid energies that no
experiment ran at, which a table cannot answer.

**Known weaknesses.**

- R is a reduced quantity: QED radiative corrections, Monte Carlo acceptance and
  the computed muon-pair denominator are inside every number (see
  `theory_laden`). A rival theory cannot redo that reduction from this file.
- The exclusions remove every place where R has structure. A theory that gets
  the plateaux right and has no resonances would pass this eval; the resonance
  regions need their own.
- Data older than 1990 dominate three of the four windows, and correlations
  between experiments (shared luminosity generators, shared fragmentation
  models) are not in the covariance.
- The KEDR systematic column is read as absolute on internal evidence; the paper
  was not on this machine.
- Quark-mass effects just above the thresholds are real and the windows start
  close enough (5 GeV, 12 GeV) for them to be a per cent or two.

**Results (2026-12-15).**

| theory | verdict | closeness | χ²/dof | what it says |
|---|---|---|---|---|
| status-quo | PASS | 97.9% | 183/184 | 3 colours, γ and Z exchange, QCD to α_s²; α_s(M_Z) fitted elsewhere |
| sm-lowest-order | FAIL | 79.4% | 645/184 | the same without gluons or the Z: low by 4–10% below 47 GeV (TENSION alone), by up to 30% at TRISTAN |
| quark-model-no-colour | FAIL | 2.1% | 2.6 × 10⁴/184 | low by the factor of three |
| asymmetric-tensor, newton | ABSTAIN | | | no statement |

**Selftest (2026-12-15).** noise: FAIL, closeness 0%, χ²/dof ≈ 2 × 10³. oracle:
PASS at 100% and flagged `lookup-like`. Mutation detected (χ²/dof 19).
