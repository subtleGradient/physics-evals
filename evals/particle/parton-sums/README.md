# particle/parton-sums

**What is asked.** Two integrals over the quark content of the proton:

1. the fraction of the proton's momentum carried by all quarks and antiquarks, at Q = 2 GeV;
2. the number of anti-down minus anti-up quarks with 0.015 < x < 0.35, at Q² = 54 GeV².

**Targets** (from `data/lhapdf-moments/moments.yaml`, computed by `data/lhapdf-moments/reduce.py`):

| | CT18 NNLO | MSHT20 NNLO | NNPDF4.0 NNLO | target | (PDF4LHC21, not used) |
|---|---|---|---|---|---|
| quark momentum fraction | 0.5867 ± 0.0082 | 0.5922 ± 0.0075 | 0.6005 ± 0.0026 | 0.593 ± 0.010 | 0.5923 ± 0.0091 |
| ∫(d̄ − ū)dx, 0.015–0.35 | 0.070 ± 0.018 | 0.088 ± 0.012 | 0.103 ± 0.015 | 0.087 ± 0.023 | 0.082 ± 0.016 |

So quarks carry 59 % of the momentum and something without electric or weak charge carries the other
41 %; and the proton's sea holds more anti-down than anti-up.

**What is measured and what is fitted.** Nothing here is a direct measurement. A parton-distribution set
is a fit of QCD to thousands of cross sections. The fits impose that the momentum shares add up to one
(so the gluon share is not a separate result) and that the proton has two up and one down valence quark
(so the Gross-Llewellyn Smith and Adler sum rules cannot be tested with these files; no eval was built
for them). The dependence on Q in a grid is the evolution equation, so one scale per question is asked.
The Gottfried sum itself (the integral down to x = 0) is not asked, because below the measured range the
three fits extrapolate differently.

**Error model, fixed before the numbers were computed.** Target = unweighted mean of the three fits;
variance = mean of their quoted variances + sample variance of their central values. The error model is
ours, so the verdict is a chi-squared band (PASS ≤ 2 per degree of freedom).

**Who answers.** `quark-model-no-colour` (quarks only): all of the momentum, and no antiquarks at all,
so 1 and 0. It fails both. The status quo is **out of scope**: perturbative QCD predicts how the quark
share changes with scale and that it tends to 3n_f/(16 + 3n_f), not its value at 2 GeV, and it makes
ū and d̄ in equal numbers. Lattice QCD computes the first number; it is not implemented here.

**Known weaknesses.** Two numbers. The three fits share most of their input data. The targets are as
theory-laden as a target can be. The x range and Q² of the second question were recalled from memory
(they define the integral; they are not data).
