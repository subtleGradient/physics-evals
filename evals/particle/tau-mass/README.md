# particle/tau-mass

**Question.** Given the masses of the electron and the muon, what is the mass of the tau? The theory
is told the particle's name and the two lighter masses. It may not consume `m_tau`.

**Why this eval.** The Standard Model has nineteen or so free parameters and most of them are fermion
masses. A theory that relates them has, until now, had no cell on this board. The best-known such
relation is Koide's for the charged leptons (1981-83); this eval is its test, and the test of any
other theory of flavour that gives the tau mass from the other two.

**Data.** PDG 2025: 1776.93 +- 0.09 MeV (one case, one number), with the electron and muon masses of
the same table as inputs. Nothing is typed: all three come from `data/pdg-2025/summary_values.csv`.

**Error model (fixed before any theory was run).** The PDG's error, symmetrized (mean of +0.085 and
-0.088 MeV). Gaussian, verdict by p-value (pass above 0.0027). The errors of the two input masses
(2e-6 and 1.5e-10 MeV) are eight orders of magnitude below the tau's and are ignored. No holdout: there
is one number.

**Who is favoured by this eval existing.** The Koide relation. The eval was added on 2026-12-15 by
the same hand that wrote `theories/koide`, knowing the measured value and knowing that the relation
reproduces it to a few parts in 1e5. A reader should discount accordingly: one pass on one number,
on an eval chosen because the theory passes it, is weak evidence. What makes it more than nothing is
the history: when the relation was published the measured tau mass was 1784 +- 3 MeV and the relation
said 1777; the measurement moved (the history is recalled from memory and is not in a source on this
machine).

**What the status quo scores.** Nothing: lepton masses are inputs of the Standard Model. `status-quo`
consumes `m_tau` as a constant, so the harness marks its cell circular.

**Known weaknesses.**

- One number. A theory with one adjustable rational constant and a free choice of functional form
  can hit one number; the scoreboard's knob bits and the theory's declared charge are the guard.
- Pole masses are used because they are what is measured. A relation that holds for pole masses does
  not hold for running masses at a high scale, and a theorist would expect a fundamental relation
  to hold for the latter. The eval takes no side; the theory has to say which it means.
- The jitter probe varies the two input masses by 0.1%; a theory that ignores them is flagged
  insensitive. A lookup of the answer is caught by the answer scan (`./pe scan`).
