# nuclear/shell-gaps

**Question.** The second difference of the mass surface in steps of two neutrons,
gap_2n = 2B(Z,N) − B(Z,N−2) − B(Z,N+2), and in steps of two protons, gap_2p.

**Why this eval.** This is where a drop of liquid stops being enough. For any smooth
B(Z,N) the second difference is small and featureless, about 1 MeV, falling slowly
with A. The measured surface has peaks of 4 to 8 MeV at N or Z = 8, 20, 28, 50, 82,
126 and smaller ones elsewhere. Steps of two remove the odd–even staggering, so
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

**Known weaknesses.**

- A large value is not always a closed shell: shape changes and the N = Z line
  (Wigner energy) also produce peaks. The eval scores the number, not its name.
- Neighbouring cases share masses and are not independent.
- Closeness is averaged over all nuclides, so the few dozen peaks carry little
  weight in it; a smooth formula gets most of the off-peak values right to about
  0.5 MeV. The per-case results show the failure at the peaks.
