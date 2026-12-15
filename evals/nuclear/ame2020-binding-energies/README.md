# nuclear/ame2020-binding-energies

**Question.** A nucleus has Z protons and N neutrons. How much energy binds it?
The theory is told Z and N and nothing else, and returns the total binding energy in MeV.

**Why this eval.** It is the oldest quantitative success of continuum mechanics in
subatomic physics: an incompressible charged drop with surface tension, plus two
quantum terms, reproduces 2477 numbers spanning 87 to 1959 MeV to about 3 MeV with
five coefficients. It is also where every later refinement was paid for in fitted
numbers, so it is the place to count them.

**Data.** AME2020 (`data/ame2020/`): every nuclide with A ≥ 17 whose mass is
experimental, 2477 cases, one per nuclide. Values that AME extrapolates from the
trend of the mass surface ('#' entries) are excluded: they are model output.
B = Z·M(¹H) + N·M(n) − M(atom), computed from the mass-excess column; the loader
checks it against the printed binding energy per nucleon for every row.

**One case per nuclide, not per isotopic chain.** The experimental errors are
independent to the accuracy that matters, each nuclide is one question, and a
per-nuclide holdout is then possible. The price: the holdout tests interpolation
(held-out nuclides have dev neighbours), not extrapolation to the drip lines.

**Scoring, and what PASS means.** The errors are the experimental ones, median
6 keV. No theory of nuclei is accurate to keV, so:

- the **strict verdict is FAIL for every present model**, with χ²/dof of 10⁴ and up.
  That is correct and is not where this eval discriminates;
- **closeness** ranks accuracy. With the prior of 0–2500 MeV, constant residuals of
  3 MeV would score 45%, 1 MeV 54%, 0.3 MeV 65%, 10 keV 90%;
- a theory that returns its own 1σ model error gets the **stated verdict**: PASS
  (χ²/dof ≤ 2 with that error added) means *the declared error covers the actual
  residuals*, and the vagueness column shows what that cost. A band in χ²/dof is
  used rather than a p-value because model residuals are neither Gaussian nor
  independent between neighbouring nuclides.

The rule was fixed before any theory was run.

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
| `liquid-drop` (5 fitted numbers) | FAIL | 50.6% (50.8%) | 3.34 / 3.19 MeV | PASS (0.99 / 0.93), 56% | 2477 |
| `status-quo` (11 fitted + 8 magic numbers) | FAIL | 60.0% (60.4%) | 1.12 / 1.03 MeV | PASS (0.98 / 0.88), 47% | 2477 |
| `asymmetric-tensor-tables` (lookup) | FAIL | 0.1% | 14.0 MeV on its 8 nuclides | – | 8, flagged lookup-like |
| `asymmetric-tensor`, `newton` | ABSTAIN | | | | |

The eval ranks the drop below the drop-plus-shells formula by 9 points of closeness, on
the holdout as on the dev split, and both stated errors survive the holdout. The
published state of the art (rms 0.3 to 0.6 MeV with 15 to 30 fitted numbers) is not
implemented and would score higher than either. Selftest: noise FAIL (closeness 0%), oracle PASS and
flagged lookup-like, mutation detected.

**Known weaknesses.**

- Atomic masses: the target includes the electron-binding difference (0.7 MeV at
  uranium). A theory aiming below 1 MeV must add an atomic term; the eval does not
  remove it, because removing it requires an atomic-structure calculation.
- Interpolation holdout only. An extrapolation test needs an older evaluation
  (AME2003 or AME2012) to define "nuclides measured since"; it is not on this machine.
- The prior is uniform in MeV, so the score is the field's usual figure of merit
  (absolute deviation); light nuclei, where relative errors are largest, weigh no
  more than heavy ones.
- Correlations between AME masses are ignored.
