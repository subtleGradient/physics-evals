# lorentz/time-dilation-ives-stilwell

**Question.** An ion has two transitions with frequencies ν₁ and ν₂ when at rest. It moves fast
along a straight line. A laser running *with* the ions is resonant with the first transition at the
laboratory frequency ν_p. At what laboratory frequency ν_a is a laser running *against* the same
ions resonant with the second transition?

**Why this one is not a null.** The other kinematic evals of this pack ask for an effect that
relativity says is absent. This one asks for a frequency, 384 225 535 MHz, that every theory has
to compute from its own Doppler law and its own statement about moving clocks. The ion speed is
not given: the first resonance fixes it, the second tests the clock.

| theory | reasoning | ν_a (MHz) |
|---|---|---|
| special relativity | ν_rest = ν_lab γ(1 ∓ β); the product ν_a ν_p = ν₁ν₂ for any β | 384 225 533.85 |
| Lorentz ether | same Doppler shift of a wave in the ether, clock slowed by √(1−β²) | 384 225 533.85 |
| no time dilation | ν_rest = ν_lab (1 ∓ β) | 421 369 559.05 |
| measured | | 384 225 534.98 ± 1.77 |

## Data

⁷Li⁺ ions at β = 0.338 in the storage ring ESR (Botermann et al., arXiv:1409.7951), Table I: the
two rest frequencies (±0.43 MHz each, from earlier experiments on slow ions), the parallel laser
(777 210 326.98 ± 1.25 MHz) and the antiparallel laser at resonance (384 225 534.98 ± 1.6 MHz).

The error of the comparison is the error of ν_a plus the errors of the three inputs propagated
through ν₁ν₂/ν_p, in quadrature: 1.77 MHz, 4.6 × 10⁻⁹. This is the paper's own combination: it
gives ε = √(ν_aν_p/ν₁ν₂) − 1 = (1.5 ± 2.3) × 10⁻⁹, which `check_reductions.py` reproduces from
the four typed frequencies.

## Scores (2026-12-15)

| theory | verdict | closeness | chi2/dof | answered | flags |
|---|---|---|---|---|---|
| status-quo | PASS | 100.0% | 0.411/1 | 1/1 |  |
| ether-lorentz | PASS | 100.0% | 0.411/1 | 1/1 |  |
| newton | FAIL | 0.0% | 4.42e+14/1 | 1/1 |  |
| ether-rigid | FAIL | 0.0% | 4.42e+14/1 | 1/1 |  |
| asymmetric-tensor | PASS | 100.0% | 0.411/1 | 1/1 |  |

The jitter probe scales each input by 0.1%: special relativity responds with elasticities
(1, 1, −1), the classical law with (0.54, 1, −0.54). `asymmetric-tensor` passes with the
manuscripts' time-dilation factor √(1 − v²/c²) inserted into the experiment's resonance condition;
the manuscripts give no Doppler law of their own, and the manifest says so.

## Known weaknesses

- **One measurement, one speed.** The velocity dependence of time dilation (the Kennedy–Thorndike
  side of the kinematics, and the older storage-ring points at β = 0.03 and 0.064) needs tables
  that are not on this machine.
- **The laboratory is taken to be at rest** in whatever frame the theory needs. For a medium
  theory the Earth's 370 km/s would change the classical answer by a few 10⁻⁴: irrelevant to
  a 10% failure, relevant if a theory ever came that close.
- **Error propagation assumes the relativistic sensitivities** (1, 1, −1) of the answer to the
  inputs; a theory with other sensitivities is scored with the same error.
- The largest systematic (1.0 MHz per laser) is a modelled Gouy-phase shift of Gaussian beams.
