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
| `uds` | 2.0–3.0 and 3.15–3.60 | 29 | KEDR 2018, BES 2000 and 2002, Mark I 1977 | above the light resonances, below open charm; the J/ψ cut out |
| `udsc` | 5.0–9.3 | 40 | Crystal Ball 1990, MD-1 1993, LENA 1982, BES 2000 | above the ψ family, below the Υ(1S) |
| `udscb-petra-pep` | 12–47 | 76 | eleven publications from PETRA and PEP | above the Υ family |
| `udscb-tristan` | 50–64 | 39 | six publications from TRISTAN | where Z exchange adds 10–50% |

**What was excluded, and why.**

| region | reason |
|---|---|
| below 2.0 GeV (876 points) | sum of exclusive channels, dominated by the ρ, ω, φ and their excitations: a spectroscopy question, to be asked separately |
| 3.0–3.15 GeV | the J/ψ and its radiative tail |
| 3.60–5.0 GeV | ψ(2S), ψ(3770), the open-charm threshold and the broad ψ(4040), ψ(4160), ψ(4415) |
| 9.3–12 GeV | the Υ family and the open-bottom threshold |
| 88–95 GeV (74 points) | the Z peak: a resonance line shape, a different observable |
| 130–189 GeV (19 points) | LEP2 points are cross sections with experiment-specific cuts on the energy left after initial-state radiation (ALEPH and L3 differ by 14% at 183 GeV for that reason); not one observable |

The window edges are round numbers chosen before any theory was run, at least
50 MeV (charmonium) or 150 MeV (bottomonium) from the nearest narrow state.

**Scoring.** χ² with one covariance block per window: statistical errors
uncorrelated; each publication's normalization error fully correlated among its
points; its "point-to-point" systematic error correlated within the publication
when no separate normalization error is quoted, uncorrelated otherwise (the
file's header says varying normalization errors were put in that column). Code:
[`../_shared.py`](../_shared.py), `r_block`. The verdict is the default p-value
rule, because the errors are the published ones.

*Sensitivity to that choice.* With every point-to-point error uncorrelated
instead, the reference calculation (status-quo, α_s(M_Z) = 0.118) changes from
χ² = 172 to 130 for 184 points, and the one-colour quark model from 8.8 × 10³ to
1.8 × 10⁴. No verdict changes. The window that moves most is `uds`, where 15
KEDR points share one systematic error.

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

**Selftest (2026-12-15).** noise: FAIL, closeness 0%, χ²/dof ≈ 2 × 10³. oracle:
PASS at 100% and flagged `lookup-like`. Mutation detected (χ²/dof 19).
