# lorentz/vacuum-dispersion-lhaaso

**Question.** The same as `lorentz/vacuum-dispersion-grb`: do photons of higher energy arrive later (or
earlier) than photons of lower energy that left a distant source with them, and by how much per GeV and
per GeV²? Asked of a different burst with a different instrument at energies a thousand times higher.

**Why it is here.** Several approaches to quantum gravity have suggested that the vacuum disperses light
at first order in E/E_Planck (Amelino-Camelia et al. 1998, arXiv:astro-ph/9712103, is in the same upload
folder as the source of the idea; the row `lqg-linear-dispersion` is that claim). The afterglow of
GRB 221009A, seen by LHAASO with more than 64,000 photons between 0.2 and 7 TeV, is the newest test
(`~/Uploads/03a_…/lorentz-violating-qg/crit__2402.06009.pdf`).

**Data** (typed in `data/modified-gravity-tests/lhaaso_grb221009a.yaml`; Table I, PDF p.6; the page image
was read to assign the columns):

| parameter | best fit | 95% interval | meaning |
|---|---|---|---|
| η₁ | 0.003 | −0.11 to 0.12 | s E_Pl / E_QG,1 (linear) |
| η₂ | 0.01 | −0.31 to 0.32 | 10⁻¹⁵ s E_Pl² / E_QG,2² (quadratic) |

These are the maximum-likelihood (MINOS) columns, the ones behind the paper's headline limits
(E_QG,1 > 1.0 × 10²⁰ GeV). They are converted to lag coefficients with the paper's Eq. (3); redshift 0.151,
H₀ = 67.36 km/s/Mpc, Ω_m = 0.315, E_Pl = 1.22 × 10¹⁹ GeV, all as printed.

**Error model (fixed before any theory was run).** The published best fit with σ = half the published 95%
interval / 1.96: a measured value with its published error. PASS for p ≥ 0.0027.

**Counted?** Yes as written. The burst, the instrument and the energy range are not those of
`lorentz/vacuum-dispersion-grb`. The rows named under `selected_for` are flagged: the eval was added
knowing that a Lorentz-invariant vacuum passes and that a linear Planck-scale effect of unit strength is
17 standard deviations away.

**Who is favoured by this eval existing.** Every theory with an exactly Lorentz-invariant vacuum answers
zero and passes without work. For the 27 rows that answer zero, this cell repeats their cell on
`lorentz/vacuum-dispersion-grb`; only `lqg-linear-dispersion` and `superfluid-vacuum-logarithmic`, which
predict a dispersion, can differ between the two evals.

**Weaknesses.** One burst. The intrinsic emission is modelled as achromatic apart from a fitted spectral
evolution, so a real lag at the source would be read as propagation (the same weakness as every
time-of-flight test, and the reason the Fermi eval uses the limits that allow for source effects). The two
outputs come from the same photons. A constant zero does not respond to the inputs; three other redshifts
are asked and not scored.
