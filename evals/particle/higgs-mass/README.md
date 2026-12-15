# particle/higgs-mass

**Question.** What is the mass of the spin-zero boson discovered in 2012? The
theory is told only the name. It may not consume `m_H`.

**Why this eval.** It is cheap, and it is one of the few numbers in particle
physics for which the Standard Model has *no* prediction while a rival on the
board has one: the collaborator's Cheat Sheet fixes the quartic coupling at
λ = 1/8, which puts the scalar at half the electroweak scale. The scoreboard
should show both facts: the status quo's honest gap and the rival's attempt.

**Data.** PDG 2025: 125.20 ± 0.11 GeV (error inflated by the PDG's scale factor
1.36). One case, one number.

**Results (2026-12-15).**

| theory | answer | verdict | closeness |
|---|---|---|---|
| status-quo | abstains: a free parameter of the Standard Model | ABSTAIN | |
| asymmetric-tensor | v/2 = (√2 G_F)^(−1/2)/2 = 123.11 GeV | FAIL (18.2σ) | 61% |
| sm-lowest-order, newton | ABSTAIN | | |

123.11 GeV is 1.7% low. Nothing was adjusted to get it, and the closeness
column gives it credit for that (61% of the bits of the measurement); the
verdict is that a 0.09% measurement excludes it. One caveat travels with the
entry: the Cheat Sheet prints λ_EW = 1/8 and μ_EW = v/(2√2) = 87.05 GeV and
does not print a Higgs mass; the mass √2 μ_EW is the textbook consequence,
supplied by the implementation.

**Known weaknesses.**

- One datum, no probe; a hard-coded answer is caught only by the literal count.
- With a single real contender the eval ranks nothing yet. It is here because it
  costs one CSV row and because an abstention by the Standard Model is
  information the scoreboard should carry.
- A near miss by a formula with small integers (1/4 cos⁴45°) invites the
  question of how many such formulae were available. That question is not
  answered by this eval; the look-elsewhere tool of the lead's audit
  (`empirical/constants/numerology_null.py` in the audited copy of the
  collaborator's repository) addresses it.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught by the
literal count. Mutation detected.
