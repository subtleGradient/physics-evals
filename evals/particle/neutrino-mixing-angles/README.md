# particle/neutrino-mixing-angles

**Question.** How large are the three angles of the neutrino mixing matrix? sin²θ₁₂, sin²θ₂₃ and
sin²θ₁₃ from NuFIT 6.0 (normal ordering). The companion eval
[neutrino-mass-splittings](../neutrino-mass-splittings/) asks for the masses.

**Data.** `data/nufit-6.0/table1.yaml`, typed from arXiv:2410.05380, Table 1 (printed page 6),
"IC24 with SK atmospheric data", normal ordering; checked by `data/nufit-6.0/check.py` and by a
second context (`review/REPORT-2.md`).

**Error model.** sin²θ₁₂ and sin²θ₁₃: the fit's asymmetric 1σ at its larger side, which reproduces
the printed 3σ ranges to 0.002. sin²θ₂₃: the fit is bimodal across the two octants (the other
variant of the analysis puts the best fit in the upper octant, 0.561), and the upper edge of the printed 3σ
range, 0.435 to 0.585, is seven 1σ errors above the best fit; a Gaussian with that 1σ would exclude
the paper's own alternative at 5σ. The error used is a third of the full 3σ width, 0.050, so that the
octant is left open (0.561 is then at 1.8σ), as the paper leaves it (this was the second reviewer's finding, applied before any
theory was scored on the split eval). The three numbers are treated as independent; the
correlation matrix is not on this machine.

**Why this eval exists.** It is the one place in the Standard Model's sector where a parameter-free
prediction of measured numbers was made: tribimaximal mixing (sin²θ₁₂ = 1/3, sin²θ₂₃ = 1/2,
θ₁₃ = 0) fitted the data for a decade and was excluded when θ₁₃ was measured in 2012. The status quo
fits the angles and restates them.

**Theories.**

| theory | answer | verdict |
|---|---|---|
| `status-quo`, `standard-model`, `string-theory` | the fitted values | PASS, restated (not counted) |
| `tribimaximal` (Harrison–Perkins–Scott 2002) | 1/3, 1/2, 0 | FAIL on θ₁₃ (about 38σ); θ₁₂ at 2σ, θ₂₃ within 1σ |
| `sm-massless-neutrinos` | abstains (with massless neutrinos the angles are unobservable) | no answer |
| everything else | out of scope or no answer | – |

**What the eval cannot do.** It cannot decide the θ₂₃ octant or δ_CP (not asked: its 3σ range
covers two thirds of the circle). A flavour model that predicts the angles as functions of the
charged-lepton masses has to supply those itself.

**Red test.** `./pe selftest -e particle/neutrino-mixing-angles`: noise fails, the oracle passes
and is caught, a mutated answer is detected.
