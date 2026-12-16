# particle/neutrino-oscillation

**Question.** Do neutrinos change flavour in flight, and by how much? Two cases: the two mass-squared
splittings (Δm²₂₁, Δm²₃₁) and the three mixing angles (sin²θ₁₂, sin²θ₂₃, sin²θ₁₃) of the three-flavour
oscillation formula, as fitted to all oscillation data at once by NuFIT 6.0.

**Data.** `data/nufit-6.0/table1.yaml`, typed from arXiv:2410.05380, Table 1, p.5, the variant "IC24
with SK atmospheric data", normal ordering (the paper's best fit; the inverted ordering is disfavoured
by Δχ² = 6.1 in that variant). Every typed number was found in the PDF's extracted text by
`data/nufit-6.0/check.py` (18 of 18); a second person has not checked them. Asymmetric errors are
taken at their larger side; the five numbers are treated as independent because the paper's
correlation matrix is not on this machine.

**Error model.** The fit's own 1σ, nothing added. Written before any theory was run on the eval
(the theories below were written the same hour; the numbers they carry are the same fit).

**Why this eval exists.** Until now every particle eval was one the Standard Model passes or
nearly passes. Neutrino oscillation is the one measurement in the Standard Model's own sector
that the model as written got wrong: with massless neutrinos there are no splittings and no
flavour change. The status quo of today carries neutrino masses and the PMNS matrix as fitted
parameters, so its answer restates the eval (flagged `restated`, not counted as a pass). The
board therefore shows, in the status quo's own sector, a cell it does not predict.

**Theories.**

| theory | answer | verdict |
|---|---|---|
| `status-quo`, `standard-model`, `string-theory` | the fitted values | PASS, restated (not counted) |
| `sm-massless-neutrinos` | both splittings zero; angles undefined (abstained) | FAIL, 126σ |
| `tribimaximal` (Harrison–Perkins–Scott 2002) | sin²θ₁₂ = 1/3, sin²θ₂₃ = 1/2, θ₁₃ = 0; masses abstained | FAIL, 38σ (θ₁₃); closeness 31% |
| everything else | out of scope or no answer | – |

**What the eval cannot do.** It cannot test a mechanism for the masses (seesaw, Dirac, Majorana):
the observables are the same for all of them. It cannot tell the normal from the inverted ordering
(one ordering is assumed). A theory in which flavour change is not oscillation has to say what its
parameters would be for the same experiments.

**Red test.** `./pe selftest -e particle/neutrino-oscillation`: noise fails (closeness 7%), the
oracle passes and is caught, a mutated answer is detected.
