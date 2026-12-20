# quantum/contextuality-ions-2009

**What is asked.** Two trapped ⁴⁰Ca⁺ ions in the singlet state; nine two-valued observables in the Mermin-Peres
square (rows and columns of three compatible observables). Given the measured average products of the three rows
and the first two columns, what is the average product of the third column?

**Data.** Kirchmair et al. 2009 (arXiv:0904.1655, Fig. 2), typed in
[data/contextuality-innsbruck-2009](../../../data/contextuality-innsbruck-2009/PROVENANCE.md): R1..R3 = 0.92, 0.93,
0.90; C1, C2 = 0.90, 0.89; **C3 = −0.91 ± 0.01** (1,100 preparations each). The Kochen-Specker sum is 5.46(4),
against at most 4 for any non-contextual model.

**Why it is here (invalidation).** It is the state-independent companion of the Bell and GHZ evals. Those exclude
*local* instructions; this one excludes *non-contextual* ones, in which a measurement's result is fixed in advance
whatever compatible measurements accompany it. Locality is no escape here: both ions sit in one trap. Any row whose
postulates give values to all nine observables at once, independent of context, must answer
⟨C3⟩ ≥ ⟨R1⟩+⟨R2⟩+⟨R3⟩+⟨C1⟩+⟨C2⟩ − 4 = 0.54, which fails by 145σ.

| row | answer | verdict (2026-12-20, no probes) |
|---|---|---|
| quantum-theory, standard-model (operator product −I, times the contrast 0.908 estimated from the given five) | −0.908 | PASS, 0.2σ |
| pilot-wave, csl, csl-adler, diosi-penrose (borrowed; pilot-wave is contextual, the collapse noise does not act on spin states of equal mass density) | −0.908 | PASS, 0.2σ |
| local-hidden-variables | — | not answered: its postulates are locality and pre-set results for each particle, not values for the joint observables z1z2, x1z2, y1y2 measured through gates; a non-contextual extension would give ≥ 0.54 |

Every other row that claims the quantum pack has not answered; each cell is an owned gap.

**Weaknesses.**
- The joint observables are read out through entangling gates whose action is described by quantum theory; a
  hidden-variable model need not agree that "z1z2" measured this way equals z1 times z2. That is the assumption
  under test, not a loophole in the scoring, but it is theory-laden.
- Imperfect gates make the sets not exactly compatible; the paper's second inequality (2.23(5) > 2) addresses this
  for another state and is not scored.
- The correlations are printed to two decimals.
