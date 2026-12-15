# atomic/heliumlike-term-values

**Question.** Li⁺, Be²⁺ or B³⁺ with one electron in 1s and the other in the level (n, l, 2S+1, J):
how much energy removes the excited electron? 130 levels, from 1s2s ³S₁ to 1s9h.

**Why this eval.** These are the *measured* low and Rydberg levels of two-electron atoms on
this machine (ASD's helium and C⁴⁺ tables are calculations). They hold three things a picture of
two independent particles cannot give: the quantum defects of penetrating orbits, the
polarization of the inner electron by the outer one, and the splitting between singlet and
triplet levels of the same configuration, which has no classical counterpart. A theory that
treats the inner electron as a rigid screen gets none of them and is still right to a percent;
the eval shows how much of the rest a theory has.

**Data.** NIST ASD 5.12 level tables of Li II, Be III, B IV. ASD lists each level as
(theoretical limit) − (experimental term value) and says so; the eval takes limit − level, which
is the experimental term value again, with the uncertainty ASD gives "for the separation from
the ionization limit" (0.1 cm⁻¹ for the best Li II levels, 10 cm⁻¹ for n = 2 of B IV; median
2 × 10⁻⁵ of the binding energy). Rows referenced to unpublished extrapolations are excluded.
For Li II, ASD's own warning about levels whose J has no meaning (hyperfine structure as large
as fine structure) removes the triplets above 1s3p ³P other than ³S and everything with l ≥ 3.
Unresolved multiplets are one case. Selection code: [../_shared.py](../_shared.py)
(`heliumlike_term_values`) and [build.py](build.py).

**Scoring.** χ² with those uncertainties, levels treated as independent; the verdict is a band in
χ²/dof (PASS ≤ 2, TENSION ≤ 4) because the uncertainties are a later evaluation of measurements
from 1959 to 2008. Prior: log-uniform, 1 eV to 10 keV. 30% holdout.

**Results (2026-12-15, run here).**

| theory | verdict | closeness | χ²/dof | note |
|---|---|---|---|---|
| bohr | FAIL | 57.8% | 1.1 × 10⁹ | outer electron on a Bohr orbit around a fully screened nucleus: (Z − 1)² Ry/n² for every l and spin |
| status-quo | FAIL | 74.0% | 8.2 × 10⁶ | answers all 130 by five methods of decreasing rigour; within its stated errors: TENSION (χ²/dof 2.1), vagueness 34% |
| asymmetric-tensor | ABSTAIN | | | closure stated for the ground shell at Z = 2 only |
| dirac, newton | ABSTAIN | | | |

How the status-quo theory answers, and how far off it is (all computed in the theory, nothing
adjusted to these data):

| levels | cases | method | typical error |
|---|---|---|---|
| 1s2s ³S, ¹S | 6 | Hylleraas variational with α² and α³ corrections, as for the ground level | 1 to 2 × 10⁻⁶ for Li⁺ (1.5σ); within the data's errors for B³⁺; Be²⁺ see below |
| l ≥ 3 | 28 | hydrogenic electron polarizing the 1s core (core polarizabilities computed) | median 2 × 10⁻⁵, median 1.1σ, worst 4σ |
| 1s.nd | 29 | the same plus first-order penetration and exchange | 6 × 10⁻⁵ to 4 × 10⁻⁴ |
| 1s.np | 38 | hydrogenic plus first-order penetration and exchange (no polarization) | 5 × 10⁻⁴ to 1.4 × 10⁻², median 3 × 10⁻³ |
| 1s.ns, n ≥ 3 | 29 | quantum defect of the computed 2s level, held constant | 2 × 10⁻⁴ to 5 × 10⁻³, median 2 × 10⁻³ |

The strict FAIL is the approximate methods meeting data a thousand times more precise than
they are. The proper treatment of the p and d levels (P- and D-wave Hylleraas functions) and of
the higher s levels (a basis with two length scales) is not implemented.

**A discrepancy in the data that this eval does not resolve.** For Be²⁺ the two 1s2s levels
differ from the status-quo calculation by +3.0 cm⁻¹ (³S₁) and −3.8 cm⁻¹ (¹S₀), that is 15 and 8
times their stated uncertainties (0.2 and 0.5 cm⁻¹). The same calculation, unchanged, is
0.15 and 0.19 cm⁻¹ from the Li⁺ measurements (stated 0.10 and 0.15), 0.35 cm⁻¹ from the reference
calculations for C⁴⁺ and, for helium, off by exactly its known basis error. Either those two
uncertainties are too small or the calculation fails at Z = 4 alone, for which no mechanism is
apparent. The eval keeps the published numbers and errors as they are: it is not the eval
author's place to discount data by comparing them with one of the theories under test. Readers
should know that these two cases contribute about 280 to the χ² of a theory that agrees with
this calculation.

**Known weaknesses.**

- Term values are themselves reduced from wavelengths by extrapolating Rydberg series to their
  limits with quantum-defect or polarization formulas, so the targets assume that highly
  excited levels become hydrogenic in the standard way (`theory_laden`).
- Levels of one series share the error of its limit; no covariance is published. Four h and i
  levels of B IV (6h, 7h, 8h, 8i) lie 2.1 to 2.7 of their uncertainties *below* the hydrogenic
  value (Z − 1)² Ry/n², which an attractive polarization cannot produce; that is what a common
  error of a series limit looks like.
- 47 of the 130 cases merge unresolved rows; their labels are nominal.
- LS labels at high l are nominal (singlet and triplet mix).
- The ion left behind and the nuclear inputs are as in the other ionization evals.

**Selftest (2026-12-15).** noise FAIL at 0%; oracle PASS at 100%, flagged lookup-like;
mutation detected; provenance verified (8 sources).
