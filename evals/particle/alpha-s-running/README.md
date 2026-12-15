# particle/alpha-s-running

**Question.** How strong is the quark–gluon coupling when it is probed at energy
scale Q? The theory is given the scales and returns α_s at each.

**Why this eval.** The strong coupling falls by a factor of five between the
charm mass and 2 TeV, slowly (roughly as 1/ln Q). Any theory that names a
"strong coupling" has to say how it depends on energy, and the collaborator's
Cheat Sheet does: α_s = mₑc²/E. This eval tests that sentence directly.

**Data.** Twenty extractions, 1.37 GeV to 2094 GeV, in six independent cases:

| case | Q (GeV) | points | split | source |
|---|---|---|---|---|
| `charm-semileptonic` | 1.37 | 1 | holdout | PDG QCD review 2025, p. 33 (typed) |
| `tau-lifetime` | 1.777 | 1 | holdout | PDG 2024 Eq. (10.45), p. 192 (typed) |
| `z-pole-fit` | 91.19 | 1 | dev | PDG 2024, Sec. 10.6, p. 200 (typed) |
| `aleph-event-shapes-1990` | 91.25 | 1 | dev | HEPData ins301661 |
| `atlas-teec-8tev` | 412–810 | 6 | dev | HEPData ins1609253, Table 14 |
| `atlas-teec-13tev` | 651–2094 | 10 | holdout | HEPData ins2625697, MMHT table |

Typed numbers are in [`data/pdg-rpp-typed/alpha_s_points.yaml`](../../../data/pdg-rpp-typed/alpha_s_points.yaml)
with file, page and equation; HEPData tables are vendored unmodified
([provenance](../../../data/hepdata-alphas/PROVENANCE.md)).

**The holdout is by range, not by hash.** A theory with a free normalization
(QCD has one) may fix it in the middle of the range. It is then judged on the
two ends: a factor of 50 down in scale, and a factor of 2.6 up.

**Scoring.** χ² in log₁₀ α_s with the published errors. Within one ATLAS analysis
the scale-variation and PDF errors are common to all points (they are the same
calculation and the same parton distributions), so the *slope* across an
analysis is tested more sharply than its level. Asymmetric errors enter as the
mean of the two sides.

**Results (2026-12-15).**

| theory | verdict | closeness | χ² (dev, 8 points) | χ² (holdout, 12 points) | response d ln α_s / d ln Q |
|---|---|---|---|---|---|
| status-quo (two-loop running, α_s(M_Z) = 0.1206 fitted on dev) | PASS | 99.5% | 2.2 | 7.0 | about −0.6 at the charm scale, −0.10 at 2 TeV (probe median −0.33) |
| sm-lowest-order (one-loop running, 0.1204 fitted on dev) | PASS | 99.0% | 2.4 | 8.1 | −0.43 at the charm scale, −0.10 at 2 TeV |
| asymmetric-tensor (α_s = mₑc²/Q, no free number) | FAIL | −21% | 3.7 × 10⁵ | 8.5 × 10⁵ | −1 exactly |
| newton, quark-model-no-colour | ABSTAIN | | | | |

The Cheat Sheet's formula gives 3.7 × 10⁻⁴ at the charm scale (measured 0.45)
and 2.4 × 10⁻⁷ at 2.1 TeV (measured 0.079): low by three to five orders of
magnitude, and falling as 1/Q where the data fall as about Q⁻⁰·¹⁴ across the
ATLAS 13 TeV range (0.0929 at 651 GeV to 0.0793 at 2094 GeV). The eval's prior (log-uniform from 10⁻⁷ to 10) was widened to contain these values; the closeness is negative because a miss of three to five decades is worse than the average random draw from that prior.

**Known weaknesses.**

- This is a test of a *parameter of QCD*, not of a raw measurement (first entry
  of `theory_laden`). It is fair to a theory that claims to supply that
  parameter, as the Cheat Sheet does; it cannot test a theory that describes
  jets or the τ lifetime in some other language. The underlying ATLAS
  distributions are in the same HEPData archives and would make that eval.
- One- and two-loop running are not separated by these data (χ² 10.5 against
  9.1): the errors of the extractions are dominated by the QCD scale
  uncertainty itself.
- χ²/dof is 0.46 for the reference theory. The errors are conservative because
  the dominant one is theoretical, and treating it as a Gaussian 1σ is a
  convention.
- The two ATLAS analyses are treated as independent. They are not (same
  detector, same observable), but one is dev and the other holdout, so no
  covariance block spans them.
- CMS multijet azimuthal correlations (HEPData ins2780732, on disk) are not
  used: the archive holds the measured ratio but not the α_s(Q) table of the
  paper, and the paper is not on this machine.
- Four single-point cases carry most of the lever arm. The τ value in particular
  has a long-standing method dependence (fixed-order against contour-improved)
  larger than its quoted error.

**Selftest (2026-12-15).** noise: FAIL, closeness −4%, χ²/dof ≈ 10⁵. oracle:
PASS at 100% and flagged `lookup-like`. Mutation detected (χ²/dof 32).
