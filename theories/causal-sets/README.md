# causal-sets

Causal set theory as stated in the three papers of
`~/Uploads/04a_arxiv-quantum-gravity-programs/causal-sets/`.

## What is claimed, with pages

| claim | where | how it is scored |
|---|---|---|
| Spacetime is a locally finite partial order; order gives causal structure, number gives volume | Surya 1903.11544 p.1 | not scored (kinematics) |
| Discreteness does not violate local Lorentz invariance | Surya p.1, p.3 (theorem of Bombelli, Henson and Sorkin) | not scored: the lorentz pack would repeat special relativity's answers, which the causal set does not compute (out of scope) |
| The continuum approximation of a manifold-like causal set is a spacetime obeying general relativity | a conjecture: the Hauptvermutung has "no complete proof" (Surya p.25) | not scored: the gravity and dynamics packs would be general relativity's answers taken on a conjecture (out of scope; row `general-relativity`) |
| Lambda fluctuates about zero with size 1/sqrt(V), of order H^2 today and at every epoch | Ahmed et al. astro-ph/0209274 Eqs. 1-2, p.3; Zwane et al. 1703.06265 Eq. 2.4 (printed p.3, PDF p.4) | `cosmology/dark-energy-density`, the row's one own cell |

## The one own cell

`modules/everpresent_lambda.py`.  Lambda ~ H^2 in units 8 pi G = hbar = c = 1, read literally: a
zero-mean Gaussian vacuum density of standard deviation H0^2/(8 pi G), one third of the critical
density.  The eval asks for the magnitude; the answer is the median of the absolute value with the
68% range of its logarithm (0.42 dex) as the theory's own uncertainty.

Result of the last run (2026-12-15 PST, `./pe run -t causal-sets -e cosmology/dark-energy-density`):

- strict verdict **FAIL**, 41.7 sigma: the answer is 0.23 of the critical density, the measurement
  0.685 +- 2.7%.  An order-of-magnitude argument is not a 3% prediction.
- with the theory's stated spread, **PASS** at 1.1 sigma, with vagueness 44%: of the 11.7 bits the
  measurement offers on a 133-decade prior, the stated spread declines to predict 5.2.
- closeness 54%.

What is honest to say: the argument lands within half a decade of a number that the zero-point
estimate misses by 120 decades, using no fitted input.  What is not: that it predicts Omega_Lambda.
The sign is not predicted (half the realizations are negative), the mean is assumed to be zero
"for reasons still to be understood" (Ahmed p.3), and the coefficient is not fixed.  The implementer
knew the measured value; the eval names this row under `selected_for`.

## What was not reproduced

The authors' simulation (Ahmed Eqs. 3-6).  There V is the four-volume of the past light cone and the
random walk has an amplitude alpha restricted to 0.01-0.02.  A closed-form estimate made here for a
matter-dominated light cone, V = (3 pi/55) t0^4 = 0.034 H0^-4, gives a standard deviation of
Omega_Lambda of 1.8 alpha, that is 0.04 at alpha = 0.02, while the paper reports fluctuations
"with an amplitude of order 0.5" for that alpha (p.5).  The difference was not resolved in the time
available, so the row uses the printed order-of-magnitude relation and not the simulation.  One
candidate: if the number of elements is counted with the Planck length built from G rather than
from 8 pi G, the estimate grows by 8 pi to 45 alpha, that is 0.45 to 0.9 for alpha = 0.01 to 0.02,
which would match; the papers' stated units (8 pi G = 1) do not say this, and it was not checked
against their code.  Had the row used that amplitude, its median answer would be 0.3 to 0.6 of the
critical density instead of 0.23: the same pair of verdicts.

The other order-of-magnitude row on this eval, superfluid-vacuum, is scored the same way (strict,
then within a stated spread).  Its spread is our reading of the words "of order"; this row's is the
distribution the authors postulate.

## Lorentz invariance, gravitational waves, entanglement

- Lorentz invariance: exact in the continuum approximation, by a theorem; this is the point on which
  the programme differs from lattice-like discreteness.  No vacuum dispersion.
- Gravitational waves: those of general relativity, if the continuum approximation holds (not computed; out of scope).
- Entanglement: real.  Entanglement entropy of a scalar field on a causal set has been computed; it
  follows a volume law unless truncated (Surya pp.50-51).  No statement about Bell tests differs from
  quantum theory's; the quantum pack is out of scope because the matter sector is not derived.

## Out of scope

The rest of the cosmology pack: a history of Lambda exists only per realization, and the authors fit
realizations with the random seed as a parameter (Zwane et al., PDF p.8).  Atoms, nuclei, particles.

Generated files: `python3 theories/causal-sets/derivations/sync.py`.
