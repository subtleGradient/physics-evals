# cosmology/cosmological-constant-magnitude (a preview, not counted)

**Question.** Given how fast the universe expands today, how dense is the energy of empty space that accelerates
the expansion? The answer is a mass density in kg/m³. A theory whose density can have either sign gives its
typical magnitude.

**Why this eval.** The size of the cosmological constant is the best-known number that no established theory
predicts. One programme on the upload list claims an order-of-magnitude prediction made before the acceleration
was observed: in causal-set theory the number of spacetime elements and the spacetime volume are conjugate to the
cosmological constant, the number fluctuates like a Poisson variable, and the constant therefore fluctuates
about zero with a size of one over the square root of the four-volume of the universe in Planck units, which is
of the order of the critical density at every epoch (Ahmed, Dodelson, Greene and Sorkin, astro-ph/0209274,
Eqs. 1 and 2, citing Sorkin's argument of about 1990). The eval gives that claim a cell and says plainly what the
cell can and cannot show.

**Data.** The target is Ω_Λ × 3H₀²/(8πG) = 5.84 × 10⁻²⁷ kg/m³ with Ω_Λ = 0.6847 ± 0.0073 and
H₀ = 67.36 ± 0.54 km/s/Mpc from the base ΛCDM fit of Planck 2018 (arXiv:1807.06209, Table 2, page 16; typed in
`data/qg-programmes/dark_energy_density.yaml`, checked by `check_typed_numbers.py` in that directory). The
theory is told H₀.

**Error model (written before any theory was run).** The relative errors of Ω_Λ and of H₀² are added linearly:
2.7%. The target is a fitted parameter of one model, not a measured density, and the distance ladder's H₀ would
move it by 17%. None of this matters for what the eval is for: the prior spans 160 decades (10⁻⁶⁰ to 10¹⁰⁰ kg/m³,
from far below the observed value to above the Planck density), and the informative figure is the closeness on
that logarithmic scale, which ignores any uncertainty a theory states (see the last weakness below for how to read it).

**Why it is not counted.** The target comes from the Planck spectra that the counted cosmology evals already
use; the eval was written for one row (`selected_for: [causal-sets]`); and an order-of-magnitude claim with a
free coefficient of order one cannot fail a Gaussian verdict in any useful sense. It is on the board so that the
claim is visible next to what it costs.

**What is deliberately absent.** The estimate that the vacuum energy of quantum fields cut off at the Planck
scale gives a density some 120 orders of magnitude too large (the source paper says "one hundred and twenty
orders of magnitude", p. 1) is not a row. No programme on the board stands behind it as a prediction, and a row
built only to fail would be a straw man. The status quo is out of scope: Λ is a fitted parameter of ΛCDM.

**A printed value that is not a row's answer.** A collaborator's manuscript (asymmetric-tensor; Cheat Sheet lines
4515-4530, Preprint line 687, as reported by the reviewer) prints Λ = 2/R_h0², which is Ω_Λ = 2/3. On this target
that is 2.6% low: 0.99 sigma with the eval's error (2.7%, which includes the error of H₀), and 2.5 sigma against
the Planck error of Ω_Λ alone (0.6667 against 0.6847 ± 0.0073). His row is frozen and does not answer evals added
after the first session, and the fork abstains here because its distance law has no cosmological term. This is not
counted and is not a pass of any row.

**Who is favoured by this eval existing.** The causal-set programme. Nobody else on the board answers, unless a
row derives the density from the expansion rate.

**Scores (2026-12-15, after the answers were committed).**

| theory | answer | verdict |
|---|---|---|
| causal-sets | 3.1 × 10⁻²⁵ kg/m³, 53 times the target (mean magnitude of a distribution whose spread is 27 critical densities) | FAIL on the measurement's error; 1.3 sigma inside its own stated spread; closeness 38% |
| status-quo | declines: a fitted parameter | out of scope |
| string-theory, loop-quantum-gravity, asymptotic-safety, string-swampland, causal-dynamical-triangulations, conformal-cyclic-cosmology, e8-lisi | decline, each with its reason (an input, vacuum-dependent, or a printed relation its author does not evaluate) | out of scope |

**Known weaknesses.**

- One number, known to the eval's author and to everyone else since 1998.
- The input H₀ carries the 120 orders of magnitude. A theory that says "the density of empty space is of the
  order of the critical density" has explained why the density is comparable to that of matter today, not why
  the universe is as old and large as it is.
- The sign is not asked.
- A coefficient of order one in front of an order-of-magnitude argument is a knob.
- The closeness figure counts the bits of the measurement that an answer matches (about 14 here: 160 decades of
  prior against a 2.7% error). An answer within a factor of 50 matches about 6 of them and scores near 40%; the
  figure is not a percentage of the decades.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught as lookup-like. Mutation detected.
Provenance verified.
