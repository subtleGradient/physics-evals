# gravity/gravitational-redshift

**Question.** Two identical clocks are at rest at different distances from a spherical mass and compare
their rates by exchanging signals. By what fraction does the upper clock run faster?

    fractional_frequency_shift = ν_upper/ν_lower − 1

**Why it is here.** It is the one classical test that does not probe the field equations at all: any
theory in which clocks read the proper time of a metric with the Newtonian limit passes it. It is in
the pack to catch theories in which gravity does not act on clocks (absolute time), and to make visible
that passing it says nothing about the rest. Nordström's theory, which bends no light, passes.

## Data

| case | experiment | published | radii (km) | target |
|---|---|---|---|---|
| `galileo-delva2018` | Galileo GSAT-0201/0202, 1008 days | α = (0.19 ± 2.48) × 10⁻⁵ | 23 522 → 32 616 | 5.25737 × 10⁻¹¹ (± 3.5 × 10⁻⁵) |
| `galileo-herrmann2018` | the same satellites, another analysis | α_rs = (4.5 ± 3.1) × 10⁻⁵ | 23 578 → 32 560 | 5.18926 × 10⁻¹¹ (± 4.4 × 10⁻⁵) |
| `gravity-probe-a-1976` | hydrogen maser on a rocket | \|α\| ≤ 1.4 × 10⁻⁴ | 6 378 → 16 378 | 4.24562 × 10⁻¹⁰ (± 1.4 × 10⁻⁴) |

α is the fitted multiplier in z = (1 + α) ΔU/c² (Delva et al., Eq. 1); the target is that formula for the
two radii times the fitted multiplier. What the data reduction assumed is listed in
[eval.yaml](eval.yaml); the three points a referee would raise:

1. **The clocks moved.** On an eccentric orbit the special-relativistic slowing varies in step with the
   potential and is equally large. Both groups remove it using velocities from an orbit determination
   that does not use the clocks, and quote α for the gravitational part. The question is about static
   clocks because that is what remains.
2. **Two analyses are one experiment.** The two Galileo results come from the same satellites and mostly
   the same data; they differ by 1.1σ of their combined error. Their correlation is unpublished. Both are
   kept with errors multiplied by √2, so that the pair weighs as one measurement.
3. **Gravity Probe A has no central value here.** Three sources on this machine quote it three ways
   (|α| < 2 × 10⁻⁴, ≤ 1.4 × 10⁻⁴, "within 7 × 10⁻⁵"); none prints the measured value. The case is
   α = 0 ± 1.4 × 10⁻⁴: general relativity's number with an error bar. It can fail a theory; it cannot
   fail general relativity. It is kept because it spans a different range of radii (from the ground).

The Galileo radii are nominal: eccentricity as printed (0.162 and 0.16), period "around 13 hours",
Kepler's law. For a 1/r potential the ratio of prediction to target does not depend on them.

Four other pairs of radii are asked and not scored, among them 22.5 m on the ground (the Pound–Rebka
height) and 12 km to 100 km around a solar mass, where the metric theories here give different answers.

## Scores (2026-12-15)

| theory | verdict | why |
|---|---|---|
| newton | FAIL (0) | absolute time |
| nordstrom | PASS (χ²/dof 0.35) | clocks read the proper time of φ²η; same first order |
| asymmetric-tensor | PASS (0.35) | dτ = αs dt and 1 + z = (1 − r_c/r)^(−1/2), as printed in the manuscripts |
| asymmetric-tensor-isotropic | PASS (0.35) | the same |
| status-quo | PASS (0.35) | √(g_tt(upper)/g_tt(lower)) − 1 |

All four passing theories give the same eleven digits. The −1.0σ on the second case is that analysis's
own +1.5σ offset from α = 0 after the √2.

## Known weaknesses

- Does not discriminate between metric theories, by construction of the physics.
- Targets are the first-order formula times fitted multipliers; the Gravity Probe A centre is assumed.
- A theory that violates local position invariance differently for different clocks (hydrogen masers
  here) would need the null-redshift experiments, which are not in this pack.
