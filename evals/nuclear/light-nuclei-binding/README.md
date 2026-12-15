# nuclear/light-nuclei-binding

**Question.** The same observable as `nuclear/ame2020-binding-energies`, asked of the
71 nuclides with 2 ≤ A ≤ 16: the deuteron (2.2246 MeV), the triton and ³He, the α
particle (28.296 MeV), and the p-shell up to ¹⁶O.

**Why a separate eval.** Here nothing is "bulk". The α particle is bound by 7.1 MeV per
nucleon and its neighbours at A = 5 not at all; ⁸Be falls apart into two α. A formula
in A and Z has no reason to work, and few-body dynamics decides. A theory that claims
to derive nuclei from a medium has to show it here first; a mass formula that passes
the heavy eval is expected to fail this one. Keeping the two apart keeps both visible.

**Data.** AME2020, all experimental entries with A ≤ 16. Thirty of the 71 ground
states are unbound to particle emission (⁴H, ⁵He, ⁵Li, ⁸Be, ⁹B, …); they are kept
with AME's uncertainties. The boundary A ≤ 16 was fixed before any theory was run.

**Scoring.** Experimental errors only: 0.4 eV for the deuteron, median 2 keV, up to
0.5 MeV for broad resonances. As in the heavy eval the strict verdict of any model
is expected to be FAIL; closeness (prior 0–150 MeV) ranks accuracy: constant
residuals of 1 MeV would score 33%, 0.1 MeV 55%, 1 keV 84%. The mirror pair
³H–³He is asked as a difference in `nuclear/mirror-energy-differences`.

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
| `liquid-drop` | FAIL | 20.9% (20.3%) | 11.3 / 11.9 MeV | **FAIL** (12 / 13), 78% | 71 |
| `asymmetric-tensor-tables` (lookup) | FAIL | 9.3% overall; 29% on the 15 it answers | 1.22 MeV on those 15 (the drop: 2.87 MeV on the same) | – | 15, flagged lookup-like |
| `status-quo` | ABSTAIN (few-body calculation not implemented) | | | | |
| `asymmetric-tensor`, `newton` | ABSTAIN | | | | |

The drop formula fails here even by its own stated error, which is the point of keeping
the eval separate. Selftest: noise FAIL (closeness 4% in one draw, −1% in another; 71
cases), oracle PASS and flagged, mutation detected.

**Known weaknesses.**

- 71 cases, 17 of them held out: the holdout is small.
- For broad resonances the "mass" depends on how the resonance energy is defined;
  AME's error does not include that ambiguity.
- The light masses are strongly correlated in AME through a few reactions; treated
  as independent.
- The standard answer here is an ab initio few-body calculation, which this
  repository does not run; the status-quo theory abstains, which under-represents
  the consensus on this eval.
