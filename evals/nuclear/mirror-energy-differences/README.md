# nuclear/mirror-energy-differences

**Question.** Exchange protons and neutrons. By how much does the binding energy
change? Output: B(Z,N) − B(N,Z) for the neutron-rich member (Z < N) of each mirror pair.

**Why this eval.** If the force between nucleons does not care which is which, the
difference is purely the energy of the charge: for ³H–³He it is 0.764 MeV, the
Coulomb repulsion of the two protons in ³He and little else. The bulk energy, the
surface, pairing and shell effects cancel, so the eval isolates the electrostatics
of the nucleus (and charge-symmetry breaking) from everything a mass formula fits.
For a charged-drop model it is a prediction with no freedom: the Coulomb coefficient
is fixed by the radius.

**Data.** AME2020: the 112 mirror pairs with both masses experimental, A = 3 to 75,
N − Z = 1 to 5. σ is the quadrature sum of the two mass errors (1 eV for A = 3,
median 5 keV).

**Scoring.** Experimental errors; band χ²/dof ≤ 2; strict FAIL expected of every
model. Closeness (prior 0–50 MeV): constant residuals of 1 MeV would score 30%,
0.3 MeV 45%, 0.1 MeV 59%.

**Not counted in the totals** (`counts: false`): these are differences of masses that
the two binding-energy evals already count.

**Split.** The dev/holdout assignment is made per nuclide in [../_shared.py](../_shared.py)
(30% of nuclides held out, the same draw in every eval of this pack). A case that involves
several nuclides is held out if any of them is, so no held-out mass can be reconstructed from
the dev split of another nuclear eval.

**Probes.** The inputs are integers, so the jitter probe does not apply. `build.py` returns
off-grid questions instead (nuclides with no measured answer); a formula answers them, a table
of measured values cannot.

**What the theories score (2026-12-15).**

| theory | strict verdict | closeness (holdout) | rms residual, dev / holdout | within its own ± (χ²/dof all / holdout), vagueness | answered |
|---|---|---|---|---|---|
| `liquid-drop` (Coulomb term derived from r₀, classical Z²) | FAIL | 22.5% (22.3%) | 2.58 / 2.58 MeV | PASS (0.98 / 0.99), 82% | 112 |
| `status-quo` (fitted Z(Z−1) and exchange terms, A ≥ 17) | FAIL | 31.6% (31.4%) | 0.61 / 0.59 MeV | PASS (0.97 / 0.94), 48% | 86 of 112 |
| `asymmetric-tensor-tables` (lookup) | FAIL | 1.4% | +0.005 MeV (³H–³He), +0.143 MeV (⁷Li–⁷Be) | – | 2, flagged lookup-like |
| `asymmetric-tensor`, `newton` | ABSTAIN | | | | |

For ³H–³He (0.7638 MeV) the classical drop gives 1.46 MeV. Selftest: noise FAIL
(closeness −2%), oracle PASS and flagged lookup-like, mutation detected.

**Known weaknesses.**

- The proton-rich member is often unbound; its "mass" is a resonance energy and is
  shifted by the Thomas–Ehrman effect. That is physics a theory should get, but it
  is a different mechanism from the bulk Coulomb energy.
- The neutron–hydrogen mass difference is removed by the definition of B; a theory
  that predicts that difference is tested elsewhere.
- 49 of 112 cases are held out (either member held out), leaving 63 to fit on.
