# string-swampland

The de Sitter swampland conjecture, put against the distance data of this board. A variant of
[string-theory](../string-theory/README.md); the source is arXiv:1806.08362 in
`~/Uploads/04b_arxiv-quantum-gravity-programs/string-m-theory/`.

## What is claimed

Obied, Ooguri, Spodyneiko and Vafa conjecture that every scalar potential of a consistent theory of quantum
gravity satisfies |∇V| ≥ c·V with c of order one in Planck units (Eq. 1.1). A positive cosmological constant has
zero slope and is forbidden; the dark energy has to be a field that is still rolling, and for an exponential
potential of slope λ its equation of state tends to w = −1 + λ²/3 (Eq. 1.3). The paper does not fix c. It says
that data require c ≲ 0.6 (p.3, from its ref. 36, in 2018), and it derives one value for our world: under the null
energy condition, for four large dimensions out of ten and an internal space of non-positive average curvature,
|∇V|/V ≥ λ_NEC = √(3/2) ≈ 1.2 (Eq. 2.14). It adds that this "is still too strong an assumption" (p.11 of the
PDF), because 1.2 is above 0.6.

## What is computed here

`modules/cosmology.py` solves the field equation of one canonical scalar with V = V₀ exp(−λφ) in a flat
universe with matter and radiation, starting from a frozen field at redshift 1000 and shooting for flatness
today, and hands the resulting expansion history to the same distance routines every cosmology row uses. The row
has λ = √(3/2), the paper's own number at its boundary (the gentlest potential that bound allows). Ω_m and H₀ are
fitted to the counted cosmology evals by the pack's rule (`derivations/fit_cosmology.py`; output in
`fit_cosmology.out`): Ω_m = 0.28, H₀ = 67.68 km/s/Mpc, and the field's equation of state today is w = −0.75.

## Scores of the row (λ = √(3/2))

| eval | χ² / dof | flat ΛCDM (status-quo) | verdict |
|---|---|---|---|
| cosmology/desi-dr2-bao | 23.1 / 12 | 10.3 / 12 | PASS (2.2 sigma) |
| cosmology/pantheonplus-nodes | 31.7 / 19 | 31.1 / 19 | PASS (2.1 sigma) |
| cosmology/des-dovekie-nodes | 18.7 / 19 | 21.7 / 19 | PASS |
| cosmology/cosmic-chronometers | 6.9 / 15 | 6.3 / 15 | PASS |
| cosmology/planck2018-acoustic-scale | 0.1 / 1 | 0.05 / 1 | PASS (fitted) |
| cosmology/shoes-distance-ladder | 31.6 / 4 | 23.8 / 4 | TENSION (4.7 sigma; ΛCDM 3.9) |
| cosmology/desi-dr2-bao-absolute (not counted) | 150.3 / 13 | 10.4 / 13 | FAIL (10.4 sigma) |
| cosmology/des-sn5yr-nodes (not counted) | 21.8 / 19 | 35.4 / 19 | PASS |

Eval by eval the counted cells pass: each compilation alone cannot tell a field with w = −0.75 from a constant
once Ω_m and H₀ are refitted. Jointly they can. The six counted evals together give χ² = 136.8 against 118.0 for
flat ΛCDM with the same two fitted numbers: **18.8 worse, about 4.3 standard deviations**, and the uncounted BAO
eval that keeps the absolute sound horizon fails outright. The supernova compilations prefer the rolling field;
the BAO distances and the CMB acoustic angle do not tolerate this much of it.

## This board's limit on c (not a row)

The same script refits Ω_m and H₀ at other slopes:

| slope λ = c | 0 (ΛCDM) | 0.2 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 | 1.1 | √(3/2) | 1.4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w today | −1 | −0.994 | −0.975 | −0.961 | −0.943 | −0.922 | −0.898 | −0.870 | −0.837 | −0.801 | −0.751 | −0.669 |
| χ² (six counted evals) | 117.97 | 117.08 | 114.72 | 113.27 | 111.91 | 110.93 | 110.76 | 111.95 | 115.29 | 121.83 | 136.76 | 178.24 |
| χ² − χ²(ΛCDM) | 0 | −0.9 | −3.3 | −4.7 | −6.1 | −7.0 | −7.2 | −6.0 | −2.7 | +3.9 | +18.8 | +60.3 |

- The minimum is near c = 0.77 (`derivations/slope_interval.py`), 7.3 below flat ΛCDM for one more number: a cosmological constant is disfavoured at
  about 2.7 standard deviations by these data, read this way. This is the same feature the row
  [w0wa-cdm](../w0wa-cdm/README.md) finds with two extra numbers (8.0), and the one DESI reported; a thawing field
  with one parameter captures nearly all of it.
- The interval with χ² within 3.84 of the minimum is 0.41 < c < 0.98 (within 1: 0.62 to 0.89).
- The paper's derived value √(3/2) is 26 above the minimum (5 standard deviations) and 18.8 above ΛCDM.
- The paper's quoted limit, c ≲ 0.6, dates from 2018; on today's data c = 0.6 is inside the preferred range, not
  at its edge.

**What this does and does not show.** It is an in-sample fit of compressed distance data that share calibration
systematics, with the distance ladder (which no model here fits) included by the pack's rule; the preference for
c > 0 comes mainly from the supernova compilations. It does not confirm the conjecture: any thawing dark energy
would do the same, and a conjecture that says "c of order one" without fixing c is compatible with every slope in
the table. It does show that the one number the paper derives is excluded, as its authors said, and that the
conjecture's forbidden case (c = 0) is not what these data prefer.

## What is borrowed, and which treatment the row got

Only the cosmology pack is answered, by the row's own expansion history (general relativity's Friedmann equation
with the field as source; the distance routines are the shared `sdk/python/pe_cosmology.py`). The gravity,
Lorentz and quantum cells of string theory are on the row [string-theory](../string-theory/README.md), borrowed
there, and are not repeated here. The cells are `stated: false`: the paper prints the bound and the equation of
state, not distances.

## References

See `theory.yaml`. Pages are pages of the PDF (one more than the printed page numbers).
