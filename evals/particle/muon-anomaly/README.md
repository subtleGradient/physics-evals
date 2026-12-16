# particle/muon-anomaly

**Question.** By how much does the muon's magnetic moment exceed eħ/2m_μ, a = (g − 2)/2?

**Why this eval.** It is the one precision measurement where the Standard Model's own answer has
been in dispute: the answer depends on which of two evaluations of one hadronic input is used, and
the two evaluations disagree. The eval shows that dispute as two rows that differ in that input only.

**Data.** The world average of the two storage-ring experiments, Brookhaven E821 and Fermilab E989
(final result, 2025): a = 11 659 207.15(1.45) × 10⁻¹⁰, typed from the PDG 2026 listing, PDF p. 3
([`data/pdg-2026-typed/muon_listing.yaml`](../../../data/pdg-2026-typed/muon_listing.yaml)).

**Error model, stated before any theory was run.** The published experimental error, nothing added.
A theory states its own uncertainty and the harness reports the verdict with and without it.

**What is theory-laden.** The anomaly is obtained from a ratio of two frequencies with the
muon-to-proton magnetic moment ratio from muonium (bound-state QED); see `eval.yaml`.

**Who answers, and what is borrowed.** No row on the board computes the hadronic vacuum
polarization. Every Standard Model answer here is: QED series (coefficients quoted from the 2026
review, Eq. 56.9) + weak loops (one loop computed, two loops quoted) + a hadronic number quoted
from others' work.

| row | hadronic input | source on this machine |
|---|---|---|
| `status-quo` and `sm-hvp-lattice-2025` | lattice QCD average of the 2025 White Paper, 7045(61) × 10⁻¹¹ with higher orders, plus light-by-light 115.5(9.9) | PDG 2026 review, Table 56.3, p. 5 |
| `sm-hvp-dispersive-2020` | the 2020 White Paper total, 11 659 181.0(4.3) × 10⁻¹⁰ (vacuum polarization from e⁺e⁻ → hadrons data); carried as one number, not recomputed | PDG 2026 muon listing, footnote 5, p. 4 |

The status quo carries the lattice input because the 2026 review gives no data-driven value at all
("Estimates not provided at this point", Table 56.3): the e⁺e⁻ data sets disagree among themselves.
That choice was made knowing it agrees with the measurement; the row created to show it,
`sm-hvp-lattice-2025`, is named under `selected_for` (the status quo is the reference row and is never listed).

**Known weaknesses.** One number. No probe is possible. The comparison is limited by the
theory's quoted hadronic uncertainty (4 times the experimental error), and that uncertainty is
not computed by anything in this repository. The eval does not test lattice QCD; it tests whether a
row that quotes lattice QCD adds QED and the weak loops correctly.

**Not used.** The HEPData records of the earlier Brookhaven results (1999–2001) in
`05_hepdata-muons-leptons` are superseded by the average used here.

**Results (2026-12-15, first runs; the eval was committed before any row answered).**
Measured: 11 659 207.15(1.45) × 10⁻¹⁰.

| row | a × 10¹⁰ | residual × 10¹⁰ | strict (experimental error only) | within the row's own ± | closeness |
|---|---|---|---|---|---|
| `status-quo` = `sm-hvp-lattice-2025` (lattice hadronic input) | 11 659 203.42 ± 6.2 | −3.7 | PASS, 2.6σ | PASS, 0.6σ | 94.4% |
| `sm-hvp-dispersive-2020` (2020 White Paper total) | 11 659 181.0 ± 4.3 | −26.2 | FAIL, 18σ | FAIL, 5.8σ | 82.8% |
| `sm-lowest-order` (α/2π alone) | 11 614 097 | −45 110 | FAIL | – | 38.5% |

The status quo's cell is flagged `approximate` (its manifest says the hadronic input is a choice
between two published values, made knowing the outcome) and `sm-hvp-lattice-2025` is flagged
`selected` and `borrows`. Neither is an unqualified pass.

**What is honest to say.** With the lattice input the Standard Model value agrees with the
measurement at 0.6σ of the lattice error; with the dispersive input of 2020 it does not, at 5.8σ.
The board does not decide between the inputs: nothing here computes either. The strict 2.6σ of the
lattice rows is the same 38 × 10⁻¹¹ difference divided by the experimental error alone.
