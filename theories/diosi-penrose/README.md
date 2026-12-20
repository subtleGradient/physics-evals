# diosi-penrose

Gravity-related collapse of the wave function, the Diosi-Penrose (DP) model. Sources in
`~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse/`: Donadi et al., *Underground test of gravity-related wave
function collapse*, arXiv:2111.13490 (one of its authors is Diosi), and the review by Bassi et al., arXiv:1204.4325.
Page numbers are of the first PDF unless said otherwise.

## What is claimed

- A superposition of two positions of a body is a superposition of two space-times, which is unstable. It decays in
  tau = hbar / Delta_E, where Delta_E is the gravitational self-energy of the difference of the two mass
  distributions (Eqs. 1-2, p. 5). The mass density must be smeared over a length R0: a free parameter for Diosi; for
  Penrose the spread of the particle's own wave function (p. 5).
- Collapse comes with a Brownian-like diffusion of every constituent of matter, and charged constituents then
  radiate (p. 4). The rate is dGamma/domega = (2/3) G e^2 N^2 N_a / (pi^(3/2) epsilon_0 c^3 R0^3 omega) for photon
  energies of 10 to 1e5 keV (Eq. 4, p. 8), with N the atomic number and N_a the number of atoms.

## What the row does

The five evals of the quantum pack superpose photon polarizations, spin states of trapped atoms, or the two paths
of a single photon. In none do the branches differ in where mass is, so Delta_E = 0 and the model is quantum
theory there. The answers are borrowed from `theories/quantum-theory` (`modules/quantum_foundations.py`) and drawn as
borrowed. The row adds nothing in those cells and is not tested by them.

## Results (run of 2026-12-15, no probes)

The five Bell, GHZ and delayed-choice cells of the quantum pack are quantum theory's (see its row for the verdicts).
The sixth, the radiation test, is the row's own and fails (last section). Everything else is out of
scope: the model changes nothing about gravity, particles or cosmology that the papers here compute.

## The decisive test

Reported from arXiv:2111.13490. When this section was written nothing in it was scored; since session 3 it is an
eval, `quantum/collapse-radiation-gran-sasso` (see the last section).

- Setup: a high-purity germanium detector in a lead and copper shield at the Gran Sasso underground laboratory
  (pp. 9-10).
- Prediction: the number of spontaneous photons in the region of interest is a / R0^3 with a ~ 1.8e-29 m^3 (Eq. 5,
  pp. 14-15).
- Result: **R0 > 0.54e-10 m with probability 0.95** (Eq. 6, p. 15).
- Penrose's parameter-free value for the germanium crystal, from the Debye-Waller factor B = 0.20 A^2, is
  **R0 = 0.05e-10 m** (pp. 16-17). "Therefore, we conclude that Penrose's proposal for a gravity-related collapse of
  the wave function, in the present formulation, is ruled out" (p. 17).
- What survives: Diosi's version with R0 free and larger than the bound, "a parameter whose value is unjustified"
  (p. 17), or a changed collapse dynamics.

This would make a clean eval for the radiation pack (given the detector, its exposure and efficiencies, how many
counts above background between 1 and 3.8 MeV?), with the status quo answering zero and this row answering
a / R0^3. The paper's Supplementary Information has the numbers; the spectrum itself is a figure.

## What is honest to claim, and what is not

- On this board the row is indistinguishable from quantum theory, by the model's own equations.
- The model made one prediction that differed from quantum theory and could be tested with present technology,
  and in its parameter-free form it failed that test. The result is from a paper co-authored by one of the
  model's originators.
- The collapse of a massive superposition itself (a 1e-12 kg mirror in 2 to 13 ms, p. 6) has not been tested.

## The radiation test as an eval (added in session 3 by pk-limits; additive files)

`modules/collapse_radiation.py` and `observables.d/collapse_radiation.yaml` answer
`quantum/collapse-radiation-gran-sasso`: counts between 1000 and 3800 keV beyond the simulated radionuclide
background, 576 − 506 = 70 ± 33 (the target is the count, not the published bound).

- What is adopted and not derived here: the emission rate, Eq. 4 of the paper (p.8), the authors' first-order
  result from the model's master equation. The cell's status is `postulated`.
- What fixes the parameter: Penrose's choice, R0 = √(B/8π²) from the Debye-Waller factor of the crystal, which
  the eval hands over (B = 0.20 Å², so R0 = 0.0503 × 10⁻¹⁰ m). Nothing is fitted.
- The answer: 1.38 × 10⁵ counts. FAIL at about 4200 σ (run of 2026-12-16, no probes). The status quo answers zero
  and passes at 2.1 σ, low because the simulated background is incomplete (the eval's `theory_laden`).
- Diosi's version, with R0 free, predicts no number here. It is bounded by these data (R0 > 0.54 × 10⁻¹⁰ m in
  the paper), not tested by them, and this row does not answer for it.
- One R0 is used for all materials of the apparatus, as in the paper. The shield is warmer than the crystal;
  a wider nuclear spread there lowers the rate as 1/R0³, by a factor the paper does not give. Closing a gap of
  three orders of magnitude in the count would need R0 ten times larger throughout.

The row's `claims` block lists this prediction under `untested_predictions` with the word TESTED; that entry was
written before the eval existed and is left as it is.
