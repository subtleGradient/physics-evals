# nuclear/charge-radii

**Question.** What is the root-mean-square radius of the charge distribution of a
nucleus with Z protons and N neutrons?

**Why this eval.** A drop of incompressible medium has R = r₀A^(1/3): one number for
907 nuclei. The data follow that law to a few percent and then depart from it in
structured ways (kinks at closed shells, odd-even staggering, jumps where nuclei
deform, the shrinking of the calcium chain between ⁴⁰Ca and ⁴⁸Ca), which is what a
theory with more than a drop in it has to explain.

**Data.** The `radius` column of the IAEA LiveChart ground-state table
(`data/iaea-livechart/`), which LiveChart takes from Angeli & Marinova (2013): 907
nuclei from ²H to ²⁴⁸Cm, errors from 0.001 to 0.31 fm (median 0.005 fm). The
neutron and proton rows are dropped (see PROVENANCE.md).

**Scoring.** Published errors; verdict band χ²/dof ≤ 2 because the errors within an
isotopic chain are correlated in a way a one-column table cannot express. A global
formula is expected to FAIL strictly; closeness (prior 0–10 fm) ranks accuracy:
constant residuals of 0.1 fm would score 52%, 0.05 fm 64%, 0.02 fm 78%.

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
| `liquid-drop` (r₀ only) | FAIL | 64.6% (65.7%) | 0.125 / 0.102 fm | PASS (0.94 / 0.68), 52% | 907 |
| `status-quo` (4 fitted numbers, A ≥ 17) | FAIL | 82.4% (83.9%) | 0.027 / 0.027 fm | PASS (0.69 / 0.57), 27% | 884 of 907 |
| `asymmetric-tensor-tables` (lookup) | FAIL | 1.6% overall; 63% on the 22 it answers | 0.071 fm on those 22 | – | 22, flagged lookup-like |
| `asymmetric-tensor`, `newton` | ABSTAIN | | | | |

Selftest: noise FAIL (closeness 0%), oracle PASS and flagged lookup-like, mutation detected.

**Known weaknesses.**

- "Measured radius" is the end of a long reduction (see `theory_laden`): QED in a
  static nuclear field, a model charge shape, calculated nuclear polarization, and
  atomic factors for isotope shifts. A theory that changes lepton–nucleus physics
  cannot take these numbers at face value.
- Isotope-shift chains are counted as independent points; long chains (Hg, Cs, Ba,
  Sn, rare earths) are over-weighted.
- The light radii in this file predate the muonic-atom results (the file's ⁴He is
  1.6755 ± 0.0028 fm); an eval of the muonic values needs those papers' tables.
- Deformation is not given to the theory.
