# causal-sets

Causal set theory, scored on the one number it claims to have predicted before the measurement: the size of the
cosmological constant. Sources: `~/Uploads/04a_arxiv-quantum-gravity-programs/causal-sets/` (the 2002 paper
"Everpresent Λ", the 2018 test paper, and Surya's 2019 review).

## What is claimed

Space-time is a discrete partial order ("order + number = geometry"): the order gives the causal structure, the
number of elements gives the volume, one element per Planck four-volume. Three consequences are drawn in the
sources:

1. **Local Lorentz invariance survives discreteness**, because a Poisson sprinkling picks no frame (review,
   Sec. 3.2; "an important prediction of CST is local Lorentz invariance", p.23).
2. **The cosmological constant fluctuates about zero with magnitude 1/√V** in Planck units, V being the
   four-volume of the universe, so that it is of the order of the critical density at every epoch (2002 paper,
   Eqs. 1–2; review, Eqs. 92–95). The argument dates from 1987–1991, before the acceleration was observed.
3. The mean about which it fluctuates is **assumed** to be zero; the review says the reason "may well lie in the
   full and as yet unknown quantum dynamics" (p.69).

## What is computed here

`modules/everpresent_lambda.py` evaluates the estimate with its units: one quantum of action per element
(review, Eq. 99) and the four-volume of the past light cone (2002 paper, Eq. 3) for a matter-dominated expansion,
which is 0.0339 (c/H₀)⁴. The density of dark energy is then a Gaussian random number with mean zero and standard
deviation 45 times the critical density. Asked for a magnitude, the row returns the mean magnitude, 36 times the
critical density, with the spread of the distribution (27) as its stated uncertainty.

| eval | answer | target | verdict |
|---|---|---|---|
| cosmology/cosmological-constant-magnitude (preview, not counted) | 3.1 × 10⁻²⁵ kg/m³ | 5.84 × 10⁻²⁷ kg/m³ | FAIL on the measurement's error (53 times too large); 1.3 sigma inside the row's own predicted spread; closeness 38% |

## What is honest to claim

- **The order of magnitude, on a scale of 120 decades, before the measurement.** The review prints the estimate as
  10⁻¹²⁰ in Planck units against an observed 2.888 × 10⁻¹²² (p.68). With the coefficient written out as above it
  is a factor of 50 high. No other row on the board says anything about this number.
- **Not the value.** The coefficient is not fixed by the argument. The simulations that were compared with data
  need a coefficient between 0.01 and 0.02 "to be consistent with astrophysical observations" (review, p.70; the
  2002 paper uses 0.01 and 0.02). With those this module gives a typical magnitude of 0.4 to 0.7 of the critical
  density, against the observed 0.68. That agreement was tuned after the measurement and is not the row's answer.
- **Not the sign**, which is random, and **not the mean**, which is assumed.
- **A known problem the eval does not see.** A cosmological term that fluctuates in time should also fluctuate
  from place to place, and the review says such fluctuations across the microwave sky are "strongly constrained"
  (p.70). The 2018 test paper fits a phenomenological model with two more parameters to CMB and BAO data and finds
  a fit as good as ΛCDM's (χ² of 11335.2 against 11334.6, its Table 1, p.9); it also needs a particular realisation of
  a random history, chosen by the fit, and nothing here scores it.
- The cell is `stated: false`: the sources print an order of magnitude, and the number with its coefficient is
  our evaluation.

## What is borrowed, and which treatment the row got

- **Lorentz pack: borrowed from the status quo and flagged** (four observables of special relativity). The source
  says the continuum approximation is locally Lorentz invariant, so by the rule applied to every row the answers
  are special relativity's, drawn as the status quo's. In particular the row answers zero on
  `lorentz/vacuum-dispersion-grb`, unlike `lqg-linear-dispersion`.
- **Foundations evals of the quantum pack: borrowed and flagged.** The programme does not dispute the quantum
  mechanics of matter. Its own quantum dynamics is unfinished (review, p.5), so nothing there is derived from a
  causal set.
- **General relativity: not borrowed; the gravity, dynamics and cosmology packs are out of scope.** No classical
  limit of a causal-set dynamics has been derived, and the one cosmological model the programme has (a
  fluctuating Λ in the Friedmann equation) violates Einstein's equations by construction (review, p.69). Borrowing
  general relativity's cells would claim more than the sources do.

## Stances and what the theory invokes

See `theory.yaml`; each entry cites a page.

## References

See `theory.yaml`. Pages are pages of the PDF files.
