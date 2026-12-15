# gravity/gyroscope-precession

**Question.** A gyroscope free of torques moves on a circular orbit around a spherical body. Relative to
the distant stars, how fast does its axis turn

- in the plane of the orbit, because it moves through the static field of the body (`geodetic_mas_per_yr`),
- out of the plane of a polar orbit, because the body rotates (`frame_dragging_mas_per_yr`)?

Each case asks for one of the two. A theory that has only a static field can answer the first and must
abstain on the second, or answer what it actually implies.

**Why it is here.** The geodetic effect measures the curvature of space along the orbit with matter
instead of light (its coefficient is (1 + 2γ)/3 in post-Newtonian language), and frame dragging is the
first effect in this pack that a static metric cannot produce: it needs the theory's answer to "what
does a rotating mass do".

## Data

| case | experiment | measured (mas/yr) | general relativity |
|---|---|---|---|
| `gpb-geodetic` | Gravity Probe B, four gyroscopes, 2004–05 | 6601.8 ± 18.3 | 6606.1 |
| `gpb-frame-dragging` | the same | 37.2 ± 7.2 | 39.2 |
| `earth-moon-de-sitter` | lunar laser ranging: the Moon's orbit as a gyroscope carried round the Sun | 19.15 ± 0.12 | 19.19 |

Gravity Probe B is a direct measurement of two angles per year (arXiv:1105.3456, Table II). The lunar
number is a fitted factor, K_gp = −0.0019 ± 0.0064 on the general-relativistic rate (Williams, Turyshev &
Boggs, arXiv:gr-qc/0411113), times the first-order formula for a circular orbit at 1 au.

### Two inputs are recovered through general relativity

No file on this machine gives the radius of the Gravity Probe B orbit or the angular momentum of the
Earth. The paper gives the team's own predictions. The eval inverts the two textbook formulas

    Ω_geodetic = (3/2) (GM)^(3/2) / (c² r^(5/2)),        Ω_frame = GM·j·cos δ / (2 c² r³)

for r and for j = J/M, with δ = 16° (the guide star, from Will's review), and gives every theory

| input | value | check |
|---|---|---|
| `orbit_radius_m` | 7026.45 km | the paper says "642 km polar orbit"; 642 km above the IAU equatorial radius is 7020.1 km |
| `spin_angular_momentum_per_mass_m2_s` | 9.801 × 10⁸ m²/s | no independent value on this machine |

So general relativity reproduces the team's predictions by construction, and what the eval tests for
any other theory is its ratio to general relativity at this orbit, against measured/predicted
= 0.9993 ± 0.0028 and 0.95 ± 0.18. The recovered radius absorbs what the team's prediction contains and a
point mass lacks (the Earth's oblateness, the orbit's small eccentricity). With the stated altitude
instead, a point-mass calculation would give 6621 mas/yr, 1.0σ above the measurement; that 0.2% is the
size of what has been absorbed.

### What was removed from the raw signal

The proper motion of the guide star (VLBI), the geodetic precession due to the Sun (7.3 and −16.2 mas/yr,
*computed with general relativity*), and classical torques from patch potentials on the rotors, which
were "unexpectedly large" (Will, p.50) and were modelled with fitted parameters. The quoted errors
include the spread over modelling choices.

## Scores (2026-12-15)

| theory | geodetic, GP-B | frame dragging | de Sitter | verdict |
|---|---|---|---|---|
| newton | 0 | 0 | 0 | FAIL: absolute space |
| nordstrom | −2202.0 | 0 | −6.396 | FAIL: −1/3 of Einstein's geodetic rate; a conformally flat metric has no gravitomagnetism |
| asymmetric-tensor | 6606.1 | abstains | 19.188 | PARTIAL, implied: passes what it answers (γ = 1); the manuscripts name frame dragging and give no rate |
| asymmetric-tensor-isotropic | 6606.1 | abstains | 19.188 | PARTIAL, implied: the same |
| status-quo | 6606.1 | 39.2 | 19.188 | PASS (χ²/dof 0.07) |

The geodetic answers of the two Asymmetric Tensor theories assume that a gyroscope axis is
parallel-transported along its geodesic. The manuscripts state geodesic motion for bodies and light and
nothing about spin; the assumption is declared in the theories' manifests (`status: postulated`,
`stated: false`) and the cells are flagged `implied`.

Frame dragging is compared linearly: zero is 5.2σ from the measurement, which is what a 19% measurement
can say, and is enough for FAIL. The geodetic cases use a logarithmic prior (they differ by a factor 340),
where zero or a negative rate is simply off the scale.

## Known weaknesses

- The recovery of r and j described above. A referee who wants the test independent of general
  relativity in its inputs needs the orbit ephemeris of the spacecraft and a geodetic value of the Earth's
  polar moment of inertia; neither is on this machine.
- No off-grid questions: the harness asks them with every declared output at once, which would force a
  theory that abstains on frame dragging to fail them. The jitter probe covers the three cases.
- χ²/dof = 0.07 for general relativity is small because two of the three targets were built from it.
- Laser-ranged satellites (LAGEOS, LARES) measure frame dragging of an orbit rather than of a gyroscope,
  at a reported 10–30% (Will, p.50; the Gravity Probe B paper, p.5); no measured value with an error is printed in a file here.
