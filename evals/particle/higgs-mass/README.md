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

**Results (2026-12-15, the cells of the session-3 run).** The verdict and the closeness use the measurement's
error alone. The last column is the verdict when the theory's own stated uncertainty is added, for the rows
that state one; it is shown next to the strict verdict and does not replace it.

| theory | answer | verdict | closeness | with its own stated uncertainty |
|---|---|---|---|---|
| status-quo, standard-model | abstain: a free parameter of the Standard Model | ABSTAIN | | |
| asymmetric-tensor | v/2 = (√2 G_F)^(−1/2)/2 = 123.11 GeV | FAIL (18.3σ) | 61% | none stated |
| asymptotic-safety | 128.08 GeV: λ(M_Planck) = 0 from the gravitational fixed point, two-loop running down (flagged approximate) | FAIL (24.8σ) | 57% | PASS (0.45σ; about 6 GeV of truncation) |
| multiple-point-principle | 127.85 GeV: λ = 0 and β_λ = 0 at the Planck scale; the running routine is borrowed from asymptotic-safety | FAIL (22.8σ) | 58% | PASS (0.37σ) |
| susy-mssm | 131.75 GeV: leading one-loop top and stop correction at a postulated benchmark, midpoint of a range | FAIL (55.6σ) | 47% | PASS (0.55σ; about 12 GeV half-range) |
| noncommutative-geometry-sm | 169.49 GeV: λ(Λ) = (4/3) g₃(Λ)² from the spectral action, one-loop running (hep-th/0610241) | FAIL (330σ) | 23% | FAIL (41σ) |
| susy-mssm-tree | 89.38 GeV: the tree-level upper bound of the minimal supersymmetric model, saturated | FAIL (367σ) | 21% | none stated |
| sm-lowest-order, newton and every other row | ABSTAIN or out of scope | | | |

Three rows land 2.6 to 6.6 GeV high and pass only inside an uncertainty of their own of about 6 to 12 GeV; the
closeness column, which ignores the stated uncertainty, is the fairer measure of what each one pins down. Two of the published predictions (the spectral action's 170 GeV
and the tree-level supersymmetric bound) were made before 2012 and are excluded.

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
