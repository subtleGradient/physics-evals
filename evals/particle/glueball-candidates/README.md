# particle/glueball-candidates

**Shown, not counted.** No meson has been identified as a glueball. This eval compares predicted
masses with the candidates that the PDG 2026 reviews name; its error is the spread of the
candidates. It is on the board because the owner asked what predictions for glueballs look like
against the measured states, and the honest answer has error bars of 100 to 500 MeV.

**Question.** Is there an isoscalar meson with J^PC = 0⁺⁺, 2⁺⁺, 0⁻⁺ beyond the quark–antiquark
nonets, made of the binding field itself, and what is the mass of the lightest one?

**Data.** Breit–Wigner masses from seven PDG 2026 listings, typed with file, page and line
([`data/pdg-2026-typed/glueball_candidates.yaml`](../../../data/pdg-2026-typed/glueball_candidates.yaml)).

| J^PC | candidates named in the reviews (listing on this machine) | target used |
|---|---|---|
| 0⁺⁺ | f0(1500) 1522 ± 25, f0(1710) 1723 +7 −6 | 1622 ± 101 MeV |
| 2⁺⁺ | fJ(2220) 2231.1 ± 3.5, f2(2300) 2297 ± 28, f2(2340) 2346 +21 −10 | 2289 ± 58 MeV |
| 0⁻⁺ | η(1405) 1408.0 +1.8 −1.2, η(2370) 2377 ± 9 | 1892 ± 485 MeV |

**Error model, stated before any theory was run.** Target = midpoint of the lightest and heaviest
candidate; σ = half their separation (combined with the error of the midpoint). The verdict is a
χ² band because the error model is ours.

**What the reviews print as predictions** (theory values, typed in the same file for the reader):
quenched lattice QCD 1750(50)(80) MeV for 0⁺⁺ (quark-model review, p. 11); "the most recent
prediction" 1653 ± 26, 2376 ± 32, 2561 ± 40 MeV for 0⁺⁺, 2⁺⁺, 0⁻⁺ (p. 12).

**Known weaknesses.**
- The candidates were proposed with the lattice predictions in view; the comparison is not blind.
- The tensor case leaves out the f2(1950), f2(2010) and f2(2150), which the review also names and
  whose listings are not among the owner's files; with the f2(1950) the tensor target would be
  about 2150 ± 200 MeV.
- The pseudoscalar target excludes almost nothing.
- Mixing with quark–antiquark states is ignored on both sides.
- A naive quark model (mesons are a quark and an antiquark, nothing else) answers "no such
  state". That is a definite statement, and with three isoscalar scalars where two fit, arguably a
  miss; but it is not a mass, so on this eval such a theory is out of scope.

**Results (2026-12-15, first runs; the eval was committed before any row answered; not counted).**

| row | 0⁺⁺ | 2⁺⁺ | 0⁻⁺ | verdict | closeness |
|---|---|---|---|---|---|
| target (midpoint ± spread of candidates) | 1622 ± 101 | 2289 ± 58 | 1892 ± 485 | | |
| `status-quo` (lookup of the lattice masses printed in the review) | 1653 ± 26 | 2376 ± 32 | 2561 ± 40 | PASS, χ²/dof 1.2; flagged `lookup-like` | 92.6% |
| `mit-bag-model` (computed from two bag constants) | 961 | 961 | 1289 | FAIL (0⁺⁺ and 2⁺⁺ too light by 660 and 1330 MeV) | 20.1% |

The status quo's cell is a lookup and is flagged as one: it does not answer the off-grid questions
(1⁺⁻, 2⁻⁺), for which the review prints no mass with an error. The harness scores masses in the
logarithm (the prior is logarithmic).
