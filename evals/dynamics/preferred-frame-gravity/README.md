# dynamics/preferred-frame-gravity

**Question.** If gravity is carried by a medium or by a background field with
a state of rest, the gravitational field of a body moving through that frame
is not the same in all directions, and the dynamics of a moving system betray
its velocity. In the weak-field, slow-motion expansion these effects have
names: the coefficients α₁ and α₂ (dependence on the velocity w through the
frame) and ξ (dependence on the direction of distant matter). What are they?

**Why it is in the suite.** It is the gravitational counterpart of the
Michelson–Morley experiment and the sharpest known killer of theories in
which gravity has a rest frame: α₂ is bounded at 2×10⁻⁹. A theory with a
dynamical rest frame (Einstein-aether) has α₁ and α₂ of the order of its
coupling constants unless two combinations of them are tuned away.

**Data.** Limits on PPN coefficients; no source on this machine gives
anything else. Will (arXiv:1403.7377), Table 4, and, for the one bound
that table omits, Jacobson (arXiv:0801.1547), p.4:

| case | output | regime | limit (used as 1σ around 0) | how |
|---|---|---|---|---|
| alpha1-lunar-ranging | α₁ | weak field | 10⁻⁴ | orbital polarization of the Moon's orbit |
| alpha1-psr-j1738+0333 | α₁ | neutron star | 7×10⁻⁵ | orbital polarization of a pulsar–white-dwarf binary |
| alpha2-solar-spin-axis | α₂ | weak field | 4×10⁻⁷ | no anomalous torque on the spinning Sun over the age of the solar system |
| alpha2-millisecond-pulsars | α₂ | neutron star | 2×10⁻⁹ | bound on torques on two solitary millisecond pulsars |
| xi-millisecond-pulsars | ξ | neutron star | 4×10⁻⁹ | the same |

**What α₂ means physically.** In the coordinates of a system moving at w
through the preferred frame, the PPN metric has
g₀₀ ∋ −α₂ wⁱwʲU_ij (Will, Box 2). For one body U_ij = U nᵢnⱼ, so its
Newtonian potential is weaker by the fraction α₂w²/2c² along the motion than
across it. At 370 km/s the bound 2×10⁻⁹ is an anisotropy of 1.5×10⁻¹⁵.

**The handle** (`gravity_to_light_speed_ratio` = r, 1 in the real world).
Suppose the gravitational field obeys a wave equation with limiting speed rc in
the frame S where it is isotropic, while rods and clocks are Lorentz-invariant
with c. A body moving at v = βc has, in S, the potential
1/√((x−vt)² + (1−β²/r²)ρ²) (the boosted Coulomb field with the field's own
speed). In the body's own coordinates, x′ = (x−vt)/√(1−β²):

    U ∝ 1/√(x′² + q²ρ′²),   q² = (1 − β²/r²)/(1 − β²)   ⇒   U(n) ≈ (1/R′)[1 − ½β²(1 − 1/r²) sin²θ]

Comparing with the PPN form gives **α₂ = 1/r² − 1**: zero when gravity and
light share one cone, −1 for instantaneous gravity acting on relativistic
matter. A theory that derives the null therefore answers 1/r² − 1 and responds
to the handle with |dα₂/d ln r| = 2, which is what the harness checks on the
two α₂ cases. No comparable kinematic statement exists for α₁ (it depends on
how the velocity-dependent part of the field is built) or for ξ; those cases
are scored but are not given the handle.

**Scores** (full table in [../README.md](../README.md)). General relativity, Nordström, Brans–Dicke:
zero on all five, with α₂ = 1/r² − 1 under the handle, PASS. Einstein-aether at its declared couplings:
α₁ = −4×10⁻⁹, α₂ = −4.5×10⁻¹⁰ (0.2 σ on the pulsar case), PASS, flagged `asserted-null` (its README says
why the flag is fair). Newton answers α₂ = 0 and abstains on the rest. The asymmetric-tensor manuscripts
introduce a rest frame and do not say what it does to gravity: abstains.

**Known weaknesses.**

- Parameters of a framework, not observables. A non-metric theory has to
  abstain, and abstention is not failure.
- Limits are read as standard deviations; published 95% limits on the pulsar
  cases are twice to seven times tighter than what is used here.
- The frame is assumed to be that of the microwave background.
- The neutron-star cases bound strong-field analogues of the coefficients.
- α₃ (4×10⁻²⁰ from pulsar spin-down statistics) is not asked: it vanishes in
  any theory derived from a Lagrangian.
