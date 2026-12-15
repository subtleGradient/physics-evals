# nuclear/shell-gaps

**Question.** The second difference of the mass surface in steps of two neutrons,
gap_2n = 2B(Z,N) − B(Z,N−2) − B(Z,N+2), and in steps of two protons, gap_2p.

**Why this eval.** This is where a drop of liquid stops being enough. For a smooth
B(Z,N) the second difference is the curvature of the surface: it varies slowly, from
several MeV in light nuclei (the symmetry energy is steep there) to about 0.6 MeV
near lead, and has no features. The measured surface has peaks at N or Z = 8, 20,
28, 50, 82, 126: on average 5.3 MeV there against 2.0 MeV everywhere else (A ≥ 17). Steps of two remove the odd–even staggering, so
what is left is curvature and shell structure. The eval asks every nuclide whose
three masses are measured, not a hand-picked list of magic ones: where the peaks
are is part of the question, and a theory is not told.

**Data.** AME2020: 3978 cases (2085 gap_2n and 1893 gap_2p, one output per case), from −1.1 to
+23.4 MeV (the largest are the light α-conjugate nuclei, ⁸Be and ¹²C).

**Scoring.** σ = sqrt(4σ₀² + σ₋² + σ₊²) from the three mass errors (median 20 keV);
band χ²/dof ≤ 2; strict FAIL expected of every present model. Closeness (prior −10
to 30 MeV): constant residuals of 1 MeV would score 34%, 0.3 MeV 53%, 0.1 MeV 70%.

**Not counted in the totals** (`counts: false`): same masses as the binding-energy evals.

**Split.** The dev/holdout assignment is made per nuclide in [../_shared.py](../_shared.py)
(30% of nuclides held out, the same draw in every eval of this pack). A case that involves
several nuclides is held out if any of them is, so no held-out mass can be reconstructed from
the dev split of another nuclear eval.

**Probes.** The inputs are integers, so the jitter probe does not apply. `build.py` returns
off-grid questions instead (nuclides with no measured answer); a formula answers them, a table
of measured values cannot.

Because a case involves three nuclides, 66% of the cases are held out; the dev split
has 1369 cases.

**What the theories score (2026-12-15).**

| theory | strict verdict | closeness (holdout) | rms residual, dev / holdout | within its own ± (χ²/dof all / holdout), vagueness | answered |
|---|---|---|---|---|---|
| `liquid-drop` | FAIL | 47.0% (47.6%) | 1.91 / 1.88 MeV | PASS (0.99 / 0.98), 77% | 3978 |
| `status-quo` (magic numbers put in by hand) | FAIL | 57.9% (58.8%) | 0.74 / 0.64 MeV | PASS (0.80 / 0.73), 60% | 3875 of 3978 |
| `asymmetric-tensor`, `asymmetric-tensor-tables`, `newton` | ABSTAIN | | | | |

Where the two differ (A ≥ 17; mean value in MeV at the neutron or proton number shown):

| N or Z | cases | measured | `liquid-drop` | `status-quo` |
|---|---|---|---|---|
| 28 | 26 | 6.00 | 3.81 | 6.65 |
| 50 | 48 | 5.53 | 2.42 | 4.77 |
| 82 | 47 | 4.04 | 1.54 | 3.57 |
| 126 | 12 | 3.59 | 0.59 | 3.93 |
| all six magic numbers | 168 | 5.33 | 3.33 (rms residual 2.96) | 5.32 (rms residual 1.43) |
| every other number | 3729 | 1.96 | 2.32 (rms residual 1.10) | 1.90 (rms residual 0.62) |

Selftest: noise FAIL (closeness 0%), oracle PASS and flagged lookup-like, mutation detected.

**Known weaknesses.**

- A large value is not always a closed shell: shape changes and the N = Z line
  (Wigner energy) also produce peaks. The eval scores the number, not its name.
- Neighbouring cases share masses and are not independent.
- Closeness is averaged over all nuclides, so the few dozen peaks carry little
  weight in it; a smooth formula gets most of the off-peak values right to about
  0.5 MeV. The per-case results show the failure at the peaks.
