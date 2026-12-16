# particle/top-mass

**Question.** What is the mass of the top quark? The theory is told only the name. It may not
consume `m_t`.

**Why this eval.** Like `particle/higgs-mass` it is cheap, and it is a number for which the Standard
Model has no first-principles prediction while some rivals do: conditions on the Higgs potential at
the Planck scale (the multiple-point principle of Froggatt and Nielsen; the asymptotic-safety
scenario) fix the top Yukawa coupling, and with it the mass.

**Data.** PDG 2025, average of the direct measurements: 172.56 +- 0.31 GeV, read from
`data/pdg-2025/mass_width_2025.txt` (nothing typed). One case, one number.

**Error model (fixed before any theory was run).** The PDG error as published, Gaussian, verdict by
p-value (pass above 0.0027). The uncertainty in reading the measured parameter as a pole mass,
about half a GeV, is stated in `theory_laden` and is **not** added; a theory that predicts a pole
mass should carry it in its own uncertainty. This makes the strict verdict harsher than a
particle physicist would be.

**Who is favoured by this eval existing.** Theories with a Planck-scale condition on the Higgs
potential (`multiple-point-principle`). The eval was added on 2026-12-15 by the same hand that wrote
that row, knowing the measured value; the row's calculation already existed (it is the Higgs-mass
calculation of `asymptotic-safety` turned round), and its answer was not known before this eval was
written, but its order of magnitude was. Discount accordingly.

**What the status quo scores.** Nothing: the top mass is an input of the Standard Model.
`status-quo` consumes `m_t`, so the harness marks its cell circular. The electroweak fit's indirect
determination (a consistency test, with an error of about 2 GeV) is not implemented; `status-quo`'s
modules could do it only with the measured W mass as the input, which they do not consume.

**Known weaknesses.**

- One number, and a number whose definition is uncertain at the level of its quoted error.
- No inputs to vary, so there is no jitter probe; a lookup of the answer is caught by the answer
  scan (`./pe scan`) and by the knob bits.
- A theory that consumes `m_t` for another cell cannot answer here; a variant row that does not
  consume it is needed (that is why `asymptotic-safety`, which takes the top mass as its input for
  the Higgs mass, does not answer, and `multiple-point-principle` does).
