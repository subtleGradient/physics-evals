# gravity/cassini-shapiro-delay

**Question.** Two static stations on opposite sides of a spherical mass exchange a light signal, there
and back. When the line of sight moves in from a far impact parameter to a near one, by how much does
the round-trip time grow beyond what Euclidean geometry gives for the same stations and rays?

    delay_change_us = [T(near) − E(near)] − [T(far) − E(far)],    E = 2[√(R1² − b²) + √(R2² − b²)]/c

**Why it is here.** It is the most precise test of how a static mass affects light: 2.3 parts in 10⁵.
It measures the sum of two things, the slowing of clocks and the stretching of space along the ray,
which the redshift alone cannot separate. A theory with no space curvature gets half; a Newtonian
corpuscle speeds up near the Sun and gets minus a half; a conformally flat theory gets nothing.

## Data

One number from Will's review (arXiv:1403.7377, p.43): γ − 1 = (2.1 ± 2.3) × 10⁻⁵ from Doppler tracking of
Cassini through the superior conjunction of 2002, spacecraft at 8.43 au, closest approach 1.6 solar radii.

**It is not a measured delay.** The experiment recorded the rate of change of the round-trip time and
fitted the coefficient (1+γ) of the logarithm in the first-order formula, inside an orbit determination.
As Will puts it, "one does not have access to a 'Newtonian' signal against which to compare"; only the
variation with geometry is observable. The eval asks for that variation between two impact parameters:

| | |
|---|---|
| near geometry | b = 1.6 R☉ (from the review) |
| far geometry | b = 16 R☉ (ours) |
| stations | 1 au (ours, nominal) and 8.43 au (from the review) |
| first-order formula, 8GM/c³ · ln(b_far/b_near) | 90.7309 μs |
| × fitted (1+γ)/2 = 1 + (1.05 ± 1.15) × 10⁻⁵ | **90.7319 ± 0.0011 μs** |

The error includes 3 × 10⁻⁶ for the difference between the first-order formula and an exact calculation
(next section).

## The convention is part of the question

Splitting a light time into "Euclidean" and "excess" requires saying where the stations are. The
question says it with quantities that do not depend on coordinates: the **areal radius** of each station
(circumference/2π) and the **impact parameter** of each ray. With that convention

- a post-Newtonian metric with parameter γ gives [(1+γ)/2 + 1.5 × 10⁻⁴ (γ − 1)] times the formula for
  this geometry (checked with `pe_geodesics` for γ = 0, ½, 1, 2). For the measured γ, within 2 × 10⁻⁵ of 1,
  the second term is below 10⁻⁸ and the target is unaffected; a theory far from γ = 1 is shifted by a few
  parts in 10⁴ of its own answer, which changes no verdict;
- the exact Schwarzschild value is 90.73112 μs, 2.4 × 10⁻⁶ above the formula (second-order terms);
- the isotropic matrix of the Asymmetric Tensor Preprint (`theories/asymmetric-tensor-isotropic`) gives
  90.73128 μs, 4.3 × 10⁻⁶ above.

In the convention of orbit-determination programs (isotropic coordinates, straight chord between the
stations, delay 2(1+γ)GM/c³ · ln[(r1+r2+r12)/(r1+r2−r12)]) the same physics is split differently: for
these impact parameters that expression changes by 90.758 μs, 3 × 10⁻⁴ more. Neither is wrong; they
subtract different "Euclidean" lengths. A theory has to answer in the convention of the question, and
one that uses `sdk/python/pe_geodesics.py` does so automatically, whatever its radial coordinate.

## Scores (2026-12-15)

| theory | answer (μs) | verdict | why |
|---|---|---|---|
| newton | −45.407 | FAIL | corpuscles fall faster near the Sun and arrive early |
| nordstrom | −0.027 | FAIL | light rays are straight lines at coordinate speed c; the remainder is the areal-radius convention |
| asymmetric-tensor-isotropic | 90.73128 | PASS (−0.5σ), implied | γ = 1 |
| asymmetric-tensor | 90.73112 | PASS (−0.7σ), implied | the printed line element is Schwarzschild |
| status-quo | 90.73112 | PASS (−0.7σ) | Schwarzschild |

The two forms of the Asymmetric Tensor metric differ here by 1.8 × 10⁻⁶, a sixth of the error. A delay
experiment ten times better than Cassini would separate them. The manuscripts print the radial speed of
light and say that its integral is the Shapiro delay; they print no delay for a ray passing a mass, so
both cells are flagged `implied`.

## Known weaknesses

- The central value is the general-relativistic formula times a fitted multiplier; the far geometry and
  the Earth's distance are ours.
- The real observable was a Doppler shift over a month, with the trajectories of Earth and spacecraft
  from a general-relativistic orbit fit and the solar plasma removed with two radio frequencies. A
  theory that changed those would need the tracking data, which are not here.
- The review is the only source on this machine; the original paper (Bertotti, Iess & Tortora 2003) is not.
- Static Sun, static stations.
