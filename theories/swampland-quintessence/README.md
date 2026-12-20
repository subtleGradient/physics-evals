# swampland-quintessence

The de Sitter swampland conjecture (Obied, Ooguri, Spodyneiko, Vafa, arXiv:1806.08362v3;
`~/Uploads/04b_arxiv-quantum-gravity-programs/string-m-theory/src__1806.08362.pdf`) as a statement
about dark energy.  The row `string-theory` (not touched) answers the board with general relativity
and a fitted cosmological constant.  This paper, from inside the same programme, says a positive
cosmological constant cannot exist.  That is a prediction that differs, so it is a row of its own.

**The numbers first.**  With the slope of the potential left free, the board's counted cosmology
evals prefer 0.77 (chi2 110.70, against 117.97 for a cosmological constant: Delta chi2 = -7.3 for one
extra number).  Out of sample, the row **fails** `cosmology/desi-dr2-bao-absolute` at 6.1 sigma
(chi2 69 on 13).  The row itself is scored at slope 1, postulated, where its in-sample chi2 is 115.29.

## What is claimed, with pages

- `|grad V| >= c V`, "a swampland criterion in any low energy theory of a consistent quantum theory
  of gravity" (Eq. 1.1, p.2); "c is of order 1 in Planck units" (p.2); examples "all lead to
  c ~ O(1)" (p.4).
- The bound, "while forbidding dS vacua, lends support to quintessence models" (p.3).  For one field
  with constant slope lambda, w tends to -1 + lambda^2/3; acceleration needs lambda < sqrt(2)
  (Eqs. 1.2-1.3, p.3).
- The paper reports that 2018 data required c below about 0.6, "tantalizingly close to and only
  slightly less than" its string values (p.3).  In its Table 1 every listed construction has a slope
  above sqrt(2) (p.9); the authors call those upper bounds on the true c.

## What the row computes

One field, `V = V0 exp(-lambda phi)`, lambda = c = 1 (postulated: "of order 1" read literally, the
same treatment the causal-sets row gets for its coefficient).  Klein-Gordon and Friedmann
equations, flat space, field frozen at early times.  Omega_m and H0 are fitted by
`derivations/fit_cosmology.py` to the counted cosmology evals; V0 follows from flatness.  lambda = 0
reproduces flat Lambda-CDM's chi2 to two decimals (117.97, the status quo's fit before turn 5), which checks the integration.

## Result (derivations/fit_cosmology.out, run 2026-12-15 PST)

| slope lambda | Omega_m | H0 | w today | chi2 on the 7 counted evals | against lambda = 0 |
|---|---|---|---|---|---|
| 0 (cosmological constant) | 0.295 | 68.85 | -1 | 117.97 | |
| 0.5 | 0.292 | 68.77 | -0.96 | 113.27 | -4.7 |
| 0.77 (best, if free) | 0.288 | 68.60 | about -0.91 | 110.70 | -7.3 |
| **1 (the row)** | 0.284 | 68.27 | -0.84 | 115.29 | -2.7 |
| 1.2 | 0.281 | 67.73 | -0.76 | 133.05 | +15.1 |
| sqrt(2) | 0.281 | 66.60 | -0.66 | 183.08 | +65.1 |

- The board's distance data (DESI DR2 BAO, Pantheon+ and DES supernova nodes) prefer a rolling
  field to a constant by Delta chi2 = 7.3 for one extra number, about 2.7 sigma, with slope 0.5 to 0.9.
  This is the preference for evolving dark energy that the row w0wa-cdm also shows.
- At slope 1 the row is 2.7 better than a cosmological constant with the same number of fitted
  parameters: not a significant difference.
- Slopes of sqrt(2) and above, which is where the paper's explicit string constructions sit, are
  excluded.
- **Out of sample:** `cosmology/desi-dr2-bao-absolute` (uncounted; the ruler is the row's own sound
  horizon) gives chi2 69 on 13 at slope 1.  The shape evals like the rolling field; the absolute scale
  does not.  The distance ladder is misfitted as in Lambda-CDM (chi2 26.7 on 4).

## What is honest to claim

That the conjecture, read as "c = 1", is not excluded by the background data on this board and fits
them no worse than a cosmological constant; that the data's preferred slope is of order one.  Not
that string theory predicted evolving dark energy: c is not derived, the row fits two numbers in
sample, the field's coupling to matter is assumed away, and the one out-of-sample check it has
fails.

## Not borrowed

Gravity, dynamics and the lorentz pack are out of scope.  Until turn 5 they were general relativity's,
borrowed from status-quo on the assumption that the field does not couple to matter; the conjecture says
nothing about gravity between bodies, and a scalar this light that did couple would be seen in free-fall
experiments, which the paper does not discuss.

Fit: `python3 theories/swampland-quintessence/derivations/fit_cosmology.py`.  Generated files:
`python3 theories/swampland-quintessence/derivations/sync.py`.
