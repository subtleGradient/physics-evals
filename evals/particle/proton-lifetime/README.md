# particle/proton-lifetime

**Question.** How often does a proton decay into a positron and a neutral pion, and how often into a positive
muon and a neutral pion? The answer is a rate in decays per proton per 10³⁴ years. The theory is told the
electromagnetic coupling and the weak mixing angle at the Z mass, which is what a theory that unifies the forces
needs in order to say at what energy it does so; a theory with a stable proton answers zero.

**Why this eval.** Grand unification puts quarks and leptons in one multiplet, and the heavy gauge bosons that
connect them let the proton decay. The rate goes as the inverse fourth power of the unification scale, so the
search is a measurement of that scale thirteen orders of magnitude above any collider. The board had two rows
that unify the gauge couplings (`su5-gut`, `susy-gut`) and scored them only on the couplings, where
supersymmetric unification has its best-known success. This is the test on which unification has a famous
failure, and it was missing.

**Data.** Super-Kamiokande, 306.3 kiloton-years of water between April 1996 and March 2015
(arXiv:1610.03597; the PDF is in the upload folder `01c_arxiv-outsider-toes/gut-proton-decay`). No candidate in
the positron mode; two candidates in the muon mode against 0.87 expected from atmospheric neutrinos. The
published results are lower limits on the partial lifetime at 90% confidence:

| mode | limit on lifetime / branching fraction | limit on the rate, per 10³⁴ yr | sigma scored |
|---|---|---|---|
| p → e⁺ π⁰ | > 1.6 × 10³⁴ yr | < 0.625 | 0.380 |
| p → μ⁺ π⁰ | > 7.7 × 10³³ yr | < 1.30 | 0.790 |

The numbers are typed in `data/proton-decay/superk2017.yaml` with the printed strings and pages;
`python3 data/proton-decay/check_typed_numbers.py` finds each string in the PDF.

**Error model (ours, written before any theory was run).** The collaboration's limit is Bayesian with a prior
flat in the rate above zero. We score a Gaussian in the rate centred on zero whose one-sided 90% point is the
inverse of the published limit: sigma = 1/(1.645 × limit). Because the Gaussian is ours, the verdict is a band
in chi-squared per degree of freedom (PASS up to 2, TENSION up to 4, FAIL beyond), and the eval is
**not counted** (`counts: false`): a limit centred on zero by us is the status quo's answer by construction.
What the eval shows is which rows the search excludes. For the positron mode the true posterior is close to an
exponential (no candidate), whose tail is longer than a Gaussian's: a rate of twice the limit sits at 3.3 sigma
here and at the 99% point of the exponential. The verdicts of the rows on the board are not close to that
region. For the muon mode the two candidates make the published limit weaker than the exposure alone would give,
and the sigma scored inherits that.

**What is not tested.** Only two modes. A theory whose proton decays mainly into a kaon and a neutrino, which is
the dominant mode of supersymmetric unification through dimension-five operators, is barely touched: the search
for that mode is not in the upload folder (the review hep-ph/0601023 in the same folder discusses it at length).
A limit on a partial rate is also not a limit on baryon-number violation in general.

**No handle for this null.** Nothing in a theory with a stable proton sets a scale for the decay, so there is no
symmetry-breaking input to which an honest zero would respond. The eval asks six off-grid questions (three other
values of the mixing angle for each mode) instead. A theory that answers zero everywhere is flagged
`insensitive`, which is neutral; a unified theory's rate moves by many orders of magnitude over those questions.

**Who is favoured by this eval existing.** Every theory with a conserved baryon number, the Standard Model
first. It was added by someone who knew that minimal SU(5) fails it and that supersymmetric unification's
gauge-boson-mediated decay does not (`selected_for`).

**Scores (2026-12-15, after the answers were committed).**

| theory | rate, e⁺π⁰ (per 10³⁴ yr) | rate, μ⁺π⁰ | verdict |
|---|---|---|---|
| status-quo | 0 | 0 | PASS (flag: insensitive) |
| noncommutative-geometry-sm | 0 | 0 | PASS, the status quo's answer for the status quo's reason |
| su5-gut | 2.8 × 10¹⁰ (lifetime 3.6 × 10²³ yr) | not answered | FAIL |
| susy-gut | 0.022 (lifetime 4.5 × 10³⁵ yr) | not answered | PARTIAL: 0.06 sigma on the mode it answers; gauge-boson exchange only |
| string-theory, e8-lisi | decline: vacuum-dependent; decay predicted without a rate | | out of scope, with the reason |

The minimal SU(5) number is this board's row, whose unification scale (1.1 × 10¹³ GeV) comes from the two couplings
the eval hands over. The value usually quoted for minimal SU(5), 10³¹±¹ years (the Super-Kamiokande paper, p.2 of
the PDF), is excluded as well: a rate of 10² to 10⁴ in these units against a limit of 0.6.

**Known weaknesses.**

- Two numbers, both limits. The eval cannot reward a theory for predicting a rate just below the limit over one
  far below it.
- The inputs serve unified theories. A theory with another mechanism for proton decay (black holes, instantons,
  leptoquarks at low mass) needs other inputs and has none here.
- Hadronic physics sits between any unified theory and the rate: the matrix element of the three-quark operator
  between a proton and a pion. The eval does not provide it; a theory must state where its value comes from.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught as lookup-like. Mutation detected.
Provenance: three sources verified.
