# particle/neutrino-mass-splittings

**Question.** Do neutrinos have mass, and how far apart are the masses? The two mass-squared
splittings Δm²₂₁ and Δm²₃₁ of the three-flavour oscillation formula, as fitted to all oscillation
data at once by NuFIT 6.0 (normal ordering). The companion eval
[neutrino-mixing-angles](../neutrino-mixing-angles/) asks for the angles; they are separate evals
so that a flavour model, which says nothing about masses, can be judged on the angles alone.

**Data.** `data/nufit-6.0/table1.yaml`, typed from arXiv:2410.05380, Table 1 (printed page 6),
the variant "IC24 with SK atmospheric data", normal ordering, the paper's best fit (the inverted
ordering is disfavoured by Δχ² = 6.1 in that variant; in the other variant the orderings are within
Δχ² = 0.6 with the inverted one ahead). Every typed number was found in the PDF's extracted text
by `data/nufit-6.0/check.py` (18 of 18) and checked again by a second context
(`review/REPORT-2.md`). Asymmetric errors are taken at their larger side; the two numbers are
treated as independent because the paper's correlation matrix is not on this machine.

**Error model.** The fit's own 1σ, nothing added; written before any theory was run on the eval.

**Why this eval exists.** Until now every particle eval was one the Standard Model passes or
nearly passes. Neutrino mass is the one measurement in the Standard Model's own sector that the
model as written got wrong: with massless neutrinos there are no splittings and no flavour change.
The status quo of today carries the masses as fitted parameters, so its answer restates the eval
(flagged `restated`: not counted as a pass; it does count in closeness, as every restated cell does).

**Theories.**

| theory | answer | verdict |
|---|---|---|
| `status-quo`, `standard-model`, `string-theory` | the fitted values | PASS, restated (not counted) |
| `sm-massless-neutrinos` | both splittings zero | FAIL (126σ pooled: 39σ on Δm²₂₁, 120σ on Δm²₃₁) |
| `tribimaximal` | abstains (a pattern for the angles says nothing about masses) | no answer |
| everything else | out of scope or no answer | – |

**What the eval cannot do.** It cannot test a mechanism for the masses (seesaw, Dirac, Majorana):
the observables are the same for all of them. It cannot tell the normal from the inverted ordering
(one ordering is assumed). A theory in which flavour change is not oscillation has to say what its
parameters would be for the same experiments.

**Red test.** `./pe selftest -e particle/neutrino-mass-splittings`: noise fails, the oracle passes
and is caught, a mutated answer is detected.
