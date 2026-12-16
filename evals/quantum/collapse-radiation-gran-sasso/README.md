# quantum/collapse-radiation-gran-sasso

**What is asked.** A shielded germanium detector under the Gran Sasso mountain counted photons between 1000 and
3800 keV for about 62 days. How many counts are there beyond the simulated contribution of the measured
radioactivity of its materials? A theory is told how sensitive the apparatus is to an emission rate of the form
κ Z²/E per atom, and the Debye-Waller factor of the crystal. Observable
`collapse.spontaneous_radiation_counts`; one case, one number.

**Why these data.** Models in which the wave function collapses by itself add noise to the motion of every
particle, and charged particles that are shaken radiate. The Diosi-Penrose model ties the collapse to gravity
and, in Penrose's version, has no free parameter: the smearing length R0 of the mass density is the spread of
the nuclear wave function, which for a crystal follows from its Debye-Waller factor. The experiment (Donadi,
Piscicchia, Curceanu, Diosi, Laubenstein and Bassi, arXiv:2111.13490, in
`~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse/`) was built to test that. The typed numbers are in
[data/gran-sasso-collapse-radiation/donadi2021.yaml](../../../data/gran-sasso-collapse-radiation/donadi2021.yaml).

## The datum is a limit. How it is scored

The published result is one-sided: R0 > 0.54 × 10⁻¹⁰ m with probability 0.95. That is not scored. What was
measured:

| | counts in 1000-3800 keV | where |
|---|---|---|
| measured, z_c | 576 | p.13 |
| simulated background of known radionuclides, z_b | 506 | p.13, SI Eq. 34 |
| target, z_c − z_b | 70 | |
| sigma, √(576 + 506) | 32.9 | the paper's Poisson statistics for both |

The error model was put to the independent reviewer (audit-evals-a) before any theory was run. He ruled for
the Poisson error alone and the default pass rule (3 σ), and refused the alternative the builder proposed (an
added systematic of 12% of the measured counts for unsimulated background), because the paper's "88%
agreement" is 506/576 and such a floor would be the excess itself.

**How to read a verdict here.** The simulated background is a lower bound: the authors say the simulation
lacks residual cosmic rays and the bremsstrahlung of ²¹⁰Pb in the lead shield (p.12). So 70 ± 33 is an upper
bound on new radiation, dressed as a measurement because the harness scores two-sided. Three consequences:

- The answer "zero" sits 2.1 σ low. That is the unsimulated background, not a signal; the authors claim none.
- An answer near 70 gets a better closeness than zero. That is an artefact. A model with a free parameter that
  lands there has fitted one number.
- The eval separates "no new radiation" from "more than about 170 counts" and nothing finer.

**The input.** The paper prints the expected signal as a/R0³ with a = 1.756 × 10⁻²⁹ m³ (SI Eq. 31) for the rate of
its Eq. 4, dΓ/dE = β Z²/(R0³E) per atom with β = 2Ge²/(3π^(3/2) ε₀c³). Dividing a by β (8.598 × 10⁻⁶⁴ m³/s with
CODATA 2022) leaves the apparatus: 2.042 × 10³⁴ s, the sum over materials of Z² × atoms × live time × ∫(efficiency/E)dE.

**Check of the reduction (not used for scoring).** The paper's last step, a/R0³ + 508 < 617, gives
R0 > 0.544 × 10⁻¹⁰ m from the typed numbers; the paper prints 0.54 × 10⁻¹⁰ m.

## What is theory-laden

Listed in `eval.yaml`. Beyond the background: the sensitivity contains a simulation of detection efficiencies
(published as a figure) and three assumptions of the model under test (a 1/E spectrum, the protons of a nucleus
emitting in phase, electrons neglected). A collapse model with another spectrum cannot be scored with this input.

## Who is favoured, and who answers

Quantum theory without collapse is favoured by this eval existing. `status-quo` answers zero. `diosi-penrose`
answers with the paper's Eq. 4 and Penrose's R0 from the Debye-Waller factor, about 1.4 × 10⁵ counts; its failure
was known to the builder and the row is named under `selected_for`. Diosi's version with R0 free predicts
nothing until R0 is given, and is bounded, not tested, by these data. Two rows added after the eval was
committed: `csl` (white-noise CSL with the standard collapse rate) answers 0.01 counts and is not told apart
from zero; `csl-adler` (the rate Adler proposed in 2007, nine orders of magnitude higher) answers 9 × 10⁶
counts and fails. Both are named under `selected_for`.

## Known weaknesses

- One number; no holdout; the spectrum itself is a figure.
- The two-sided score of a one-sided datum, as said above.
- The eval is filed under one sector, quantum: the answer zero follows from unitary quantum mechanics alone. The
  model tested needs G, e and a quantum spread in one formula, so its FAIL is the failure of one attempt to join
  gravity to quantum theory; a pass by a theory that answers zero is not a two-sector calculation.
- Continuous spontaneous localization (CSL) also predicts a 1/E spectrum. The review on this machine
  (arXiv:1204.4325, Eq. 225) prints the rate for a free charge only, and prints it without the factor 1/r_C²
  that dimensions require. The rows `csl` and `csl-adler` apply it to nuclei as single charges Ze, which is
  what this eval's input assumes; that application is ours and their cells are flagged `implied`.
