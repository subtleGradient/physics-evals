# gravity/inverse-square-short-range

**Question.** Does the attraction between two laboratory bodies keep to Newton's inverse-square law when the
gap between them shrinks to 50 micrometres? The departure is written the way the experimenters write it,
V(r) = V_N(r) [1 + α exp(−r/λ)]. The theory is given a strength α and returns the range λ of its own
longest-ranged departure of at least that strength; zero if it has none.

**Why it is here.** In 1998 Arkani-Hamed, Dimopoulos and Dvali proposed that gravity is weak because it
spreads into extra dimensions as large as a millimetre, and said that for two such dimensions "planned
sub-millimeter measurements of gravity may observe the transition from 1/r² → 1/r⁴" (arXiv:hep-ph/9803315,
abstract). The Eöt-Wash group made the measurements. Both papers are in
`~/Uploads/03b_arxiv-gravity-tests-lorentz-extra-dims/extra-dimensions`.

**Data** (typed in `data/modified-gravity-tests/short_range.yaml`, pages there, checked by
`data/modified-gravity-tests/check_typed_numbers.py`):

| case | strength α | longest range allowed at 95% | gaps covered | source |
|---|---|---|---|---|
| strength-1-lee-2020 | 1 | 38.6 µm | 52 µm to 3.0 mm | Lee et al. 2020, abstract |
| strength-8-3-kapner-2007 | 8/3 | 44 µm | 55 µm to 9.53 mm | Kapner et al. 2007, p.4 |

Not scored, kept in the data file: the 2007 limit at α = 1 (56 µm), superseded by 2020; the 2020 limit on the
"toroidal radius" of the largest extra dimension (30 µm), because the paper does not print the strength it
assumed; the limits on unification masses (3.2 TeV in 2007, 7.1 TeV in 2020), which belong to a definition
of the mass in the authors' references.

**What the theory sees.** The strength, the smallest and largest gap, and the interval of ranges the 2020
analysis scanned (5 µm to 9 mm; the 2007 paper does not print its own interval, so the same one is given
for both cases). Three further strengths (0.01, 100, 10⁴) are asked and not scored.

**Error model (fixed before any theory was run; it is ours).** The papers give one-sided limits. We score a
Gaussian centred on zero with σ = limit/2 (the authors call their 95% limits "2σ"): 19.3 µm and 22 µm.
PASS for χ² per case ≤ 2, TENSION to 4, FAIL beyond. So a predicted range of 100 µm is at 5.2σ and 4.5σ.

**Counted?** No (`counts: false`). The Gaussian is centred on the status quo's answer by our construction;
a limit is not a measurement with an error. The eval shows which rows the limits exclude and gives no row a
pass to count.

**Who is favoured by this eval existing.** Every theory with no new force or dimension at these scales
(Newton, general relativity, and all rows that borrow them) answers zero and passes without work. The eval
exists because of one family it can fail, large extra dimensions, and it was added knowing that the
two-dimension version with a 1 TeV scale fails. A blind draw from the prior (uniform to 1 cm) is not a FAIL
about 0.6% of the time.

**Weaknesses.** A theory with a departure of another shape must translate it into a Yukawa term and the eval
cannot check that. A constant zero does not respond to the strength, so the jitter probe cannot tell a
derived zero from an asserted one here; there is no symmetry-breaking handle. The two cases share a
laboratory and a method.
