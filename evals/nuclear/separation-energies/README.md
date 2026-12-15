# nuclear/separation-energies

**Question.** How much energy does it take to remove one neutron from a nucleus
(S_n), and one proton (S_p)?

**Why this eval.** Total binding energies are dominated by a volume term that any
formula gets right; 3 MeV on 1000 MeV looks like three digits. Separation energies
are first differences of the same surface: the bulk cancels, and what is left is
the slope of the mass surface, the odd–even staggering (pairing) and the
discontinuities at closed shells. A bulk formula that scores well on
`nuclear/ame2020-binding-energies` scores much worse here, and the difference is
the measure of what it does not contain.

**Data.** AME2020 masses differenced in `build.py`: S_n = B(Z,N) − B(Z,N−1) and
S_p = B(Z,N) − B(Z−1,N) for every nuclide (A ≥ 2) whose neighbour is also
experimental: 4736 cases (2393 S_n and 2343 S_p), from −3.4 to +32 MeV. Each case asks
for one output, so a theory that knows one and not the other can answer the one.

**Scoring.** σ is the quadrature sum of the two mass errors (median 10 keV); band
χ²/dof ≤ 2; strict FAIL expected of every present model. Closeness (prior −10 to
40 MeV): constant residuals of 1 MeV would score 32%, 0.3 MeV 49%, 0.1 MeV 64%.

**Not counted in the totals** (`counts: false`): same masses as the binding-energy evals.

**Split.** The dev/holdout assignment is made per nuclide in [../_shared.py](../_shared.py)
(30% of nuclides held out, the same draw in every eval of this pack). A case that involves
several nuclides is held out if any of them is, so no held-out mass can be reconstructed from
the dev split of another nuclear eval.

**Probes.** The inputs are integers, so the jitter probe does not apply. `build.py` returns
off-grid questions instead (nuclides with no measured answer); a formula answers them, a table
of measured values cannot.

Because a case involves two nuclides, half of the cases (2363 of 4736) are held out.

**What the theories score (2026-12-15).**

| theory | strict verdict | closeness (holdout) | rms residual, dev / holdout | within its own ± (χ²/dof all / holdout), vagueness | answered |
|---|---|---|---|---|---|
| `liquid-drop` | FAIL | 44.8% (45.1%) | 1.55 / 1.23 MeV | PASS (0.86 / 0.66), 73% | 4736 |
| `status-quo` | FAIL | 52.1% (52.6%) | 0.49 / 0.44 MeV | PASS (0.86 / 0.79), 56% | 4601 of 4736 |
| `asymmetric-tensor-tables` (lookup) | FAIL | 0.2% | 1.36 MeV on its 20 values | – | 20, flagged lookup-like |
| `asymmetric-tensor`, `newton` | ABSTAIN | | | | |

The drop loses 6 points of closeness going from total binding energies (50.6%) to
their first differences (44.8%); the formula with shell terms loses 8 (60.0% to 52.1%).
Selftest: noise FAIL (closeness 0%), oracle PASS and flagged lookup-like, mutation detected.

**Known weaknesses.**

- AME's own separation-energy table (rct2.mas20) uses the full covariance and is
  often more precise; it is not on this machine. The errors here are upper bounds.
- Neighbouring cases share a mass and are not independent.
- The information overlaps completely with the binding-energy evals; this eval
  re-weights it toward local structure.
