# particle/w-mass

**Question.** What is the mass of the W boson? The theory is told only the name
of the particle. It may consume any measured constant except `m_W`
(`forbidden_constants`); a theory whose manifest lists `m_W` is refused as
circular.

**Why this eval.** In a theory with one electroweak symmetry-breaking scale the
W mass is not free once the electromagnetic coupling, the muon lifetime and the
Z mass are known, and the relation is sensitive, through loops, to particles
that are not in the room: it told us the top quark was heavy before it was
found. It is one number, measured to 1.7 parts in 10⁴, that rewards a theory for
having radiative corrections at all.

**Data.** PDG 2025: 80.3692 ± 0.0133 GeV
([`data/pdg-2025/summary_values.csv`](../../../data/pdg-2025/summary_values.csv),
extracted from the PDG database by script). One case, one number.

**The CDF problem, stated.** The PDG value excludes the CDF II measurement of
2022, 80.4335 ± 0.0094 GeV, the most precise single one, because it is
incompatible with the rest (3.9σ from the average). The eval follows the PDG.
Both comparisons, for the record:

| theory | M_W (GeV) | against PDG 2025 | against CDF II alone |
|---|---|---|---|
| sm-lowest-order: tree level, α(0) | 80.939 | +42.9σ | +53.8σ |
| status-quo: + running α and top loop | 80.406 ± 0.042 (own estimate) | +2.7σ | −3.0σ |
| full Standard Model, as quoted by the PDG (Δr = 0.03685; not implemented here) | ≈ 80.36 | | |

**Scoring.** One Gaussian datum; default p-value rule (PASS above p = 0.0027).

**Results (2026-12-15).**

| theory | verdict | closeness | within its own ± | what it is |
|---|---|---|---|---|
| status-quo | PASS (2.7σ) | 89.1% | PASS, vagueness 13% | M_W²(1 − M_W²/M_Z²) = πα/(√2 G_F (1 − Δr)), Δr = Δα̂(M_Z) − ρ_t cot²θ_W |
| sm-lowest-order | FAIL (42.7σ) | 59.3% | | the same with Δr = 0 |
| asymmetric-tensor, newton | ABSTAIN | | | the manuscripts take ħ/(m_W c) as an input radius |

The status-quo entry passes narrowly and says so: its own error estimate
(42 MeV, the size of the bosonic loops it leaves out) is three times the
experimental one. The 36 MeV by which it misses is the part of the one-loop
correction that is not in the two leading terms.

**Known weaknesses.**

- One datum. The probability that a random guess from the prior passes is about
  10⁻⁴, so noise is red, but there is no internal consistency check.
- No numeric input, hence no jitter probe: a theory that hard-codes 80.37 is
  caught only by the literal count (3.3 bits per digit against the 13 bits the
  datum is worth).
- The choice between the PDG average and CDF is a judgement the eval inherits.
- "W mass" is convention-dependent at the 28 MeV level (running-width against
  pole); the eval uses the experiments' convention and says so.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught by the
literal count (no probe declared). Mutation detected.
